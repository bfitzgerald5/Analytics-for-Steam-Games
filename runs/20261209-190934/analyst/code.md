### Ran

```bash
ls -la && cat data_dictionary.md && wc -l games.csv && head -3 games.csv
```

### Ran

```bash
python3 -I - <<'EOF'
import csv, collections
rows=list(csv.DictReader(open('games.csv',encoding='utf-8')))
print(len(rows), 'rows')
print('dup app_id', len(rows)-len({r['app_id'] for r in rows}))
print('dup name', len(rows)-len({r['name'] for r in rows}))
empty={k:sum(1 for r in rows if r[k].strip()=='') for k in rows[0]}
print({k:v for k,v in empty.items() if v})
wr=[int(r['well_received']) for r in rows]
print('base rate', sum(wr)/len(wr))
# check well_received consistent with positive_ratio
bad=sum(1 for r in rows if (float(r['positive_ratio'])>=0.8)!=(r['well_received']=='1'))
print('inconsistent label', bad)
import statistics
for k in ['release_year','price','n_reviews','achievements','n_languages','about_word_count','n_screenshots','n_movies','n_platforms']:
    vals=[float(r[k]) for r in rows if r[k]!='']
    print(k, min(vals), statistics.median(vals), max(vals))
print(collections.Counter(r['required_age'] for r in rows))
print(collections.Counter(r['release_dow'] for r in rows))
print(collections.Counter(r['release_month'] for r in rows))
EOF
python3 -I -c "import pandas, sklearn; print('pandas ok')" 2>&1 | tail -1
```

### Ran

```bash
python3 -I - <<'EOF'
import pandas as pd, numpy as np
df=pd.read_csv('games.csv')
y=df.well_received
base=y.mean()
feats=[c for c in df.columns if c not in ('app_id','name','n_reviews','positive_ratio','well_received')]
out=[]
for c in feats:
    if df[c].nunique()<=2:
        for v in sorted(df[c].unique()):
            m=df[c]==v
            if m.sum()>=30: out.append((c,'==',v,m.sum(),y[m].mean(),y[~m].mean()))
    else:
        for q in [0.25,0.5,0.75]:
            t=df[c].quantile(q)
            for op,m in [('<=',df[c]<=t),('>',df[c]>t)]:
                if 30<=m.sum()<=len(df)-30: out.append((c,op,t,m.sum(),y[m].mean(),y[~m].mean()))
o=pd.DataFrame(out,columns=['f','op','v','n','rin','rout'])
o['lift']=o.rin-o.rout
print('base',round(base,3))
print(o.reindex(o.lift.abs().sort_values(ascending=False).index).head(40).to_string())
EOF
```

### Ran

```bash
python3 -I - <<'EOF'
import pandas as pd, numpy as np
df=pd.read_csv('games.csv')
y=df.well_received
def show(name,m):
    print(f"{name:70s} n={m.sum():5d} rate={y[m].mean():.3f} elsewhere={y[~m].mean():.3f}")
for c in ['achievements','about_word_count','n_screenshots','n_languages','price','release_year']:
    print(c, 'quintile rates:')
    q=pd.qcut(df[c].rank(method='first'),5,labels=False)
    print(y.groupby(q).agg(['mean','size']).round(3).to_string())
show('is_free==1',df.is_free==1)
show('price==0 & not free?',(df.price==0)!=(df.is_free==1))
show('in_app_purchases==1 & free_to_play==1',(df.cat_in_app_purchases==1)&(df.genre_free_to_play==1))
show('free_to_play==1',df.genre_free_to_play==1)
show('early_access==1',df.genre_early_access==1)
show('self_published==1',df.self_published==1)
show('self_published==0',df.self_published==0)
show('steam_cloud==1 & price>0.99',(df.cat_steam_cloud==1)&(df.price>0.99))
show('steam_cloud==0 & price>0.99',(df.cat_steam_cloud==0)&(df.price>0.99))
show('genre_indie==1',df.genre_indie==1)
show('genre_indie==1 & price>0.99',(df.genre_indie==1)&(df.price>0.99))
show('genre_action==1',df.genre_action==1)
show('genre_simulation==1',df.genre_simulation==1)
show('cat_steam_achievements==1',df.cat_steam_achievements==1)
show('achievements==0',df.achievements==0)
show('cat_co_op==1',df.cat_co_op==1)
show('cat_online_pvp==1',df.cat_online_pvp==1)
show('cat_full_controller_support==1',df.cat_full_controller_support==1)
show('cat_steam_trading_cards==1',df.cat_steam_trading_cards==1)
show('cat_vr_only==1',df.cat_vr_only==1)
show('n_platforms==1',df.n_platforms==1)
show('mac==1 & linux==1',(df.mac==1)&(df.linux==1))
show('n_movies>0', df.n_movies>0)
show('required_age>0', df.required_age>0)
show('camera_comfort==1 | stereo==1',(df.cat_camera_comfort==1)|(df.cat_stereo_sound==1))
show('release_year>=2021',df.release_year>=2021)
show('release_year<=2015',df.release_year<=2015)
EOF
```

### Ran

```bash
python3 -I - <<'EOF'
import pandas as pd, json
df=pd.read_csv('games.csv')
ops={'==':lambda s,v:s==v,'!=':lambda s,v:s!=v,'<':lambda s,v:s<v,'<=':lambda s,v:s<=v,'>':lambda s,v:s>v,'>=':lambda s,v:s>=v,'in':lambda s,v:s.isin(v)}
groups=[
 ([["cat_steam_cloud","==",1],["price",">",0.99]],"Games with Steam Cloud that cost more than $0.99 are well received far more often than other games."),
 ([["cat_full_controller_support","==",1]],"Games with full controller support are well received more often than other games."),
 ([["n_platforms",">",1]],"Games on two or more platforms are well received more often than single-platform games."),
 ([["is_free","==",1]],"Free games are well received less often than paid games."),
 ([["genre_massively_multiplayer","==",1]],"Massively multiplayer games are rarely well received, far less often than other games."),
 ([["release_year",">=",2021]],"Games released in 2021 or later are well received more often than earlier releases, a time trend that may partly reflect how the data was collected."),
]
y=df.well_received
res=[]
for g,s in groups:
    m=pd.Series(True,index=df.index)
    for c,o,v in g: m&=ops[o](df[c],v)
    res.append({"statement":s,"group":g,"rate_in_group":round(y[m].mean(),3),"rate_elsewhere":round(y[~m].mean(),3),"n_in_group":int(m.sum())})
    print(res[-1]['n_in_group'],res[-1]['rate_in_group'],res[-1]['rate_elsewhere'])
print(json.dumps({"insights":res}))
EOF
```
