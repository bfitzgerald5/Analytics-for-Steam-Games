### Ran

```bash
ls -la && cat data_dictionary.md && wc -l games.csv && head -3 games.csv
```

### Ran

```bash
python3 -I -c "
import pandas as pd
print(pd.__version__)
df=pd.read_csv('games.csv')
print(df.shape, df.well_received.mean())
print(df.describe().T[['mean','min','max']].to_string())
" 2>&1 | head -150
```

### Ran

```bash
python3 -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('games.csv')
print('dup app_id',df.app_id.duplicated().sum(),'dup name',df.name.duplicated().sum(),'nulls',df.isna().sum().sum())
print('wr vs pr consistent', ((df.positive_ratio>=0.8).astype(int)==df.well_received).mean())
print(df.release_year.value_counts().sort_index().to_string())
print('price>0 & is_free', ((df.price>0)&(df.is_free==1)).sum(), 'price==0 & !free',((df.price==0)&(df.is_free==0)).sum())
" 2>&1
```

### Ran

```bash
python3 -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('games.csv')
excl={'app_id','name','n_reviews','positive_ratio','well_received','n_movies'}
y=df.well_received
base=y.mean()
rows=[]
for c in df.columns:
    if c in excl: continue
    x=df[c]
    if x.nunique()<=2:
        for v in sorted(x.unique()):
            m=x==v; n=m.sum()
            if 40<=n<=1460:
                rows.append((c,'==',v,n,y[m].mean(),y[~m].mean()))
    else:
        qs=sorted(set(x.quantile([.2,.25,.33,.4,.5,.6,.67,.75,.8]).round(4)))
        for t in qs:
            for op in ['<=','>=']:
                m=(x<=t) if op=='<=' else (x>=t)
                n=m.sum()
                if 150<=n<=1350:
                    rows.append((c,op,t,n,y[m].mean(),y[~m].mean()))
r=pd.DataFrame(rows,columns=['col','op','v','n','rate_in','rate_out'])
r['diff']=r.rate_in-r.rate_out
r=r.reindex(r['diff'].abs().sort_values(ascending=False).index)
print('base',round(base,3))
print(r.head(60).round(3).to_string())
" 2>&1
```

### Ran

```bash
python3 -I -c "
import pandas as pd, numpy as np
df=pd.read_csv('games.csv')
y=df.well_received
for c in ['about_word_count','n_screenshots','n_languages','achievements','price','release_month','release_dow']:
    q=pd.qcut(df[c].rank(method='first'),5,labels=False)
    print(c, df.groupby(q)[c].agg(['min','max']).values.tolist(), y.groupby(q).mean().round(3).tolist())
print(df.groupby('release_dow').well_received.agg(['mean','size']).round(3).T.to_string())
print(df.groupby('release_month').well_received.agg(['mean','size']).round(3).T.to_string())
print(df.groupby(['is_free']).well_received.agg(['mean','size']))
print(df.groupby('n_platforms').well_received.agg(['mean','size']))
print(df.groupby(pd.cut(df.price,[-1,0,1,5,10,20,60,200])).well_received.agg(['mean','size']))
" 2>&1
```

### Ran

```bash
cd /private/var/floders 2>/dev/null; cd /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/analyst_gl6djn1j && python3 -I -c "
import pandas as pd, json
df=pd.read_csv('games.csv')
ops={'==':lambda a,b:a==b,'!=':lambda a,b:a!=b,'<':lambda a,b:a<b,'<=':lambda a,b:a<=b,'>':lambda a,b:a>b,'>=':lambda a,b:a>=b,'in':lambda a,b:a.isin(b)}
groups={
 'new':[['release_year','>=',2021]],
 'multi':[['n_platforms','>=',2]],
 'cheap':[['price','<',1]],
 'mmo':[['genre_massively_multiplayer','==',1]],
 'iap':[['cat_in_app_purchases','==',1]],
 'lang':[['n_languages','>=',9]],
 'cloud':[['cat_steam_cloud','==',1]],
 'single_off':[['cat_single_player','==',0]],
 'racing_sports':[['genre_racing','==',1]],
}
y=df.well_received
for k,g in groups.items():
    m=pd.Series(True,index=df.index)
    for c,o,v in g: m&=ops[o](df[c],v)
    print(k, int(m.sum()), round(y[m].mean(),3), round(y[~m].mean(),3))
# check new+multi interaction and year>=2023 
m=(df.release_year>=2021)&(df.n_platforms>=2); print('new&multi',m.sum(),round(y[m].mean(),3))
m=(df.price<1); print('cheap check', m.sum(), round(y[m].mean(),3))
m=(df.n_platforms==1)&(df.release_year<2021); print('old single-plat',m.sum(),round(y[m].mean(),3))
" 2>&1
```
