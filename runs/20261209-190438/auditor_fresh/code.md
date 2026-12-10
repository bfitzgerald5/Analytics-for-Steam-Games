### Ran

```bash
ls -la && cat data_dictionary.md && echo ---- && cat analyst_report.md && echo ---- && cat analyst_code.md && echo ---- && wc -l games.csv && head -3 games.csv
```

### Ran

```bash
python3 -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('games.csv'); y=df.well_received
print('N',len(df),'rate',round(y.mean(),3),'nan',df.isna().sum().sum(), 'dup app',df.app_id.duplicated().sum())
print('n_movies uniq',df.n_movies.unique(), 'year range',df.release_year.min(),df.release_year.max())
print('is_free vs price0 mismatch',((df.price==0)!=(df.is_free==1)).sum())
print('n_reviews min',df.n_reviews.min())
def ev(name,m):
    m=pd.Series(m,index=df.index)
    n=int(m.sum()); r=y[m].mean(); re=y[~m].mean()
    se=np.sqrt(r*(1-r)/n) if n else np.nan
    print(f'{name:40s} n={n:4d} in={r:.3f} (+-{1.96*se:.3f}) else={re:.3f} diff={r-re:+.3f}')
ev('cloud',df.cat_steam_cloud==1)
ev('free',df.is_free==1)
ev('paid',df.is_free==0)
ev('mmo',df.genre_massively_multiplayer==1)
ev('iap',df.cat_in_app_purchases==1)
ev('volume',df.cat_custom_volume_controls==1)
ev('plat3',df.n_platforms==3)
ev('plat1',df.n_platforms==1)
ev('year>=2024',df.release_year>=2024)
ev('year<2024',df.release_year<2024)
print(df.groupby('release_year').well_received.agg(['mean','size']).to_string())
print(pd.crosstab(df.cat_steam_cloud, df.n_platforms))
print(pd.crosstab(df.is_free, df.genre_free_to_play))
"

```

### Ran

```bash
python3 -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('games.csv'); y=df.well_received
print('mmo x free', pd.crosstab(df.genre_massively_multiplayer, df.is_free).to_string())
print('iap x free', pd.crosstab(df.cat_in_app_purchases, df.is_free).to_string())
print('iap x mmo', pd.crosstab(df.cat_in_app_purchases, df.genre_massively_multiplayer).to_string())
m=df.genre_massively_multiplayer==1
print('mmo & paid', round(y[m&(df.is_free==0)].mean(),3), int((m&(df.is_free==0)).sum()))
i=df.cat_in_app_purchases==1
print('iap & paid', round(y[i&(df.is_free==0)].mean(),3), int((i&(df.is_free==0)).sum()), 'paid elsewhere', round(y[(df.is_free==0)&~i].mean(),3))
print('free & not iap', round(y[(df.is_free==1)&~i].mean(),3), int(((df.is_free==1)&~i).sum()))
p=df.n_platforms==1
print('plat1 rate',round(y[p].mean(),3),int(p.sum()),'rest',round(y[~p].mean(),3),int((~p).sum()))
print('cloud within plat1', round(y[p&(df.cat_steam_cloud==1)].mean(),3), round(y[p&(df.cat_steam_cloud==0)].mean(),3))
print('cloud within paid', round(y[(df.is_free==0)&(df.cat_steam_cloud==1)].mean(),3), round(y[(df.is_free==0)&(df.cat_steam_cloud==0)].mean(),3))
v=df.cat_custom_volume_controls==1
print('vol by year>=2024 share', round(df.release_year[v].ge(2024).mean(),3), 'overall', round(df.release_year.ge(2024).mean(),3))
print('cloud by year>=2024 share', round(df.release_year[df.cat_steam_cloud==1].ge(2024).mean(),3))
print('recent within cloud', round(y[(df.cat_steam_cloud==1)&(df.release_year>=2024)].mean(),3), round(y[(df.cat_steam_cloud==1)&(df.release_year<2024)].mean(),3))
"

```

### Ran

```bash
python3 -I -c "
import pandas as pd
df=pd.read_csv('games.csv'); y=df.well_received
for lab,m in [('recent',df.release_year>=2024),('older',df.release_year<2024)]:
    for name,g in [('volume',df.cat_custom_volume_controls==1),('cloud',df.cat_steam_cloud==1),('plat1',df.n_platforms==1),('mmo',df.genre_massively_multiplayer==1),('free',df.is_free==1)]:
        a=m&g; b=m&~g
        print(lab,name,'in n=',int(a.sum()),round(y[a].mean(),3),'else',round(y[b].mean(),3) if b.sum() else None, 'n_else',int(b.sum()))
"

```
