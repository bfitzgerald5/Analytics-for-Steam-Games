### Ran

```bash
ls -la && wc -l games.csv && head -c 1500 games.csv && which python3 && python3 -c "import pandas; print(pandas.__version__)"
```

### Ran

```bash
mkdir -p /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/analyst_1apoi2wi/analysis && cat > /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/analyst_1apoi2wi/analysis/explore.py <<'EOF'
import pandas as pd, numpy as np, sys
D = sys.argv[1]
df = pd.read_csv(D + "/games.csv")
print("shape", df.shape)
print("nulls", int(df.isna().sum().sum()), "dup app_id", int(df.app_id.duplicated().sum()), "dup name", int(df.name.duplicated().sum()))
print("base rate", df.well_received.mean().round(4))
print("consistency wr vs ratio mismatch", int(((df.positive_ratio>=0.8).astype(int)!=df.well_received).sum()))
print(df[["release_year","price","achievements","n_platforms","n_languages","about_word_count","n_screenshots","n_movies","n_reviews","positive_ratio"]].describe().T.round(2).to_string())
print("release_year counts", df.release_year.value_counts().sort_index().to_dict())
print("release_month", df.release_month.value_counts().sort_index().to_dict())
print("dow", df.release_dow.value_counts().sort_index().to_dict())
print("is_free vs price0 mismatch", int(((df.price==0).astype(int)!=df.is_free).sum()))
print("required_age", df.required_age.value_counts().to_dict())
print("n_platforms vs flags mismatch", int((df.windows+df.mac+df.linux!=df.n_platforms).sum()))
EOF
cd /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/analyst_1apoi2wi && python3 -I analysis/explore.py "$PWD"
```

### Ran

```bash
cat > /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/analyst_1apoi2wi/analysis/scan.py <<'EOF'
import pandas as pd, numpy as np, sys
from math import sqrt
D = sys.argv[1]
df = pd.read_csv(D + "/games.csv")
y = df.well_received
base = y.mean()
excl = {"app_id","name","n_reviews","positive_ratio","well_received","n_movies"}
rows = []
def add(desc, mask):
    n = int(mask.sum()); m = int((~mask).sum())
    if n < 30 or m < 30: return
    r1 = y[mask].mean(); r0 = y[~mask].mean()
    p = (y[mask].sum()+y[~mask].sum())/(n+m)
    se = sqrt(p*(1-p)*(1/n+1/m)) if 0<p<1 else np.nan
    z = (r1-r0)/se if se and se>0 else 0
    rows.append((desc, n, round(r1,3), round(r0,3), round(r1-r0,3), round(z,2)))
for c in df.columns:
    if c in excl: continue
    s = df[c]
    if s.nunique() <= 2:
        add(f"{c}==1", s==1)
    elif s.nunique() <= 12:
        for v in sorted(s.unique()):
            add(f"{c}=={v}", s==v)
    else:
        for q in [0.25,0.5,0.75]:
            t = s.quantile(q)
            add(f"{c}<={t:g}", s<=t)
            add(f"{c}>{t:g}", s>t)
out = pd.DataFrame(rows, columns=["cond","n","rate_in","rate_out","diff","z"])
out = out.reindex(out.z.abs().sort_values(ascending=False).index)
print("base", round(base,4))
print(out.head(60).to_string(index=False))
EOF
cd /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/analyst_1apoi2wi && python3 -I analysis/scan.py "$PWD"
```

### Ran

```bash
cat > /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/analyst_1apoi2wi/analysis/check.py <<'EOF'
import pandas as pd, numpy as np, sys
D = sys.argv[1]
df = pd.read_csv(D + "/games.csv")
y = df.well_received
def r(mask, label):
    n=int(mask.sum()); 
    print(f"{label:70s} n={n:4d} in={y[mask].mean():.3f} out={y[~mask].mean():.3f} other_n={int((~mask).sum())}")
late = df.release_year>2020
# confounding check: stratify by era
for name, m in [("steam_cloud", df.cat_steam_cloud==1), ("price>0.99", df.price>0.99),
                ("achievements>0", df.achievements>0), ("n_platforms==1", df.n_platforms==1),
                ("full_controller", df.cat_full_controller_support==1), ("n_languages>2", df.n_languages>2)]:
    for era, em in [("<=2020", ~late), (">2020", late)]:
        r(m & em, f"{name} | era {era}")
        r(~m & em, f"  NOT {name} | era {era}")
print()
# MMO, IAP, racing: overlap with price/ era
r(df.genre_massively_multiplayer==1, "MMO")
r((df.genre_massively_multiplayer==1)&(df.is_free==1), "MMO & free")
r(df.cat_in_app_purchases==1, "IAP")
r((df.cat_in_app_purchases==1)&(df.is_free==0), "IAP & paid")
r(df.genre_racing==1, "racing")
r((df.price<=0.99)&(df.is_free==0), "paid price<=0.99")
r((df.price<=0.99)&(df.is_free==1), "free")
r((df.cat_steam_cloud==1)&(df.achievements>0), "cloud & achievements")
r((df.cat_steam_cloud==1)&(df.achievements==0), "cloud & no achievements")
r((df.cat_steam_cloud==0)&(df.achievements==0), "no cloud & no achievements")
r((df.cat_steam_cloud==1)&(df.price>0.99), "cloud & price>0.99")
print()
print(df.groupby("release_year").well_received.agg(["mean","size"]).round(3).T.to_string())
EOF
cd /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/analyst_1apoi2wi && python3 -I analysis/check.py "$PWD"
```

### Ran

```bash
cat > /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/analyst_1apoi2wi/analysis/final.py <<'EOF'
import pandas as pd, json, sys
D = sys.argv[1]
df = pd.read_csv(D + "/games.csv")
OPS = {"==": lambda s,v: s==v, "!=": lambda s,v: s!=v, "<": lambda s,v: s<v, "<=": lambda s,v: s<=v,
       ">": lambda s,v: s>v, ">=": lambda s,v: s>=v, "in": lambda s,v: s.isin(v)}
specs = [
 ("Steam Cloud support is linked to a higher well-received rate, and the gap is larger for 2021+ releases.", [["cat_steam_cloud","==",1]]),
 ("Single-platform games are less often well received than games on two or more platforms.", [["n_platforms","==",1]]),
 ("Games priced above $0.99 are well received more often than cheaper or free games.", [["price",">",0.99]]),
 ("Games that support full controller input are well received more often.", [["cat_full_controller_support","==",1]]),
 ("Games released in 2021 or later are well received far more often than older releases.", [["release_year",">",2020]]),
 ("Massively multiplayer games are rarely well received, the lowest rate of any genre tested.", [["genre_massively_multiplayer","==",1]]),
 ("Games with in-app purchases are well received much less often.", [["cat_in_app_purchases","==",1]]),
]
out = []
for stmt, group in specs:
    m = pd.Series(True, index=df.index)
    for c, op, v in group: m &= OPS[op](df[c], v)
    out.append({"statement": stmt, "group": group,
                "rate_in_group": round(df.well_received[m].mean(),3),
                "rate_elsewhere": round(df.well_received[~m].mean(),3),
                "n_in_group": int(m.sum())})
print(json.dumps({"insights": out}, indent=1))
EOF
cd /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/analyst_1apoi2wi && python3 -I analysis/final.py "$PWD" | tee analysis/insights.json
```

### Ran

```bash
sed -i 's/the lowest rate of any genre tested/the lowest rate of any genre flag/' analysis/final.py && python3 -I -c "
import json,subprocess
" && python3 -I analysis/final.py "$PWD" > analysis/insights.json && python3 -I -c "import json;print(json.dumps(json.load(open('analysis/insights.json'))))"
```

### Ran

```bash
python3 -I -c "
p='analysis/final.py'; s=open(p).read().replace('the lowest rate of any genre tested','the lowest rate of any genre flag'); open(p,'w').write(s)" && python3 -I analysis/final.py "$PWD" > analysis/insights.json && python3 -I -c "import json;d=json.load(open('analysis/insights.json'));print(json.dumps(d,separators=(',',':')))"
```
