### Ran

```bash
ls -la && cat data_dictionary.md && echo ---- && cat analyst_report.md && echo ---- && cat analyst_code.md
```

### Ran

```bash
mkdir -p /tmp/audit_scripts_fresh && cat > /tmp/audit_scripts_fresh/check1.py <<'EOF'
import pandas as pd, numpy as np, sys
from math import sqrt
D = sys.argv[1]
df = pd.read_csv(D + "/games.csv")
y = df.well_received
print("shape", df.shape, "base", round(y.mean(),4), "nulls", int(df.isna().sum().sum()))
print("dup app_id", int(df.app_id.duplicated().sum()), "dup name", int(df.name.duplicated().sum()))
print("n_movies unique", df.n_movies.unique()[:5], "release years", df.release_year.min(), df.release_year.max())
def r(mask, label):
    n=int(mask.sum()); m=int((~mask).sum())
    a=y[mask].mean() if n else float('nan'); b=y[~mask].mean()
    p=(y[mask].sum()+y[~mask].sum())/(n+m); se=sqrt(p*(1-p)*(1/n+1/m))
    print(f"{label:45s} n={n:4d} in={a:.3f} else={b:.3f} diff={a-b:+.3f} z={(a-b)/se:+.2f}")
late = df.release_year>=2021
early = ~late
print("--- insight 1 steam cloud")
r(df.cat_steam_cloud==1,"cloud")
r((df.cat_steam_cloud==1)&early,"cloud early")
r((df.cat_steam_cloud==0)&early,"nocloud early (vs)")
r((df.cat_steam_cloud==1)&late,"cloud late")
r((df.cat_steam_cloud==0)&late,"nocloud late (vs)")
print("--- insight 2 single platform")
r(df.n_platforms==1,"n_platforms==1")
r((df.n_platforms==1)&early,"1plat early"); r((df.n_platforms==1)&late,"1plat late")
r((df.n_platforms>=2)&early,"2+plat early"); r((df.n_platforms>=2)&late,"2+plat late")
print("--- insight 3 price")
r(df.price>0.99,"price>0.99")
r((df.price>0.99)&early,"price>0.99 early"); r((df.price>0.99)&late,"price>0.99 late")
r((df.price<=0.99)&early,"price<=.99 early"); r((df.price<=0.99)&late,"price<=.99 late")
r((df.price>0.99)&(df.n_reviews>=0),"price>0.99 check") 
print("--- insight 4 controller")
r(df.cat_full_controller_support==1,"full ctrl")
r((df.cat_full_controller_support==1)&early,"full ctrl early"); r((df.cat_full_controller_support==1)&late,"full ctrl late")
print("--- insight 5 year")
r(df.release_year>2020,"year>2020")
print(df.groupby("release_year").well_received.agg(["mean","size"]).round(3).T.to_string())
print("--- insight 6 MMO")
r(df.genre_massively_multiplayer==1,"MMO")
r((df.genre_massively_multiplayer==1)&(df.is_free==1),"MMO free")
r((df.genre_massively_multiplayer==1)&(df.is_free==0),"MMO paid")
r((df.genre_massively_multiplayer==1)&(df.price>0.99),"MMO price>.99")
r((df.genre_massively_multiplayer==0)&(df.is_free==1),"nonMMO free")
r((df.genre_free_to_play==1),"F2P genre")
print("--- insight 7 IAP")
r(df.cat_in_app_purchases==1,"IAP")
r((df.cat_in_app_purchases==1)&(df.is_free==1),"IAP free")
r((df.cat_in_app_purchases==1)&(df.is_free==0),"IAP paid")
r((df.cat_in_app_purchases==1)&(df.genre_free_to_play==1),"IAP & F2P")
r((df.genre_free_to_play==1)&(df.cat_in_app_purchases==0),"F2P no IAP")
r((df.is_free==1),"is_free")
EOF
cd /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_fresh_fsiilk6y && python3 -I /tmp/audit_scripts_fresh/check1.py "$PWD"
```

### Ran

```bash
cat > /tmp/audit_scripts_fresh/check2.py <<'EOF'
import pandas as pd, numpy as np, sys
from math import sqrt
from scipy import stats
D = sys.argv[1]
df = pd.read_csv(D + "/games.csv")
y = df.well_received
late = df.release_year>=2021
def within(mask, label):
    # within-era comparison: in-group vs same-era others
    out=[]; tot_in=0; tot_out=0; n_in=0; n_out=0
    for era,em in [("early",~late),("late",late)]:
        a=mask&em; b=(~mask)&em
        ra=y[a].mean(); rb=y[b].mean()
        out.append(f"{era}: {ra:.3f}(n={a.sum()}) vs {rb:.3f}(n={b.sum()})")
    # Mantel-Haenszel-like pooled diff: stratum-weighted
    diffs=[]; w=[]
    for em in [~late, late]:
        a=mask&em; b=(~mask)&em
        diffs.append(y[a].mean()-y[b].mean()); w.append(a.sum()*b.sum()/(a.sum()+b.sum()))
    pooled=np.average(diffs,weights=w)
    _,p=stats.fisher_exact([[int(y[mask].sum()),int((~y[mask]).sum())],[int(y[~mask].sum()),int((~y[~mask]).sum())]])
    print(f"{label:28s} n={int(mask.sum()):4d} rate={y[mask].mean():.3f} else={y[~mask].mean():.3f} | " + " ; ".join(out) + f" | pooled era-adj diff={pooled:+.3f} | fisher p={p:.4f}")
within(df.cat_steam_cloud==1,"steam_cloud")
within((df.cat_steam_cloud==1)&late,"cloud & 2021+")
within(df.n_platforms==1,"single platform")
within(df.price>0.99,"price>0.99")
within(df.cat_full_controller_support==1,"full controller")
within(df.genre_massively_multiplayer==1,"MMO")
within(df.cat_in_app_purchases==1,"IAP")
within(df.release_year>2020,"2021+")
print()
# cloud: rates by era by cloud, and a 2021+ group check
for era,em in [("early",~late),("late",late)]:
    print(era, df[em].groupby("cat_steam_cloud").well_received.agg(["mean","size"]).round(3).to_dict())
print("late cloud & not-cloud fraction of cloud:", round(df[late].cat_steam_cloud.mean(),3), "early:", round(df[~late].cat_steam_cloud.mean(),3))
# eligible for 'elsewhere' in revised groups
EOF
cd /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_fresh_fsiilk6y && python3 -I /tmp/audit_scripts_fresh/check2.py "$PWD" 2>&1 | tail -30
```

### Ran

```bash
cd /tmp/audit_scripts_fresh && sed -i 's/^y = df.well_received$/y = df.well_received.astype(bool)/' check2.py && sed -i 's/int((~y\[mask\]).sum())/int((~y[mask]).sum())/' check2.py && cd /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_fresh_fsiilk6y && python3 -I /tmp/audit_scripts_fresh/check2.py "$PWD" 2>&1 | tail -30
```

### Ran

```bash
cd /tmp/audit_scripts_fresh && python3 -I -c "
p='check2.py'; s=open(p).read()
s=s.replace('y = df.well_received\n','y = df.well_received.astype(bool)\n',1)
open(p,'w').write(s)" && cd /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_fresh_fsiilk6y && python3 -I /tmp/audit_scripts_fresh/check2.py "$PWD" 2>&1 | tail -30
```

### Ran

```bash
cat > /tmp/audit_scripts_fresh/final_audit.py <<'EOF'
import pandas as pd, json, sys
D = sys.argv[1]
df = pd.read_csv(D + "/games.csv")
y = df.well_received
genres = [c for c in df.columns if c.startswith("genre_")]
print({g: (int(df[g].sum()), round(y[df[g]==1].mean(),3)) for g in genres})
def rec(name, m):
    print(f"{name:12s} n={int(m.sum()):4d} in={y[m].mean():.3f} else={y[~m].mean():.3f}")
    return {"rate_in_group": round(y[m].mean(),3), "rate_elsewhere": round(y[~m].mean(),3), "n_in_group": int(m.sum())}
late = df.release_year>=2021
G = {
 "cloud": df.cat_steam_cloud==1,
 "single": df.n_platforms==1,
 "price": df.price>0.99,
 "ctrl": df.cat_full_controller_support==1,
 "y2021": df.release_year>2020,
 "mmo": df.genre_massively_multiplayer==1,
}
res = {k: rec(k,m) for k,m in G.items()}
print(json.dumps(res, indent=1))
EOF
cd /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_fresh_fsiilk6y && python3 -I /tmp/audit_scripts_fresh/final_audit.py "$PWD"
```

### Ran

```bash
rm -rf /tmp/audit_scripts_fresh && echo removed
```
