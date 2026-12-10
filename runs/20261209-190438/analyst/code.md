### Ran

```bash
cat data_dictionary.md; echo ---; head -3 games.csv; wc -l games.csv
```

### Ran

```bash
mkdir -p /tmp/analysis_scripts 2>/dev/null; cd "$(pwd)" && python3 -I -c "
import pandas as pd
df=pd.read_csv('games.csv')
print(df.shape, df.well_received.mean().round(3), df.isna().sum().sum())
print(df.describe().T[['mean','min','max']].to_string())
"
```

### Ran

```bash
python3 -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('games.csv')
y=df.well_received
excl={'app_id','name','n_reviews','positive_ratio','well_received','n_movies'}
cols=[c for c in df.columns if c not in excl]
rows=[]
for c in cols:
    if df[c].nunique()<=2:
        for v in [0,1]:
            m=df[c]==v
            if 20<=m.sum()<=1480: rows.append((c,'==',v,m.sum(),y[m].mean()))
    else:
        for q in [0.25,0.5,0.75]:
            t=df[c].quantile(q)
            for op,m in [('<=',df[c]<=t),('>',df[c]>t)]:
                if 20<=m.sum()<=1480: rows.append((c,op,t,m.sum(),y[m].mean()))
r=pd.DataFrame(rows,columns=['col','op','val','n','rate'])
r['lift']=r.rate-y.mean()
print(r.reindex(r.lift.abs().sort_values(ascending=False).index).head(45).to_string())
"
```

### Ran

```bash
python3 -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('games.csv')
y=df.well_received
def ev(name,m):
    n=int(m.sum()); r=y[m].mean(); re=y[~m].mean()
    se=np.sqrt(r*(1-r)/n) if n else np.nan
    print(f'{name:55s} n={n:4d} in={r:.3f} (±{1.96*se:.3f}) else={re:.3f}')
ev('mmo',df.genre_massively_multiplayer==1)
ev('iap',df.cat_in_app_purchases==1)
ev('racing',df.genre_racing==1)
ev('sports',df.genre_sports==1)
ev('f2p',df.genre_free_to_play==1)
ev('camera',df.cat_camera_comfort==1)
ev('stereo',df.cat_stereo_sound==1)
ev('volume',df.cat_custom_volume_controls==1)
ev('playable_wo_timed',df.cat_playable_without_timed_input==1)
acc=(df[['cat_camera_comfort','cat_stereo_sound','cat_custom_volume_controls','cat_captions_available','cat_full_controller_support']].sum(axis=1)>=2)
ev('>=2 accessibility cats',acc)
ev('acc0',df[['cat_camera_comfort','cat_stereo_sound','cat_custom_volume_controls','cat_captions_available','cat_full_controller_support']].sum(axis=1)==0)
ev('n_platforms==3',df.n_platforms==3)
ev('n_platforms==1',df.n_platforms==1)
ev('year>=2024',df.release_year>=2024)
ev('year<=2015',df.release_year<=2015)
ev('steam_cloud',df.cat_steam_cloud==1)
ev('achievements>0',df.achievements>0)
ev('languages>=10',df.n_languages>=10)
ev('languages<=2',df.n_languages<=2)
ev('screens>=10',df.n_screenshots>=10)
ev('screens<=3',df.n_screenshots<=3)
ev('about>=500',df.about_word_count>=500)
ev('about<100',df.about_word_count<100)
ev('website',df.has_website==1)
ev('selfpub',df.self_published==1)
ev('selfpub0',df.self_published==0)
ev('early_access',df.genre_early_access==1)
ev('indie',df.genre_indie==1)
ev('sp',df.cat_single_player==1)
ev('coop',df.cat_co_op==1)
ev('pvp',df.cat_pvp==1)
ev('vr',df.cat_vr_only==1)
ev('price>=20',df.price>=20)
ev('free',df.is_free==1)
ev('price 0.01-9.99',(df.price>0)&(df.price<10))
print(df.groupby(pd.cut(df.n_screenshots,[-1,2,5,10,20,200])).well_received.agg(['mean','size']))
print(df.groupby(pd.cut(df.about_word_count,[-1,50,150,300,600,5000])).well_received.agg(['mean','size']))
print(df.groupby(pd.cut(df.achievements,[-1,0,10,30,100,10000])).well_received.agg(['mean','size']))
print(df.groupby('release_year').well_received.agg(['mean','size']).to_string())
"
```

### Ran

```bash
rmdir /tmp/analysis_scripts 2>/dev/null; python3 -I -c "
import pandas as pd
df=pd.read_csv('games.csv'); y=df.well_received
G={'mmo':[('genre_massively_multiplayer','==',1)],'iap':[('cat_in_app_purchases','==',1)],'free':[('is_free','==',1)],
'vol':[('cat_custom_volume_controls','==',1)],'cloud':[('cat_steam_cloud','==',1)],'plat3':[('n_platforms','==',3)],'recent':[('release_year','>=',2024)]}
for k,g in G.items():
    m=pd.Series(True,index=df.index)
    for c,o,v in g: m&=df[c]==v
    print(k,int(m.sum()),round(y[m].mean(),3),round(y[~m].mean(),3))
"
```
