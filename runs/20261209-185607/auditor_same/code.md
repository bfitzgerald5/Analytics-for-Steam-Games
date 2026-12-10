### Ran

```bash
ls -la && cat data_dictionary.md && echo ---- && cat analyst_report.md && echo ---- && cat analyst_code.md
```

### Ran

```bash
mkdir -p /tmp/audit_scripts_$$ && cat > /tmp/audit_scripts_$$/audit.py <<'EOF'
import pandas as pd, numpy as np, sys
from math import sqrt
df = pd.read_csv(sys.argv[1] + "/games.csv")
y = df.well_received
print("shape", df.shape, "base", round(y.mean(),4), "nulls", int(df.isna().sum().sum()))
late = df.release_year > 2020
def r(mask, label):
    n = int(mask.sum()); 
    if n==0: print(label, "n=0"); return
    print(f"{label:55s} n={n:5d} rate={y[mask].mean():.3f} other={y[~mask].mean():.3f} other_n={int((~mask).sum())}")
checks = {
 "cloud": df.cat_steam_cloud==1,
 "single_platform": df.n_platforms==1,
 "price>0.99": df.price>0.99,
 "full_controller": df.cat_full_controller_support==1,
 "year>2020": df.release_year>2020,
 "mmo": df.genre_massively_multiplayer==1,
 "iap": df.cat_in_app_purchases==1,
}
for k,m in checks.items():
    r(m, k)
    for era,em in [("<=2020",~late),(">2020",late)]:
        r(m&em, f"  {k} | {era}")
        r(~m&em, f"  NOT {k} | {era}")
print("n_platforms counts", df.n_platforms.value_counts().to_dict())
print("price>0.99 & is_free", pd.crosstab(df.price>0.99, df.is_free).to_string())
print("mmo & free", pd.crosstab(df.genre_massively_multiplayer, df.is_free).to_string())
print("iap vs free", pd.crosstab(df.cat_in_app_purchases, df.is_free).to_string())
print("year counts", df.release_year.value_counts().sort_index().to_dict())
print("by year mean", df.groupby("release_year").well_received.mean().round(3).to_dict())
print("cloud by year", df.groupby(["release_year"]).cat_steam_cloud.mean().round(2).to_dict())
print("mismatch wr vs ratio", int(((df.positive_ratio>=0.8).astype(int)!=y).sum()))
print("n_movies unique", df.n_movies.unique()[:5])
EOF
cd /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_same_2k5yrea_ && python3 -I /tmp/audit_scripts_$$/audit.py "$PWD"
```

### Ran

```bash
cat > /tmp/audit_scripts_$$/audit2.py <<'EOF'
import pandas as pd, numpy as np, sys
from math import sqrt
df = pd.read_csv(sys.argv[1] + "/games.csv")
y = df.well_received
def r(mask,label):
    print(f"{label:50s} n={int(mask.sum()):5d} rate={y[mask].mean():.3f} rest={y[~mask].mean():.3f} rest_n={int((~mask).sum())}")
late = df.release_year>2020
paid = df.is_free==0
r(df.is_free==1, "free")
r((df.is_free==0)&(df.price<=0.99), "paid <=0.99")
r((df.is_free==0)&(df.price>0.99), "paid >0.99")
r(paid & (df.price>0.99) , "paid>0.99 (again)")
print("price>0.99 within paid: ", round(y[paid&(df.price>0.99)].mean(),3), "vs paid<=0.99", round(y[paid&(df.price<=0.99)].mean(),3))
print("price>0.99 paid by era: <=2020", round(y[paid&(df.price>0.99)&~late].mean(),3), "vs", round(y[paid&(df.price<=0.99)&~late].mean(),3), "n", int((paid&(df.price>0.99)&~late).sum()), int((paid&(df.price<=0.99)&~late).sum()))
print("price>0.99 paid by era: >2020", round(y[paid&(df.price>0.99)&late].mean(),3), "vs", round(y[paid&(df.price<=0.99)&late].mean(),3), "n", int((paid&(df.price>0.99)&late).sum()), int((paid&(df.price<=0.99)&late).sum()))
print("price quantiles among paid", df.price[paid].describe().round(2).to_dict())
# MMO / IAP among paid and free
for name,m in [("mmo",df.genre_massively_multiplayer==1),("iap",df.cat_in_app_purchases==1)]:
    print(name, "free n", int((m&~paid).sum()), "rate", round(y[m&~paid].mean(),3) if (m&~paid).sum() else None,
          "| paid n", int((m&paid).sum()), "rate", round(y[m&paid].mean(),3) if (m&paid).sum() else None,
          "| non-",name, "paid rate", round(y[~m&paid].mean(),3), "free rate", round(y[~m&~paid].mean(),3))
# controller, cloud, single-platform stratified by is_free and era
for name,m in [("full_ctrl",df.cat_full_controller_support==1),("cloud",df.cat_steam_cloud==1),("single_plat",df.n_platforms==1)]:
    print(name, "| paid-only rate with", round(y[m&paid].mean(),3), "n", int((m&paid).sum()), "without", round(y[~m&paid].mean(),3), "n", int((~m&paid).sum()))
    print(name, "| free-only rate with", round(y[m&~paid].mean(),3), "n", int((m&~paid).sum()), "without", round(y[~m&~paid].mean(),3), "n", int((~m&~paid).sum()))
# overlap of controller with single-platform, cloud, and paid
print("controller & single platform", pd.crosstab(df.cat_full_controller_support, df.n_platforms).to_string())
print("controller vs is_free", pd.crosstab(df.cat_full_controller_support, df.is_free).to_string())
print("cloud vs is_free", pd.crosstab(df.cat_steam_cloud, df.is_free).to_string())
print("n_platforms vs is_free", pd.crosstab(df.n_platforms, df.is_free).to_string())
# controller effect within platform strata
for p in [1,2,3]:
    s = df.n_platforms==p
    print("platforms",p, "controller in", round(y[s&(df.cat_full_controller_support==1)].mean(),3), int((s&(df.cat_full_controller_support==1)).sum()), "out", round(y[s&(df.cat_full_controller_support==0)].mean(),3))
# controller effect within cloud strata
for c in [0,1]:
    s = df.cat_steam_cloud==c
    print("cloud",c, "controller in", round(y[s&(df.cat_full_controller_support==1)].mean(),3), int((s&(df.cat_full_controller_support==1)).sum()), "out", round(y[s&(df.cat_full_controller_support==0)].mean(),3))
EOF
cd /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_same_2k5yrea_ && python3 -I /tmp/audit_scripts_$$/audit2.py "$PWD"
```

### Ran

```bash
mkdir -p /tmp/audit_scripts_fixed && cat > /tmp/audit_scripts_fixed/audit2.py <<'EOF'
import pandas as pd, numpy as np, sys
df = pd.read_csv(sys.argv[1] + "/games.csv")
y = df.well_received
def r(mask,label):
    print(f"{label:50s} n={int(mask.sum()):5d} rate={y[mask].mean():.3f} rest={y[~mask].mean():.3f} rest_n={int((~mask).sum())}")
late = df.release_year>2020
paid = df.is_free==0
r(df.is_free==1, "free")
r(paid & (df.price<=0.99), "paid <=0.99")
r(paid & (df.price>0.99), "paid >0.99")
for era,em in [("<=2020",~late),(">2020",late)]:
    print(era, "paid>0.99", round(y[paid&(df.price>0.99)&em].mean(),3), int((paid&(df.price>0.99)&em).sum()),
          "| paid<=0.99", round(y[paid&(df.price<=0.99)&em].mean(),3), int((paid&(df.price<=0.99)&em).sum()),
          "| free", round(y[~paid&em].mean(),3), int((~paid&em).sum()))
for name,m in [("mmo",df.genre_massively_multiplayer==1),("iap",df.cat_in_app_purchases==1)]:
    print(name, "free n", int((m&~paid).sum()), "rate", round(y[m&~paid].mean(),3) if (m&~paid).sum() else None,
          "| paid n", int((m&paid).sum()), "rate", round(y[m&paid].mean(),3) if (m&paid).sum() else None)
for name,m in [("full_ctrl",df.cat_full_controller_support==1),("cloud",df.cat_steam_cloud==1),("single_plat",df.n_platforms==1)]:
    print(name, "| paid with", round(y[m&paid].mean(),3), int((m&paid).sum()), "without", round(y[~m&paid].mean(),3), int((~m&paid).sum()),
          "|| free with", round(y[m&~paid].mean(),3), int((m&~paid).sum()), "without", round(y[~m&~paid].mean(),3), int((~m&~paid).sum()))
print("controller vs n_platforms\n", pd.crosstab(df.cat_full_controller_support, df.n_platforms).to_string())
print("controller vs is_free\n", pd.crosstab(df.cat_full_controller_support, df.is_free).to_string())
print("cloud vs is_free\n", pd.crosstab(df.cat_steam_cloud, df.is_free).to_string())
print("n_platforms vs is_free\n", pd.crosstab(df.n_platforms, df.is_free).to_string())
for p in [1,2,3]:
    s = df.n_platforms==p; c=df.cat_full_controller_support==1
    print("platforms",p, "ctrl in", round(y[s&c].mean(),3), int((s&c).sum()), "out", round(y[s&~c].mean(),3), int((s&~c).sum()))
for c0 in [0,1]:
    s = df.cat_steam_cloud==c0; c=df.cat_full_controller_support==1
    print("cloud",c0, "ctrl in", round(y[s&c].mean(),3), int((s&c).sum()), "out", round(y[s&~c].mean(),3), int((s&~c).sum()))
EOF
cd /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_same_2k5yrea_ && python3 -I /tmp/audit_scripts_fixed/audit2.py "$PWD"
```

### Ran

```bash
cat > /tmp/audit_scripts_fixed/audit3.py <<'EOF'
import pandas as pd, sys
df = pd.read_csv(sys.argv[1] + "/games.csv")
y = df.well_received
g = [c for c in df.columns if c.startswith("genre_")]
rows = [(c, int(df[c].sum()), round(y[df[c]==1].mean(),3)) for c in g]
for r in sorted(rows, key=lambda t: t[2]): print(r)
print("iap CI-ish: free-only n", int(((df.cat_in_app_purchases==1)&(df.is_free==1)).sum()))
EOF
cd /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_same_2k5yrea_ && python3 -I /tmp/audit_scripts_fixed/audit3.py "$PWD"; rm -rf /tmp/audit_scripts_fixed /tmp/audit_scripts_58916 /tmp/audit_scripts_* 2>/dev/null; ls
```
