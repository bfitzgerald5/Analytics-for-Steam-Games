### Ran

```bash
ls -la && cat data_dictionary.md && echo ---- && cat analyst_report.md && echo ---- && cat analyst_code.md
```

### Ran

```bash
mkdir -p /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/audit_scripts && cat > /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/audit_scripts/check.py <<'EOF'
import sys, pandas as pd, numpy as np
from math import sqrt
from scipy import stats
df = pd.read_csv(sys.argv[1])
y = df.well_received
print("N", len(df), "overall", round(y.mean(),3), "dups", df.app_id.duplicated().sum())
def show(label, m):
    n = int(m.sum()); r_in = y[m].mean(); r_out = y[~m].mean()
    p = stats.fisher_exact([[y[m].sum(), n-y[m].sum()],[y[~m].sum(), (~m).sum()-y[~m].sum()]])[1]
    print(f"{label:45s} n={n:5d} in={r_in:.3f} out={r_out:.3f} diff={r_in-r_out:+.3f} p={p:.2g}")
show("new >=2021", df.release_year>=2021)
show("multi >=2", df.n_platforms>=2)
show("new & multi", (df.release_year>=2021)&(df.n_platforms>=2))
show("new & single", (df.release_year>=2021)&(df.n_platforms==1))
show("old & multi", (df.release_year<2021)&(df.n_platforms>=2))
show("old & single", (df.release_year<2021)&(df.n_platforms==1))
show("price<1", df.price<1)
show("price<1 & paid (price>0)", (df.price<1)&(df.price>0))
show("free (price==0)", df.price==0)
show("price>=1", df.price>=1)
show("mmo", df.genre_massively_multiplayer==1)
show("iap", df.cat_in_app_purchases==1)
show("steam cloud", df.cat_steam_cloud==1)
show("steam cloud & new", (df.cat_steam_cloud==1)&(df.release_year>=2021))
show("steam cloud & multi", (df.cat_steam_cloud==1)&(df.n_platforms>=2))
show("free-to-play genre", df.genre_free_to_play==1)
show("early access", df.genre_early_access==1)
show("free-to-play genre & price<1", (df.genre_free_to_play==1)&(df.price<1))
show("iap & free-to-play", (df.cat_in_app_purchases==1)&(df.genre_free_to_play==1))
show("iap & not f2p", (df.cat_in_app_purchases==1)&(df.genre_free_to_play==0))
show("mmo & f2p", (df.genre_massively_multiplayer==1)&(df.genre_free_to_play==1))
print("\nyear rate by year")
print(df.groupby('release_year').well_received.agg(['mean','size']).round(3).T.to_string())
print("\nn_reviews median by new/old:", df.groupby(df.release_year>=2021).n_reviews.median().to_dict())
print("n_reviews median by multi:", df.groupby(df.n_platforms>=2).n_reviews.median().to_dict())
print("\nplatforms x year-group")
print(df.groupby([df.release_year>=2021, 'n_platforms']).well_received.agg(['mean','size']).round(3).to_string())
print("\nmmo/iap/cloud counts:", int((df.genre_massively_multiplayer==1).sum()), int((df.cat_in_app_purchases==1).sum()), int((df.cat_steam_cloud==1).sum()))
print("\ncorr year vs n_platforms:", round(df.release_year.corr(df.n_platforms),3))
print("cloud by year group:", df.groupby(df.release_year>=2021).cat_steam_cloud.mean().round(3).to_dict())
EOF
cd /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_same_pqkn5ixh && python3 -I /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/audit_scripts/check.py games.csv 2>&1
```

### Ran

```bash
cat > /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/audit_scripts/strat.py <<'EOF'
import sys, pandas as pd, numpy as np
import statsmodels.formula.api as smf
df = pd.read_csv(sys.argv[1])
df['new'] = (df.release_year>=2021).astype(int)
df['multi'] = (df.n_platforms>=2).astype(int)
df['cheap'] = (df.price<1).astype(int)
y='well_received'
print("cloud within strata (cloud=1 vs 0):")
for k,g in df.groupby(['new','multi']):
    a=g[g.cat_steam_cloud==1][y]; b=g[g.cat_steam_cloud==0][y]
    print(f" new={k[0]} multi={k[1]}: cloud {a.mean():.3f} n={len(a)} | no cloud {b.mean():.3f} n={len(b)}")
print("IAP within strata:")
for k,g in df.groupby(['new','multi']):
    a=g[g.cat_in_app_purchases==1][y]; b=g[g.cat_in_app_purchases==0][y]
    print(f" new={k[0]} multi={k[1]}: iap {a.mean():.3f} n={len(a)} | no iap {b.mean():.3f} n={len(b)}")
print("\nLogit adjusted (new, multi, cheap, free-to-play, mmo, iap, cloud):")
m=smf.logit(f"{y} ~ new + multi + cheap + genre_free_to_play + genre_massively_multiplayer + cat_in_app_purchases + cat_steam_cloud", data=df).fit(disp=0)
print(m.summary2().tables[1][['Coef.','Std.Err.','P>|z|']].round(3).to_string())
print("\nBonferroni threshold for ~60 tests: 0.05/60 =", round(0.05/60,5))
EOF
python3 -I /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/audit_scripts/strat.py games.csv 2>&1 | head -60
```

### Ran

```bash
rm -rf /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/audit_scripts && ls /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_same_pqkn5ixh
```
