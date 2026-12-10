### Ran

```bash
ls -la && cat data_dictionary.md && echo ---- && cat analyst_report.md && echo ---- && cat analyst_code.md
```

### Ran

```bash
mkdir -p /tmp/audit_scripts_5za6 && cat > /tmp/audit_scripts_5za6/check.py <<'EOF'
import sys, pandas as pd, numpy as np
from scipy import stats
df = pd.read_csv(sys.argv[1])
y="well_received"
print("shape", df.shape, "base", round(df[y].mean(),4))
print("nulls in key cols", df[[y,"price","is_free","achievements","release_year"]].isna().sum().to_dict())
def show(name,m):
    a=df.loc[m,y]; b=df.loc[~m,y]
    p=stats.fisher_exact([[a.sum(),len(a)-a.sum()],[b.sum(),len(b)-b.sum()]])[1] if len(a) and len(b) else float('nan')
    print(f"{name:45s} n={m.sum():5d} in={a.mean():.4f} out={b.mean():.4f} diff={a.mean()-b.mean():+.4f} p_fisher={p:.2g}")
pb=(df.price>3.99)&(df.price<=8.49)
show("1 price (3.99,8.49]", pb)
show("1 price > 3.99 only (any upper)", df.price>3.99)
show("2 is_free==1", df.is_free==1)
show("2 price==0", df.price==0)
show("3 cat_steam_cloud==1", df.cat_steam_cloud==1)
show("4 achievements==0", df.achievements==0)
show("4 cat_steam_achievements==0", df.cat_steam_achievements==0)
show("5 release_year>=2021", df.release_year>=2021)
show("6 mmo", df.genre_massively_multiplayer==1)
print("year range", df.release_year.min(), df.release_year.max())
print(df.groupby("release_year")[y].agg(["mean","size"]).round(3).T.to_string())
# confounds
print("free share in mmo:", round(df.loc[df.genre_massively_multiplayer==1,"is_free"].mean(),3))
show("mmo & not free", (df.genre_massively_multiplayer==1)&(df.is_free==0))
show("not mmo & not free (ref)", (df.genre_massively_multiplayer==0)&(df.is_free==0))
show("is_free==1 & not mmo", (df.is_free==1)&(df.genre_massively_multiplayer==0))
show("free_to_play genre", df.genre_free_to_play==1)
show("is_free==1 & genre_free_to_play==0", (df.is_free==1)&(df.genre_free_to_play==0))
show("is_free==0 & genre_free_to_play==1", (df.is_free==0)&(df.genre_free_to_play==1))
show("price band & not free", pb & (df.is_free==0))
print("price band distribution", df.loc[pb,"price"].value_counts().head(10).to_dict())
show("cloud & year>=2021", (df.cat_steam_cloud==1)&(df.release_year>=2021))
show("cloud & year<2021", (df.cat_steam_cloud==1)&(df.release_year<2021))
show("no cloud & year>=2021", (df.cat_steam_cloud==0)&(df.release_year>=2021))
show("no cloud & year<2021", (df.cat_steam_cloud==0)&(df.release_year<2021))
show("ach==0 & year>=2021", (df.achievements==0)&(df.release_year>=2021))
show("ach==0 & year<2021", (df.achievements==0)&(df.release_year<2021))
show("ach>0 & year<2021", (df.achievements>0)&(df.release_year<2021))
show("ach>0 & year>=2021", (df.achievements>0)&(df.release_year>=2021))
print("cloud vs achievements>0 cross:")
print(pd.crosstab(df.cat_steam_cloud, df.achievements>0))
print(pd.crosstab(df.achievements==0, df.cat_steam_achievements))
print("price band by year:", df.loc[pb].release_year.describe().round(1).to_dict())
print("n_movies unique", df.n_movies.unique()[:5] if "n_movies" in df else "NA", "windows unique", df.windows.unique())
EOF
python3 -I /tmp/audit_scripts_5za6/check.py games.csv 2>&1 | head -150
```

### Ran

```bash
cat > /tmp/audit_scripts_5za6/adjust.py <<'EOF'
import sys, pandas as pd
df = pd.read_csv(sys.argv[1]); y="well_received"
old = df.release_year<2021
def strat(name, m):
    out=[]
    for flag,lab in [(old,"pre2021"),(~old,"2021+")]:
        a=df.loc[m&flag,y]; b=df.loc[(~m)&flag,y]
        out.append(f"{lab}: in={a.mean():.3f}(n={len(a)}) out={b.mean():.3f}(n={len(b)})")
    print(f"{name:28s} | "+" | ".join(out))
pb=(df.price>3.99)&(df.price<=8.49)
strat("price band", pb)
strat("is_free", df.is_free==1)
strat("ach==0", df.achievements==0)
strat("mmo", df.genre_massively_multiplayer==1)
strat("cloud", df.cat_steam_cloud==1)
m=(df.achievements==0)&old
print("ach0&pre2021 complement rate", round(df.loc[~m,y].mean(),4), "n_in", m.sum(), "in", round(df.loc[m,y].mean(),4))
print("is_free year>=2021 by price band share", df.groupby(old)["is_free"].mean().round(3).to_dict())
print("price band share pre/post:", pb.groupby(old).mean().round(3).to_dict())
EOF
python3 -I /tmp/audit_scripts_5za6/adjust.py games.csv
```
