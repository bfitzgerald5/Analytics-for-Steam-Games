### Ran

```bash
ls -la && wc -l games.csv && head -c 1500 games.csv && python3 -c "import pandas, numpy; print(pandas.__version__)"
```

### Ran

```bash
python3 -I -c "
import pandas as pd
df=pd.read_csv('games.csv')
print(df.shape)
print(df.isna().sum()[df.isna().sum()>0])
print('dup app_id',df.app_id.duplicated().sum(),'dup rows',df.duplicated().sum())
print(df[['release_year','price','required_age','achievements','n_platforms','n_languages','about_word_count','n_screenshots','n_movies','n_reviews','positive_ratio','well_received']].describe().T.to_string())
print('wr mean',df.well_received.mean())
print('wr consistency',((df.positive_ratio>=0.8).astype(int)!=df.well_received).sum())
print('n_reviews<20',(df.n_reviews<20).sum(), 'year<2006',(df.release_year<2006).sum())
print('is_free mismatch',((df.price==0).astype(int)!=df.is_free).sum())
print(df.release_month.value_counts().sort_index().to_dict()); print(df.release_dow.value_counts().sort_index().to_dict())
print(df.release_year.value_counts().sort_index().to_dict())
print('platform mismatch',((df.windows+df.mac+df.linux)!=df.n_platforms).sum())
print(df.groupby('well_received').size())
"

```

### Ran

```bash
python3 -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('games.csv')
y='well_received'
base=df[y].mean()
rows=[]
bins=[c for c in df.columns if c not in ['app_id','name','n_reviews','positive_ratio','well_received','n_movies']]
for c in bins:
    if df[c].nunique()<=2:
        for v in [0,1]:
            m=df[c]==v; n=m.sum()
            if 30<=n<=len(df)-30:
                rows.append((c,'==',v,n,df.loc[m,y].mean(),df.loc[~m,y].mean()))
    else:
        q=df[c].quantile([0.2,0.4,0.6,0.8]).unique()
        for t in q:
            for op in ['<=','>']:
                m = df[c]<=t if op=='<=' else df[c]>t
                n=m.sum()
                if 100<=n<=len(df)-100:
                    rows.append((c,op,t,n,df.loc[m,y].mean(),df.loc[~m,y].mean()))
r=pd.DataFrame(rows,columns=['col','op','val','n','rate_in','rate_out'])
r['diff']=r.rate_in-r.rate_out
pd.set_option('display.width',200)
print('base',base)
print(r.reindex(r['diff'].abs().sort_values(ascending=False).index).head(45).to_string())
"

```

### Ran

```bash
python3 -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('games.csv')
y='well_received'
def show(name,m):
    print(f'{name:70s} n={m.sum():6d} in={df.loc[m,y].mean():.3f} out={df.loc[~m,y].mean():.3f}')
show('mmo',df.genre_massively_multiplayer==1)
show('iap',df.cat_in_app_purchases==1)
show('f2p',df.genre_free_to_play==1)
show('is_free',df.is_free==1)
show('early_access',df.genre_early_access==1)
show('iap & not f2p',(df.cat_in_app_purchases==1)&(df.genre_free_to_play==0))
show('iap & f2p',(df.cat_in_app_purchases==1)&(df.genre_free_to_play==1))
show('f2p & no iap',(df.cat_in_app_purchases==0)&(df.genre_free_to_play==1))
show('mmo & iap',(df.genre_massively_multiplayer==1)&(df.cat_in_app_purchases==1))
show('mmo & not f2p',(df.genre_massively_multiplayer==1)&(df.genre_free_to_play==0))
show('camera_comfort',df.cat_camera_comfort==1)
show('custom_volume',df.cat_custom_volume_controls==1)
show('either a11y',(df.cat_camera_comfort==1)|(df.cat_custom_volume_controls==1)|(df.cat_captions_available==1))
show('steam_cloud',df.cat_steam_cloud==1)
show('steam_cloud & single',(df.cat_steam_cloud==1)&(df.cat_single_player==1))
show('single_player==0',df.cat_single_player==0)
show('year>=2020',df.release_year>=2020)
show('year<=2016',df.release_year<=2016)
show('year>=2020 & sp',(df.release_year>=2020)&(df.cat_single_player==1))
show('nonsp & mmo',(df.cat_single_player==0)&(df.genre_massively_multiplayer==1))
show('price>=2 and sp', (df.price>=2)&(df.cat_single_player==1))
show('price<2',df.price<2)
show('price>=2',df.price>=2)
show('free',df.price==0)
show('achievements==0',df.achievements==0)
show('ach>0',df.achievements>0)
show('ach>=30',df.achievements>=30)
show('n_platforms>=2',df.n_platforms>=2)
show('linux',df.linux==1)
print(df.groupby(pd.cut(df.release_year,[2005,2010,2014,2016,2018,2020,2022,2025]))[y].agg(['mean','size']))
print(df.groupby(pd.cut(df.price,[-0.01,0,1,2,5,10,20,300]))[y].agg(['mean','size']))
print(df.groupby(pd.cut(df.achievements,[-1,0,10,30,100,10000]))[y].agg(['mean','size']))
print(df.groupby(pd.cut(df.n_screenshots,[-1,3,6,9,12,300]))[y].agg(['mean','size']))
print(df.groupby(pd.cut(df.about_word_count,[-1,50,150,300,600,20000]))[y].agg(['mean','size']))
print(df.groupby(pd.cut(df.n_languages,[-1,1,3,7,15,200]))[y].agg(['mean','size']))
"

```

### Ran

```bash
python3 -I -c "
import pandas as pd, numpy as np, json
df=pd.read_csv('games.csv')
y='well_received'
def ev(conds):
    m=pd.Series(True,index=df.index)
    for c,o,v in conds:
        s=df[c]
        m&={'==':s==v,'!=':s!=v,'<':s<v,'<=':s<=v,'>':s>v,'>=':s>=v}[o]
    return m
cands={
 'mmo':[['genre_massively_multiplayer','==',1]],
 'iap':[['cat_in_app_purchases','==',1]],
 'vol':[['cat_custom_volume_controls','==',1]],
 'cloud':[['cat_steam_cloud','==',1]],
 'yr':[['release_year','>=',2020]],
 'price':[['price','>=',5],['price','<=',10]],
 'plat':[['n_platforms','>=',2]],
 'linux':[['linux','==',1]],
}
for k,c in cands.items():
    m=ev(c); print(k, m.sum(), round(df.loc[m,y].mean(),3), round(df.loc[~m,y].mean(),3))
print('--- robustness')
for k,c in [('cloud',[['cat_steam_cloud','==',1]]),('vol',[['cat_custom_volume_controls','==',1]]),('plat',[['n_platforms','>=',2]]),('price',[['price','>=',5],['price','<=',10]])]:
    for lo,hi in [(2006,2019),(2020,2025)]:
        yr=(df.release_year>=lo)&(df.release_year<=hi)
        m=ev(c)&yr; o=(~ev(c))&yr
        print(k,lo,hi,'in',m.sum(),round(df.loc[m,y].mean(),3),'out',o.sum(),round(df.loc[o,y].mean(),3))
print('plat vs linux overlap', (ev([['n_platforms','>=',2]])&ev([['linux','==',1]])).sum(), ev([['linux','==',1]]).sum())
print('mmo single-player', ev([['genre_massively_multiplayer','==',1],['cat_single_player','==',0]]).sum())
"

```
