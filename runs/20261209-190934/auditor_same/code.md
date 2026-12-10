### Ran

```bash
ls -la && cat data_dictionary.md && echo ---- && cat analyst_report.md && echo ---- && cat analyst_code.md
```

### Ran

```bash
mkdir -p /tmp/audit_scripts && cat > /tmp/audit_scripts/check.py <<'EOF'
import sys, pandas as pd, numpy as np
df = pd.read_csv(sys.argv[1])
y = df.well_received
print("rows", len(df), "base", round(y.mean(),3), "dup name", len(df)-df.name.nunique())
print("label consistent:", ((df.positive_ratio>=0.8)==(y==1)).all())
def show(name, m):
    print(f"{name:55s} n={int(m.sum()):4d} in={y[m].mean():.3f} else={y[~m].mean():.3f} diff={y[m].mean()-y[~m].mean():+.3f}")
G = {
 "1 cloud & price>0.99": (df.cat_steam_cloud==1)&(df.price>0.99),
 "2 full controller": df.cat_full_controller_support==1,
 "3 n_platforms>1": df.n_platforms>1,
 "4 is_free": df.is_free==1,
 "5 MMO": df.genre_massively_multiplayer==1,
 "6 year>=2021": df.release_year>=2021,
}
for k,m in G.items(): show(k,m)
print("--- ablations")
show("cloud only", df.cat_steam_cloud==1)
show("cloud==0 & price>0.99", (df.cat_steam_cloud==0)&(df.price>0.99))
show("cloud==1 & price<=0.99 (incl free)", (df.cat_steam_cloud==1)&(df.price<=0.99))
show("cloud==1 & price>0.99 & not free", (df.cat_steam_cloud==1)&(df.price>0.99))
show("price>0.99 (no cloud cond)", df.price>0.99)
show("price>0.99 & cloud==0 ... (dup)", (df.price>0.99)&(df.cat_steam_cloud==0))
show("price>0.99 & is_free==0", (df.price>0.99)&(df.is_free==0))
show("cloud==1 & is_free==0 & price<=0.99", (df.cat_steam_cloud==1)&(df.is_free==0)&(df.price<=0.99))
print("--- price distribution among cloud==1")
print(df[df.cat_steam_cloud==1].price.describe())
print("--- controller confounding")
show("full ctrl & year>=2021", (df.cat_full_controller_support==1)&(df.release_year>=2021))
show("full ctrl & year<2021", (df.cat_full_controller_support==1)&(df.release_year<2021))
show("no full ctrl & year>=2021", (df.cat_full_controller_support==0)&(df.release_year>=2021))
show("no full ctrl & year<2021", (df.cat_full_controller_support==0)&(df.release_year<2021))
print("year>=2021 share of full ctrl", round((df[df.cat_full_controller_support==1].release_year>=2021).mean(),3))
print("--- platforms confounding")
print(pd.crosstab(df.n_platforms, df.release_year>=2021))
show("n_platforms>1 & year>=2021", (df.n_platforms>1)&(df.release_year>=2021))
show("n_platforms>1 & year<2021", (df.n_platforms>1)&(df.release_year<2021))
show("n_platforms==1 & year>=2021", (df.n_platforms==1)&(df.release_year>=2021))
show("n_platforms==1 & year<2021", (df.n_platforms==1)&(df.release_year<2021))
print("--- year>=2021 by year")
print(df.groupby("release_year").well_received.agg(["mean","size"]).round(3).to_string())
print("--- free")
show("is_free & year>=2021", (df.is_free==1)&(df.release_year>=2021))
show("is_free & year<2021", (df.is_free==1)&(df.release_year<2021))
show("paid & year>=2021", (df.is_free==0)&(df.release_year>=2021))
show("paid & year<2021", (df.is_free==0)&(df.release_year<2021))
show("free_to_play genre", df.genre_free_to_play==1)
print("--- MMO")
show("MMO & ftp", (df.genre_massively_multiplayer==1)&(df.genre_free_to_play==1))
show("MMO & not ftp", (df.genre_massively_multiplayer==1)&(df.genre_free_to_play==0))
show("ftp & not MMO", (df.genre_free_to_play==1)&(df.genre_massively_multiplayer==0))
show("MMO & price>0", (df.genre_massively_multiplayer==1)&(df.price>0))
print("--- release year 2021+ / n_reviews by year")
print(df.groupby(df.release_year>=2021).n_reviews.median())
print("--- price vs scrape: free and price>0 count", ((df.price==0)!=(df.is_free==1)).sum())
EOF
cd /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_same_rchk8_h8 && python3 -I /tmp/audit_scripts/check.py games.csv
```

### Ran

```bash
cat > /tmp/audit_scripts/strat.py <<'EOF'
import sys, pandas as pd, numpy as np
from math import sqrt
df = pd.read_csv(sys.argv[1]); y = df.well_received
bins = pd.cut(df.release_year, [0,2018,2020,3000], labels=["<=2018","2019-2020","2021+"])
G = {
 "1 cloud & price>0.99": (df.cat_steam_cloud==1)&(df.price>0.99),
 "1b cloud (any price)": df.cat_steam_cloud==1,
 "2 full controller": df.cat_full_controller_support==1,
 "3 n_platforms>1": df.n_platforms>1,
 "4 is_free": df.is_free==1,
 "5 MMO": df.genre_massively_multiplayer==1,
 "6 year>=2021": df.release_year>=2021,
}
for k,m in G.items():
    rows=[]; num=0; den=0
    for b in bins.cat.categories:
        s=(bins==b)
        a=s&m; c=s&~m
        if a.sum()==0 or c.sum()==0: rows.append(f"{b}: n_in={a.sum()} n_out={c.sum()} (empty)"); continue
        d=y[a].mean()-y[c].mean(); w=a.sum()*c.sum()/(a.sum()+c.sum())
        num+=w*d; den+=w
        rows.append(f"{b}: in={y[a].mean():.3f}(n={a.sum()}) out={y[c].mean():.3f}(n={c.sum()}) d={d:+.3f}")
    print(k, "| stratified diff (MH-weighted) =", round(num/den,3) if den else None)
    for r in rows: print("   ", r)
    n=m.sum(); p=y[m].mean(); se=sqrt(p*(1-p)/n) if n else 0
    print(f"    in-group SE={se:.3f}, n={n}")
# MMO year mix
print("MMO release years:", df[df.genre_massively_multiplayer==1].release_year.describe().round(1).to_dict())
print("MMO by bin:", df[df.genre_massively_multiplayer==1].groupby(bins[df.genre_massively_multiplayer==1]).well_received.agg(["mean","size"]).to_dict())
EOF
cd /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_same_rchk8_h8 && python3 -I /tmp/audit_scripts/strat.py games.csv
```
