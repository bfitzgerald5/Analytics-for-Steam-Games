### Ran

```bash
ls -la && cat data_dictionary.md && echo ---- && cat analyst_report.md && echo ---- && cat analyst_code.md
```

### Ran

```bash
python3 -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('games.csv'); y=df.well_received
print(df.shape, df.isna().sum().sum(), y.mean().round(4), ((df.positive_ratio>=0.8)!=y.astype(bool)).sum())
def rep(name,m):
    m=m.astype(bool)
    print(f'{name:55s} n={m.sum():6d} in={y[m].mean():.3f} out={y[~m].mean():.3f} diff={y[m].mean()-y[~m].mean():+.3f}')
rep('MMO',df.genre_massively_multiplayer==1)
rep('IAP',df.cat_in_app_purchases==1)
rep('single',df.cat_single_player==1)
rep('multi',df.cat_multi_player==1)
rep('year>=2023',df.release_year>=2023)
for yr,g in df.groupby('release_year'): print(yr,len(g),round(g.well_received.mean(),3), round(g.n_reviews.median()))
rep('full ctrl',df.cat_full_controller_support==1)
rep('price 2.99<p<=14.99',(df.price>2.99)&(df.price<=14.99))
rep('free',df.price==0)
print(df.groupby(pd.cut(df.price,[-1,0,2.99,14.99,29.99,1000])).well_received.agg(['size','mean']).round(3))
"

```

### Ran

```bash
python3 -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('games.csv'); y=df.well_received
mmo=df.genre_massively_multiplayer==1; iap=df.cat_in_app_purchases==1; f2p=df.genre_free_to_play==1
sp=df.cat_single_player==1; fc=df.cat_full_controller_support==1; yr=df.release_year>=2023
print('overlap MMO&IAP',(mmo&iap).sum(),'IAP&F2P',(iap&f2p).sum(),'MMO&F2P',(mmo&f2p).sum(), 'MMO&single',(mmo&sp).sum())
def rep(name,m,base=None):
    m=m.astype(bool)
    print(f'{name:60s} n={m.sum():6d} in={y[m].mean():.3f} out={y[~m].mean():.3f}')
print('--IAP strata')
rep('IAP & not MMO',iap&~mmo); rep('not IAP & not MMO',~iap&~mmo)
rep('IAP & not F2P',iap&~f2p); rep('not IAP & not F2P',~iap&~f2p)
print('--MMO strata')
rep('MMO & not IAP',mmo&~iap); rep('not MMO & not IAP',~mmo&~iap)
rep('MMO & not F2P',mmo&~f2p); rep('not MMO & not F2P',~mmo&~f2p)
print('--single-player strata')
rep('single & not MMO&IAP',sp&~mmo&~iap); rep('not single & not MMO&IAP',~sp&~mmo&~iap)
rep('single & multi=0',sp&(df.cat_multi_player==0)); rep('not single & multi=0',~sp&(df.cat_multi_player==0))
print(pd.crosstab(df.cat_single_player, df.cat_multi_player))
rep('single & pre2023',sp&~yr); rep('not single & pre2023',~sp&~yr)
rep('single & 2023+',sp&yr); rep('not single & 2023+',~sp&yr)
print('--year (2023+) strata')
rep('2023+ & free',yr&(df.price==0)); rep('pre & free',~yr&(df.price==0))
rep('2023+ & not free & not MMO&IAP',yr&(df.price>0)&~mmo&~iap); rep('pre & not free & not MMO&IAP',~yr&(df.price>0)&~mmo&~iap)
print('--full controller strata')
rep('fc & pre2023',fc&~yr); rep('no fc & pre2023',~fc&~yr)
rep('fc & 2023+',fc&yr); rep('no fc & 2023+',~fc&yr)
rep('fc & single',fc&sp); rep('no fc & single',~fc&sp)
rep('fc & not single',fc&~sp); rep('no fc & not single',~fc&~sp)
print('fc n_platforms', df.groupby('cat_full_controller_support').n_platforms.mean().round(2).to_dict(), 'fc & windows-only', rep.__name__)
print(pd.crosstab(fc, df.linux))
print(df.groupby(fc).n_screenshots.median().to_dict(), df.groupby(fc).n_languages.median().to_dict())
print(df.groupby(fc).release_year.median().to_dict())
"

```

### Ran

```bash
python3 -I -c "
import pandas as pd
df=pd.read_csv('games.csv'); y=df.well_received
fc=df.cat_full_controller_support==1
pm=(df.price>2.99)&(df.price<=14.99)
print('price band complement', round(y[~pm].mean(),3), (~pm).sum(), ' <=2.99 incl free', round(y[df.price<=2.99].mean(),3))
print('fc in lang>=5', round(y[fc&(df.n_languages>=5)].mean(),3), round(y[~fc&(df.n_languages>=5)].mean(),3))
print('fc in lang<5', round(y[fc&(df.n_languages<5)].mean(),3), round(y[~fc&(df.n_languages<5)].mean(),3))
print('fc in screenshots>=8', round(y[fc&(df.n_screenshots>=8)].mean(),3), round(y[~fc&(df.n_screenshots>=8)].mean(),3))
print('fc in screenshots<8', round(y[fc&(df.n_screenshots<8)].mean(),3), round(y[~fc&(df.n_screenshots<8)].mean(),3))
print('fc in MMO|IAP', round(y[fc&((df.genre_massively_multiplayer==1)|(df.cat_in_app_purchases==1))].mean(),3), round(y[~fc&((df.genre_massively_multiplayer==1)|(df.cat_in_app_purchases==1))].mean(),3))
"

```
