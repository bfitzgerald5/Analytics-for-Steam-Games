### Ran

```bash
ls -la && cat data_dictionary.md && echo ---- && cat analyst_report.md && echo ---- && cat analyst_code.md && echo ---- && head -3 games.csv && wc -l games.csv
```

### Ran

```bash
mkdir -p /tmp/audit_scripts && cat > /tmp/audit_scripts/audit.py <<'EOF'
import pandas as pd, numpy as np, sys
from scipy import stats
df = pd.read_csv(sys.argv[1])
y = df.well_received
print('shape', df.shape, 'nulls', int(df.isna().sum().sum()), 'dup app_id', int(df.app_id.duplicated().sum()), 'dup name', int(df.name.duplicated().sum()))
print('base rate', round(y.mean(),4), 'label mismatch', int(((df.positive_ratio>=0.8).astype(int)!=y).sum()))
print('n_movies unique', df.n_movies.unique()[:5], 'year range', df.release_year.min(), df.release_year.max())
print('is_free mismatch', int(((df.price==0)!=(df.is_free==1)).sum()), 'free count', int((df.price==0).sum()))
print('n_reviews min', df.n_reviews.min(), 'median', df.n_reviews.median())

def rep(name, m):
    m = m.astype(bool)
    a, b = y[m], y[~m]
    p = stats.fisher_exact([[a.sum(), len(a)-a.sum()],[b.sum(), len(b)-b.sum()]])[1] if len(a)>0 and len(b)>0 else float('nan')
    print(f'{name:60s} n={m.sum():6d} in={a.mean():.3f} out={b.mean():.3f} diff={a.mean()-b.mean():+.3f} p={p:.2g}')

print('\n== Insight 1-3 & 5 base ==')
rep('MMO', df.genre_massively_multiplayer==1)
rep('IAP', df.cat_in_app_purchases==1)
rep('single_player', df.cat_single_player==1)
rep('full_controller', df.cat_full_controller_support==1)
rep('year>=2023', df.release_year>=2023)
m6 = (df.price>2.99)&(df.price<=14.99)
rep('price 2.99<p<=14.99', m6)

print('\n== Confounding checks ==')
print('MMO n by sp', pd.crosstab(df.genre_massively_multiplayer, df.cat_single_player).to_dict())
print('IAP vs MMO crosstab'); print(pd.crosstab(df.cat_in_app_purchases, df.genre_massively_multiplayer))
print('IAP vs free'); print(pd.crosstab(df.cat_in_app_purchases, df.is_free))
rep('IAP & not free', (df.cat_in_app_purchases==1)&(df.is_free==0))
rep('IAP & not free & not MMO', (df.cat_in_app_purchases==1)&(df.is_free==0)&(df.genre_massively_multiplayer==0))
rep('paid, no IAP', (df.cat_in_app_purchases==0)&(df.is_free==0))
rep('free', df.is_free==1)
rep('free & no IAP', (df.is_free==1)&(df.cat_in_app_purchases==0))
rep('single_player & not MMO', (df.cat_single_player==1)&(df.genre_massively_multiplayer==0))
rep('not single_player & not MMO', (df.cat_single_player==0)&(df.genre_massively_multiplayer==0))
rep('single_player & not MMO & not IAP', (df.cat_single_player==1)&(df.genre_massively_multiplayer==0)&(df.cat_in_app_purchases==0))
rep('not single & not MMO & not IAP', (df.cat_single_player==0)&(df.genre_massively_multiplayer==0)&(df.cat_in_app_purchases==0))
rep('multi_player cat', df.cat_multi_player==1)
rep('MMO & multi-player cat', (df.genre_massively_multiplayer==1)&(df.cat_multi_player==1))
print('single_player n within MMO', int(((df.cat_single_player==1)&(df.genre_massively_multiplayer==1)).sum()))

print('\n== Controller group robustness ==')
rep('full_controller & not single? -> single_player', (df.cat_full_controller_support==1)&(df.cat_single_player==1))
rep('full_controller & not single_player', (df.cat_full_controller_support==1)&(df.cat_single_player==0))
rep('no full_controller & single_player', (df.cat_full_controller_support==0)&(df.cat_single_player==1))
rep('partial controller', df.cat_partial_controller_support==1)
rep('tracked controller', df.cat_tracked_controller_support==1)
rep('any controller', (df.cat_full_controller_support+df.cat_partial_controller_support+df.cat_tracked_controller_support)>0)
rep('full controller & 2020+', (df.cat_full_controller_support==1)&(df.release_year>=2020))
rep('full controller & 2023+', (df.cat_full_controller_support==1)&(df.release_year>=2023))

print('\n== Release year ==')
g = df.groupby('release_year').well_received.agg(['size','mean']).round(3)
print(g.T.to_string())
rep('year>=2023 & single', (df.release_year>=2023)&(df.cat_single_player==1))
rep('year<2023 & single', (df.release_year<2023)&(df.cat_single_player==1))
rep('year>=2023 & not free', (df.release_year>=2023)&(df.is_free==0))
rep('year<2023 & not free', (df.release_year<2023)&(df.is_free==0))
rep('n_reviews>=100 & year>=2023', (df.n_reviews>=100)&(df.release_year>=2023))
rep('n_reviews>=100 & year<2023', (df.n_reviews>=100)&(df.release_year<2023))
print('median n_reviews by year>=2023', df[df.release_year>=2023].n_reviews.median(), 'earlier', df[df.release_year<2023].n_reviews.median())

print('\n== Price bands ==')
print(df.groupby(pd.cut(df.price,[-1,0,0.99,2.99,6.99,14.99,29.99,1000])).well_received.agg(['size','mean']).round(3).to_string())
rep('price==0 (free)', df.price==0)
rep('price<=2.99', df.price<=2.99)
rep('price 2.99-14.99 excl F2P', m6 & (df.genre_free_to_play==0))
rep('price 2.99-14.99 & not MMO', m6 & (df.genre_massively_multiplayer==0))
rep('price 2.99-14.99 & not IAP', m6 & (df.cat_in_app_purchases==0))
rep('price 2.99-14.99 & single', m6 & (df.cat_single_player==1))
rep('price>14.99', df.price>14.99)

print('\n== Insight 6 with analyst-style 4-quantile check ==')
df['pq']=pd.qcut(df.price.rank(method='first'),4,labels=False)
print(df.groupby('pq').agg(lo=('price','min'),hi=('price','max'),n=('well_received','size'),rate=('well_received','mean')).round(3).to_string())
EOF
python3 -I /tmp/audit_scripts/audit.py games.csv
```

### Ran

```bash
cat > /tmp/audit_scripts/check2.py <<'EOF'
import pandas as pd, sys
df = pd.read_csv(sys.argv[1]); y = df.well_received
def rep(n, m):
    m = m.astype(bool); print(f'{n:50s} n={m.sum():6d} in={y[m].mean():.3f} out={y[~m].mean():.3f}')
iap = df.cat_in_app_purchases==1; mmo = df.genre_massively_multiplayer==1; free = df.is_free==1
rep('IAP & not MMO', iap & ~mmo)
rep('IAP & not MMO & paid', iap & ~mmo & ~free)
rep('IAP & not MMO & free', iap & ~mmo & free)
rep('IAP & MMO', iap & mmo)
rep('no IAP & not MMO & paid', ~iap & ~mmo & ~free)
rep('no IAP & not MMO & free', ~iap & ~mmo & free)
rep('price > 2.99 (revised group)', df.price > 2.99)
rep('price <= 2.99', df.price <= 2.99)
rep('price>2.99 & not free-to-play genre', (df.price>2.99)&(df.genre_free_to_play==0))
acc = ['cat_camera_comfort','cat_captions_available','cat_custom_volume_controls','cat_full_controller_support','cat_stereo_sound','cat_playable_without_timed_input']
s = df[acc].sum(axis=1)
print(df.assign(s=s.clip(upper=3)).groupby('s').well_received.agg(['size','mean']).round(3).to_string())
print('acc>=3 without full controller:', df[(s>=3)&(df.cat_full_controller_support==0)].well_received.agg(['size','mean']).round(3).to_dict())
print('acc>=3 & ~full ctrl', ((s>=3)&(df.cat_full_controller_support==0)).sum())
print('full ctrl & captions', df[(df.cat_full_controller_support==1)].groupby('cat_captions_available').well_received.agg(['size','mean']).round(3).to_dict())
print('captions alone', df.groupby('cat_captions_available').well_received.agg(['size','mean']).round(3).to_dict())
print('camera alone', df.groupby('cat_camera_comfort').well_received.agg(['size','mean']).round(3).to_dict())
print('custom vol alone', df.groupby('cat_custom_volume_controls').well_received.agg(['size','mean']).round(3).to_dict())
EOF
python3 -I /tmp/audit_scripts/check2.py games.csv
```

### Ran

```bash
python3 -I -c "
import pandas as pd
df=pd.read_csv('games.csv'); y=df.well_received
g=(df.cat_in_app_purchases==1)&(df.is_free==1)
print('free&IAP', g.sum(), round(y[g].mean(),3), 'elsewhere', round(y[~g].mean(),3))
g2=(df.cat_in_app_purchases==1)&(df.is_free==1)&(df.genre_massively_multiplayer==0)
print('free&IAP&notMMO', g2.sum(), round(y[g2].mean(),3), 'elsewhere', round(y[~g2].mean(),3))
for c in ['cat_single_player','cat_full_controller_support']:
    m=df[c]==1; print(c, m.sum(), round(y[m].mean(),3), round(y[~m].mean(),3))
m=df.price>2.99; print('price>2.99', m.sum(), round(y[m].mean(),3), round(y[~m].mean(),3))
m=(df.genre_massively_multiplayer==1); print('mmo', m.sum(), round(y[m].mean(),3), round(y[~m].mean(),3))
m=df.release_year>=2023; print('2023+', m.sum(), round(y[m].mean(),3), round(y[~m].mean(),3))
" 
```
