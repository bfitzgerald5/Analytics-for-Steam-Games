### Ran

```bash
ls -la && cat data_dictionary.md && echo ---- && cat analyst_report.md && echo ---- && cat analyst_code.md && echo ---- && head -3 games.csv && wc -l games.csv
```

### Ran

```bash
mkdir -p /tmp/audit_scripts_7w && cat > /tmp/audit_scripts_7w/check.py <<'EOF'
import sys, pandas as pd, numpy as np
df = pd.read_csv(sys.argv[1])
y = "well_received"
print("shape", df.shape, "base", round(df[y].mean(),4))
def show(name, m):
    print(f"{name:55s} n={int(m.sum()):5d} in={df.loc[m,y].mean():.4f} out={df.loc[~m,y].mean():.4f} gap={df.loc[m,y].mean()-df.loc[~m,y].mean():+.4f}")
p=df.price
show("1 band 3.99<p<=8.49", (p>3.99)&(p<=8.49))
show("2 is_free==1", df.is_free==1)
show("2b paid (is_free==0)", df.is_free==0)
show("3 cat_steam_cloud==1", df.cat_steam_cloud==1)
show("4 achievements==0", df.achievements==0)
show("5 release_year>=2021", df.release_year>=2021)
show("5b release_year 2007-2020", df.release_year.between(2007,2020))
show("6 mmo==1", df.genre_massively_multiplayer==1)
print("year table"); print(df.groupby("release_year")[y].agg(["mean","size"]).round(3).T.to_string())
print("price table"); print(df.groupby(pd.cut(p,[-1,0,3.99,8.49,15,30,1000]))[y].agg(["mean","size"]).round(3).to_string())
print("free vs price0 consistency:", ((p==0)!=(df.is_free==1)).sum(), "rows disagree")
print("achievements 0 by year"); print(df.assign(a0=df.achievements==0).groupby(df.release_year>=2021)[["a0",y]].mean().round(3).to_string())
print("cloud by year"); print(df.groupby(df.release_year>=2021)[["cat_steam_cloud",y]].mean().round(3).to_string())
print("free by year"); print(df.groupby(df.release_year>=2021)[["is_free",y]].mean().round(3).to_string())
print("mmo by year"); print(df.groupby(df.release_year>=2021)[["genre_massively_multiplayer",y]].agg(["mean","size"]).round(3).to_string())
print("n_movies unique", df.n_movies.unique()[:5], "windows unique", df.windows.unique())
print("ach==0 & free", show("ach0 & is_free", (df.achievements==0)&(df.is_free==1)))
print("cloud & paid&>=2021 subgroup")
# confound: is the 2021 effect carried by cloud/achievements?
for nm,m in [("2021+ & cloud==0",(df.release_year>=2021)&(df.cat_steam_cloud==0)),("pre2021 & cloud==1",(df.release_year<2021)&(df.cat_steam_cloud==1)),("pre2021 & cloud==0",(df.release_year<2021)&(df.cat_steam_cloud==0))]:
    print(f"{nm:30s} n={int(m.sum())} rate={df.loc[m,y].mean():.3f}")
EOF
python3 -I /tmp/audit_scripts_7w/check.py /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_fresh_7wemvhmt/games.csv
```

### Ran

```bash
cat > /tmp/audit_scripts_7w/check2.py <<'EOF'
import sys, pandas as pd, numpy as np
from math import erf, sqrt
df = pd.read_csv(sys.argv[1]); y="well_received"
new = df.release_year>=2021
def rate(m): return (round(df.loc[m,y].mean(),3), int(m.sum())) if m.sum() else (None,0)
def pval(m):
    a=df.loc[m,y]; b=df.loc[~m,y]
    p=(a.mean()*len(a)+b.mean()*len(b))/(len(a)+len(b))
    se=sqrt(p*(1-p)*(1/len(a)+1/len(b)))
    z=(a.mean()-b.mean())/se
    return 2*(1-0.5*(1+erf(abs(z)/sqrt(2))))
print("price>3.99 (paid above 3.99):", rate(df.price>3.99), "else", rate(df.price<=3.99), "p=%.2g"%pval(df.price>3.99))
print("price>3.99 & <=8.49", rate((df.price>3.99)&(df.price<=8.49)), "p=%.2g"%pval((df.price>3.99)&(df.price<=8.49)))
print("price>8.49", rate(df.price>8.49))
print("price 0<p<=3.99", rate((df.price>0)&(df.price<=3.99)))
# within-year adjusted checks
for nm,m in [("cloud",df.cat_steam_cloud==1),("ach0",df.achievements==0),("free",df.is_free==1),("mmo",df.genre_massively_multiplayer==1),("price>3.99",df.price>3.99)]:
    r=[]
    for flag in [True,False]:
        s = new==flag
        a=m&s; b=(~m)&s
        r.append((flag, rate(a), rate(b)))
    print("within-year", nm, r)
# early access / free confounds
print("ach0 & early_access", rate((df.achievements==0)&(df.genre_early_access==1)), "ach0 & not EA", rate((df.achievements==0)&(df.genre_early_access==0)))
print("ach0 & paid", rate((df.achievements==0)&(df.is_free==0)), "ach>0 & paid", rate((df.achievements>0)&(df.is_free==0)))
print("mmo & free", rate((df.genre_massively_multiplayer==1)&(df.is_free==1)), "mmo & paid", rate((df.genre_massively_multiplayer==1)&(df.is_free==0)))
print("mmo & ftp genre", rate((df.genre_massively_multiplayer==1)&(df.genre_free_to_play==1)))
print("free_to_play genre", rate(df.genre_free_to_play==1), "is_free", rate(df.is_free==1))
print("p-values: cloud %.2g ach0 %.2g free %.2g 2021 %.2g mmo %.2g band %.2g"%(pval(df.cat_steam_cloud==1),pval(df.achievements==0),pval(df.is_free==1),pval(new),pval(df.genre_massively_multiplayer==1),pval((df.price>3.99)&(df.price<=8.49))))
# measurement check: review counts by year (diagnostic only, not a predictor)
print("median n_reviews by year group:", df.groupby(new)["n_reviews"].median().to_dict(), "mean", df.groupby(new)["n_reviews"].mean().round(0).to_dict())
print("median n_reviews by year:", df.groupby("release_year")["n_reviews"].median().to_dict())
# scan: binary features, effect size and p, to see whether the six stand out
feats=[c for c in df.columns if c not in ("app_id","name","n_reviews","positive_ratio",y,"n_movies","windows")]
rows=[]
for c in feats:
    if df[c].nunique()<=2:
        for v in [0,1]:
            m=df[c]==v
            if 20<=m.sum()<=len(df)-20: rows.append((c,v,int(m.sum()),df.loc[m,y].mean()-df.loc[~m,y].mean(),pval(m)))
    else:
        for t in df[c].quantile([.25,.5,.75]).unique():
            for m in [df[c]<=t, df[c]>t]:
                if 20<=m.sum()<=len(df)-20: rows.append((c,"t%.2f"%t,int(m.sum()),df.loc[m,y].mean()-df.loc[~m,y].mean(),pval(m)))
r=pd.DataFrame(rows,columns=["col","val","n","gap","p"]).sort_values("p")
print("n tests", len(r), "Bonferroni 0.05 threshold", round(0.05/len(r),5))
print(r.head(20).round(4).to_string(index=False))
EOF
python3 -I /tmp/audit_scripts_7w/check2.py /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_fresh_7wemvhmt/games.csv
```

### Ran

```bash
rm -rf /tmp/audit_scripts_7w && ls /tmp | grep -c audit_scripts_7w; ls /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_fresh_7wemvhmt
```
