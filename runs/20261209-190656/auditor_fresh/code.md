### Ran

```bash
ls -la && cat data_dictionary.md && echo ---- && cat analyst_report.md && echo ---- && cat analyst_code.md && echo ---- && head -3 games.csv && wc -l games.csv
```

### Ran

```bash
mkdir -p /tmp/audit_scripts && cat > /tmp/audit_scripts/check.py <<'EOF'
import pandas as pd, numpy as np
df = pd.read_csv('games.csv')
y = df.well_received
print('n', len(df), 'base', round(y.mean(),3), 'dups', df.app_id.duplicated().sum(), 'nulls', df.isna().sum().sum())
print('year counts', df.release_year.value_counts().sort_index().to_dict())
def show(name, m):
    print(f"{name:45s} n_in={int(m.sum()):5d} rate_in={y[m].mean():.3f} rate_out={y[~m].mean():.3f} diff={y[m].mean()-y[~m].mean():+.3f}")
show('year>=2021', df.release_year>=2021)
show('year<2021', df.release_year<2021)
show('n_platforms>=2', df.n_platforms>=2)
show('n_platforms==1', df.n_platforms==1)
show('year>=2021 & multi', (df.release_year>=2021)&(df.n_platforms>=2))
show('year<2021 & multi', (df.release_year<2021)&(df.n_platforms>=2))
show('year>=2021 & single', (df.release_year>=2021)&(df.n_platforms==1))
show('year<2021 & single', (df.release_year<2021)&(df.n_platforms==1))
show('price<1', df.price<1)
show('is_free==1', df.is_free==1)
show('price>0 & price<1', (df.price>0)&(df.price<1))
show('price<1 & not free_to_play', (df.price<1)&(df.genre_free_to_play==0))
show('free_to_play', df.genre_free_to_play==1)
show('mmo', df.genre_massively_multiplayer==1)
show('mmo & not f2p', (df.genre_massively_multiplayer==1)&(df.genre_free_to_play==0))
show('mmo & price>=1', (df.genre_massively_multiplayer==1)&(df.price>=1))
show('iap', df.cat_in_app_purchases==1)
show('iap & not f2p', (df.cat_in_app_purchases==1)&(df.genre_free_to_play==0))
show('iap & price>=1', (df.cat_in_app_purchases==1)&(df.price>=1))
show('f2p & iap', (df.cat_in_app_purchases==1)&(df.genre_free_to_play==1))
show('steam_cloud', df.cat_steam_cloud==1)
show('steam_cloud & year>=2021', (df.cat_steam_cloud==1)&(df.release_year>=2021))
show('steam_cloud & year<2021', (df.cat_steam_cloud==1)&(df.release_year<2021))
show('steam_cloud & multi', (df.cat_steam_cloud==1)&(df.n_platforms>=2))
show('steam_cloud & single-plat', (df.cat_steam_cloud==1)&(df.n_platforms==1))
show('no cloud & multi', (df.cat_steam_cloud==0)&(df.n_platforms>=2))
print()
print('by year'); print(df.groupby('release_year').well_received.agg(['mean','size']).round(3).T.to_string())
print('cloud share by year'); print(df.groupby('release_year').cat_steam_cloud.mean().round(2).to_dict())
print('multi share by year'); print(df.groupby('release_year').n_platforms.apply(lambda s:(s>=2).mean()).round(2).to_dict())
print('free share by year'); print(df.groupby('release_year').is_free.mean().round(2).to_dict())
print('mmo rows'); print(df[df.genre_massively_multiplayer==1][['release_year','price','is_free','genre_free_to_play','cat_in_app_purchases','n_platforms','well_received']].describe(include='all').T[['mean','min','max']].to_string())
print('f2p vs well_received', df.groupby('genre_free_to_play').well_received.agg(['mean','size']).round(3).to_dict())
print('is_free vs price check', ((df.price==0)!=(df.is_free==1)).sum())
print('reviews by year'); print(df.groupby('release_year').n_reviews.median().to_dict())
print('n_reviews min', df.n_reviews.min())
EOF
python3 -I /tmp/audit_scripts/check.py
```

### Ran

```bash
cat > /tmp/audit_scripts/check2.py <<'EOF'
import pandas as pd, numpy as np
from scipy import stats
df = pd.read_csv('games.csv')
y = df.well_received
new = df.release_year>=2021
def strat(name, g):
    # rate with g vs without g, within each era, and era-pooled
    out=[]
    for era,mask in [('old',~new),('new',new)]:
        a=mask&g; b=mask&~g
        ra=y[a].mean() if a.sum() else float('nan'); rb=y[b].mean() if b.sum() else float('nan')
        out.append(f"{era}: in={ra:.3f}(n={a.sum()}) out={rb:.3f}(n={b.sum()})")
    p=stats.fisher_exact(pd.crosstab(g,y).values)[1] if g.sum()>0 else float('nan')
    # binomial test of in-group rate vs overall base
    bp=stats.binomtest(int(y[g].sum()),int(g.sum()),y.mean()).pvalue
    print(f"{name:22s} n={int(g.sum()):4d} rate={y[g].mean():.3f} fisher_p={p:.4f} binom_vs_base_p={bp:.4f} | "+' | '.join(out))
strat('recent', new)
strat('multi', df.n_platforms>=2)
strat('recent&multi', new&(df.n_platforms>=2))
strat('price<1', df.price<1)
strat('price<1 paid', (df.price<1)&(df.price>0))
strat('free(price==0)', df.price==0)
strat('mmo', df.genre_massively_multiplayer==1)
strat('iap', df.cat_in_app_purchases==1)
strat('steam_cloud', df.cat_steam_cloud==1)
print()
# within-era comparisons for cloud and IAP / mmo (group vs non-group inside same era)
for name,g in [('cloud',df.cat_steam_cloud==1),('iap',df.cat_in_app_purchases==1),('mmo',df.genre_massively_multiplayer==1),('price<1',df.price<1)]:
    for era,mask in [('old',~new),('new',new)]:
        pass
# recent-only: cloud vs no-cloud; multi vs single
r=df[new]
print('recent cloud', r.groupby('cat_steam_cloud').well_received.agg(['mean','size']).round(3).to_dict())
print('recent multi', r.groupby(r.n_platforms>=2).well_received.agg(['mean','size']).round(3).to_dict())
print('recent multi&cloud', r.groupby([r.n_platforms>=2, r.cat_steam_cloud]).well_received.agg(['mean','size']).round(3).to_string())
print('old multi&cloud', df[~new].groupby([df[~new].n_platforms>=2, df[~new].cat_steam_cloud]).well_received.agg(['mean','size']).round(3).to_string())
# IAP and MMO inside F2P / paid
f=df.genre_free_to_play==1
print('f2p: iap vs not', df[f].groupby('cat_in_app_purchases').well_received.agg(['mean','size']).round(3).to_dict())
print('paid: iap vs not', df[~f].groupby('cat_in_app_purchases').well_received.agg(['mean','size']).round(3).to_dict())
print('iap year', df[df.cat_in_app_purchases==1].release_year.describe()[['mean','50%']].to_dict())
print('mmo year', df[df.genre_massively_multiplayer==1].release_year.describe()[['mean','50%']].to_dict())
print('price<1 year median', df[df.price<1].release_year.median(), 'share new', round(new[df.price<1].mean(),3), 'overall share new', round(new.mean(),3))
print('price<1 values', df[(df.price<1)&(df.price>0)].price.value_counts().head().to_dict())
print('price<1 by era', df[df.price<1].groupby(new[df.price<1]).well_received.agg(['mean','size']).round(3).to_dict())
print('price>=1 by era', df[df.price>=1].groupby(new[df.price>=1]).well_received.agg(['mean','size']).round(3).to_dict())
# how many groups would a scan of this size find by chance? quick multiplicity check
rng=np.random.default_rng(0)
print('n games with mmo',int((df.genre_massively_multiplayer==1).sum()))
EOF
python3 -I /tmp/audit_scripts/check2.py
```
