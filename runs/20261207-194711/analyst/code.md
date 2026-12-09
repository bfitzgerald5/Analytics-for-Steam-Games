### Ran

```bash
ls -la && cat data_dictionary.md && wc -l games.csv && head -c 1500 games.csv
```

### Ran

```bash
mkdir -p /tmp/analyst_scripts && cat > /tmp/analyst_scripts/explore1.py <<'EOF'
import pandas as pd, numpy as np
df = pd.read_csv('games.csv')
print(df.shape)
print(df.isna().sum()[df.isna().sum()>0])
print('dup app_id', df.app_id.duplicated().sum(), 'dup name', df.name.duplicated().sum())
print('wr rate', df.well_received.mean())
print('wr consistent', ((df.positive_ratio>=0.8).astype(int)!=df.well_received).sum())
print(df[['release_year','release_month','release_dow','price','required_age','achievements','n_platforms','n_languages','about_word_count','n_screenshots','n_movies','n_reviews','positive_ratio']].describe().T.to_string())
print(df.release_year.value_counts().sort_index().to_string())
print('n_reviews<20', (df.n_reviews<20).sum())
print('is_free vs price0', pd.crosstab(df.is_free, df.price==0))
print('platform consistency', (df.n_platforms != df[['windows','mac','linux']].sum(axis=1)).sum())
EOF
python3 -I /tmp/analyst_scripts/explore1.py 2>&1 | head -150
```

### Ran

```bash
cat > /tmp/analyst_scripts/explore2.py <<'EOF'
import pandas as pd, numpy as np
df = pd.read_csv('games.csv')
y='well_received'
base=df[y].mean()
feats=[c for c in df.columns if c not in ['app_id','name','n_reviews','positive_ratio','well_received','n_movies']]
rows=[]
for c in feats:
    if df[c].nunique()<=2:
        g=df[df[c]==1]; o=df[df[c]!=1]
        if len(g)>=30: rows.append((c,len(g),g[y].mean(),o[y].mean(),g[y].mean()-o[y].mean()))
r=pd.DataFrame(rows,columns=['feat','n','rate_in','rate_out','diff']).sort_values('diff')
print(f'base {base:.3f}')
print(r.to_string(index=False))
EOF
python3 -I /tmp/analyst_scripts/explore2.py
```

### Ran

```bash
cat > /tmp/analyst_scripts/explore3.py <<'EOF'
import pandas as pd, numpy as np
df = pd.read_csv('games.csv')
y='well_received'
def show(col, bins=None, labels=None):
    s = df[col] if bins is None else pd.cut(df[col], bins, include_lowest=True, labels=labels) if labels else pd.cut(df[col],bins,include_lowest=True)
    t=df.groupby(s, observed=True)[y].agg(['size','mean'])
    print(f'--- {col}'); print(t.round(3).to_string())
show('release_year', [2005,2012,2015,2017,2019,2021,2023,2025])
show('release_month', [0,3,6,9,12])
show('release_dow')
show('price', [-1,0,0.99,2.99,4.99,9.99,19.99,39.99,1000])
show('achievements', [-1,0,10,25,50,100,300,10000])
show('n_languages', [-1,0,1,2,5,10,20,1000])
show('about_word_count', [-1,50,100,200,300,500,1000,20000])
show('n_screenshots', [-1,2,4,6,8,10,15,30,500])
show('n_platforms')
show('required_age')
show('n_languages', [-1,0,1,2,5,10,20,1000])
EOF
python3 -I /tmp/analyst_scripts/explore3.py
```

### Ran

```bash
cat > /tmp/analyst_scripts/explore4.py <<'EOF'
import pandas as pd, numpy as np
df = pd.read_csv('games.csv')
y='well_received'
df['era']=pd.cut(df.release_year,[2005,2014,2017,2020,2022,2025],labels=False)
cands=['genre_massively_multiplayer','cat_in_app_purchases','cat_online_pvp','genre_simulation','genre_action','genre_early_access','genre_free_to_play','is_free','cat_single_player','cat_multi_player','cat_steam_achievements','cat_steam_cloud','cat_full_controller_support','cat_camera_comfort','cat_custom_volume_controls','mac','linux','cat_family_sharing','genre_indie','genre_casual','cat_steam_workshop','cat_co_op','cat_online_co_op']
out=[]
for c in cands:
    d=[];w=[]
    for e,g in df.groupby('era'):
        a=g[g[c]==1]; b=g[g[c]!=1]
        if len(a)>=10 and len(b)>=10:
            d.append(a[y].mean()-b[y].mean()); w.append(len(a))
    out.append((c, df[c].sum(), round(np.average(d,weights=w),3) if d else None, round(df[df[c]==1][y].mean()-df[df[c]!=1][y].mean(),3)))
print(pd.DataFrame(out,columns=['feat','n','strat_diff','raw_diff']).sort_values('strat_diff').to_string(index=False))
print(df.groupby('era')[y].agg(['size','mean']).round(3))
print('n_platforms>=2 by era'); print(df.assign(m=df.n_platforms>=2).groupby('era').apply(lambda g: pd.Series({'n':len(g),'in':g[g.m][y].mean(),'out':g[~g.m][y].mean()})).round(3))
try:
    import sklearn; print('sklearn', sklearn.__version__)
except Exception as e: print('no sklearn', e)
try:
    import statsmodels; print('statsmodels', statsmodels.__version__)
except Exception as e: print('no statsmodels', e)
EOF
python3 -I /tmp/analyst_scripts/explore4.py 2>&1
```

### Ran

```bash
cat > /tmp/analyst_scripts/final.py <<'EOF'
import pandas as pd, numpy as np, json
import statsmodels.api as sm
df = pd.read_csv('games.csv')
y='well_received'
OPS={'==':lambda s,v:s==v,'!=':lambda s,v:s!=v,'<':lambda s,v:s<v,'<=':lambda s,v:s<=v,'>':lambda s,v:s>v,'>=':lambda s,v:s>=v,'in':lambda s,v:s.isin(v)}
def mask(conds):
    m=pd.Series(True,index=df.index)
    for c,o,v in conds: m&=OPS[o](df[c],v)
    return m
groups={
 'mmo':[["genre_massively_multiplayer","==",1]],
 'iap':[["cat_in_app_purchases","==",1]],
 'no_single':[["cat_single_player","==",0]],
 'multi_plat':[["n_platforms",">=",2]],
 'ctrl':[["cat_full_controller_support","==",1]],
 'price_5_10':[["price",">=",5],["price","<",10]],
 'paid_under1':[["price",">",0],["price","<",1]],
 'ach_10_100':[["achievements",">=",10],["achievements","<=",100]],
 'ach0':[["achievements","==",0]],
 'recent':[["release_year",">=",2023]],
}
res={}
for k,c in groups.items():
    m=mask(c); print(k, m.sum(), round(df[y][m].mean(),4), round(df[y][~m].mean(),4))
# multivariate adjusted check
X=pd.DataFrame({'mmo':df.genre_massively_multiplayer,'iap':df.cat_in_app_purchases,'no_single':1-df.cat_single_player,
 'multi_plat':(df.n_platforms>=2).astype(int),'ctrl':df.cat_full_controller_support,'price_5_10':((df.price>=5)&(df.price<10)).astype(int),
 'paid_under1':((df.price>0)&(df.price<1)).astype(int),'ach0':(df.achievements==0).astype(int),'ach_10_100':((df.achievements>=10)&(df.achievements<=100)).astype(int),
 'year':df.release_year-2019,'genre_action':df.genre_action,'genre_simulation':df.genre_simulation,'genre_indie':df.genre_indie,'genre_early_access':df.genre_early_access,'genre_free_to_play':df.genre_free_to_play,'genre_casual':df.genre_casual,'cat_online_pvp':df.cat_online_pvp,'cat_steam_cloud':df.cat_steam_cloud,'n_languages':df.n_languages,'about_word_count':df.about_word_count,'n_screenshots':df.n_screenshots,'required_age':df.required_age,'mac':df.mac,'linux':df.linux})
X=sm.add_constant(X.astype(float))
fit=sm.Logit(df[y],X).fit(disp=0)
s=pd.DataFrame({'coef':fit.params,'OR':np.exp(fit.params),'p':fit.pvalues}).round(4)
print(s.to_string())
EOF
python3 -I /tmp/analyst_scripts/final.py 2>&1
```

### Ran

```bash
cat > analysis.py <<'EOF'
# Reproduces the insight rates in the write-up. Run: python3 -I analysis.py
import pandas as pd, numpy as np, json
df = pd.read_csv('games.csv')
y = 'well_received'
OPS = {'==':lambda s,v:s==v,'>=':lambda s,v:s>=v,'<':lambda s,v:s<v,'>':lambda s,v:s>v,'<=':lambda s,v:s<=v}
def mask(conds):
    m = pd.Series(True, index=df.index)
    for c, o, v in conds: m &= OPS[o](df[c], v)
    return m
insights = [
 ("Massively multiplayer games are well-received far less often than the rest of the catalogue.",
  [["genre_massively_multiplayer","==",1]]),
 ("Games with in-app purchases are well-received far less often than the rest of the catalogue.",
  [["cat_in_app_purchases","==",1]]),
 ("Games released on two or more platforms are well-received more often than single-platform games.",
  [["n_platforms",">=",2]]),
 ("Games with full controller support are well-received more often than games without it.",
  [["cat_full_controller_support","==",1]]),
 ("Games that list Steam Cloud are well-received more often than games that do not.",
  [["cat_steam_cloud","==",1]]),
 ("Paid games priced from $5 up to (not including) $10 are well-received more often than the rest of the catalogue.",
  [["price",">=",5],["price","<",10]]),
 ("Paid games priced under $1 are well-received less often than the rest of the catalogue.",
  [["price",">",0],["price","<",1]]),
]
out = []
for s, g in insights:
    m = mask(g)
    out.append({"statement": s, "group": g, "rate_in_group": round(float(df.loc[m,y].mean()),4),
                "rate_elsewhere": round(float(df.loc[~m,y].mean()),4), "n_in_group": int(m.sum())})
    print(out[-1]['n_in_group'], out[-1]['rate_in_group'], out[-1]['rate_elsewhere'], s)
print(json.dumps({"insights": out}, indent=1))
EOF
python3 -I analysis.py
```
