### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_t713jowz" && ls -la && wc -l games.csv && head -c 1500 games.csv && which python python3; python3 --version
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_t713jowz" && /c/Python314/python -c "import pandas, numpy; print(pandas.__version__)" 2>&1; /c/Python314/python -c "import sys; print(sys.version)"
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_t713jowz" && cat > explore.py <<'EOF'
import pandas as pd, numpy as np
df = pd.read_csv("games.csv")
print(df.shape, df.well_received.mean().round(3))
print(df.isna().sum()[df.isna().sum()>0])
print(df.describe().T[['mean','min','50%','max']].to_string())
EOF
/c/Python314/python -I explore.py 2>&1 | head -150
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_t713jowz" && /c/Python314/python explore.py 2>&1 | head -150
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_t713jowz" && cat > explore2.py <<'EOF'
import pandas as pd, numpy as np
df = pd.read_csv("games.csv")
print("dup app_id", df.app_id.duplicated().sum(), "dup name", df.name.duplicated().sum())
print("label check mismatch", ((df.positive_ratio>=0.8).astype(int)!=df.well_received).sum())
print("is_free vs price mismatch", ((df.price==0).astype(int)!=df.is_free).sum())
print("windows all 1?", df.windows.unique())
print("corr with outcome (non-outcome numeric):")
feats=[c for c in df.columns if c not in ('app_id','name','n_reviews','positive_ratio','well_received')]
c=df[feats+['well_received']].corr()['well_received'].drop('well_received').sort_values()
print(c.round(3).to_string())
print("release_year rate:"); print(df.groupby('release_year').well_received.agg(['mean','size']).round(2).to_string())
EOF
/c/Python314/python explore2.py 2>&1
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_t713jowz" && cat > explore3.py <<'EOF'
import pandas as pd, numpy as np
df = pd.read_csv("games.csv")
y=df.well_received
def rep(name, m):
    m=m.astype(bool)
    print(f"{name:55s} n={m.sum():5d} in={y[m].mean():.3f} out={y[~m].mean():.3f} diff={y[m].mean()-y[~m].mean():+.3f}")
binaries=[c for c in df.columns if (c.startswith(('genre_','cat_')) or c in ('steam_deck_verified','is_free','mac','linux','has_website','self_published','n_movies')) and df[c].nunique()==2]
for c in binaries:
    if df[c].sum()>=30 or (len(df)-df[c].sum())>=30:
        if df[c].sum()>=30: rep(f"{c}==1", df[c]==1)
print("--- numeric bins")
bins={
 'price': [(0,0.0001,'free'),(0.0001,5,'0-5'),(5,10,'5-10'),(10,20,'10-20'),(20,1000,'20+')],
 'achievements': [(0,0.5,'0'),(1,20,'1-20'),(21,50,'21-50'),(51,100000,'51+')],
 'n_screenshots': [(0,5,'<=5'),(6,8,'6-8'),(9,12,'9-12'),(13,1000,'13+')],
 'about_word_count': [(0,100,'<100'),(100,200,'100-199'),(200,400,'200-399'),(400,5000,'400+')],
 'n_languages': [(0,1,'<=1'),(2,3,'2-3'),(4,10,'4-10'),(11,1000,'11+')],
 'n_platforms': [(1,1,'1'),(2,2,'2'),(3,3,'3')],
 'store_followers': [(0,100,'<100'),(100,1000,'100-999'),(1000,10000,'1k-10k'),(10000,1e9,'10k+')],
 'release_year': [(2006,2018,'2006-17'),(2018,2021,'2018-20'),(2021,2023,'2021-22'),(2023,2030,'2023-26')],
}
for col,bl in bins.items():
    for lo,hi,lab in bl:
        m=(df[col]>=lo)&(df[col]<=hi) if lo!=0 or col!='price' else (df[col]==0)
        if col=='price' and lo>0: m=(df[col]>lo-1e-9)&(df[col]<=hi) if hi<1000 else df[col]>lo
        if col=='achievements' and lo==1: m=(df[col]>=1)&(df[col]<=20)
        rep(f"{col} in {lab}", m)
EOF
/c/Python314/python explore3.py 2>&1
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_t713jowz" && cat > explore4.py <<'EOF'
import pandas as pd, numpy as np
df = pd.read_csv("games.csv")
y=df.well_received
recent = df.release_year>=2021
print("share recent by deck:", df.groupby('steam_deck_verified').apply(lambda d: recent[d.index].mean()).round(2).to_dict())
print("deck rate within recent / older:")
for r in [True, False]:
    s=df[recent==r]; print(r, s.groupby('steam_deck_verified').well_received.agg(['mean','size']).round(3).to_dict())
print("cloud within recent/older:")
for r in [True, False]:
    s=df[recent==r]; print(r, s.groupby('cat_steam_cloud').well_received.agg(['mean','size']).round(3).to_dict())
print("ach0 within recent/older:")
for r in [True, False]:
    s=df[recent==r]; print(r, s.groupby(s.achievements==0).well_received.agg(['mean','size']).round(3).to_dict())
print("single player x early access:")
print(df.groupby(['cat_single_player','genre_early_access']).well_received.agg(['mean','size']).round(3))
print("deck & full controller:", df[(df.steam_deck_verified==1)&(df.cat_full_controller_support==1)].well_received.agg(['mean','size']).round(3).tolist())
print("MMO rows:", df[df.genre_massively_multiplayer==1][['cat_single_player','cat_online_pvp','cat_in_app_purchases']].mean().round(2).to_dict())
print("MMO & free:", df[df.genre_massively_multiplayer==1].is_free.mean())
print("ach0 & single:", df[(df.achievements==0)].cat_single_player.mean())
print("iap group n, is_free:", df[df.cat_in_app_purchases==1].is_free.mean().round(2), df[df.cat_in_app_purchases==1].genre_free_to_play.mean().round(2))
print("EA: release years:", df[df.genre_early_access==1].release_year.describe().round(1).to_dict())
EOF
/c/Python314/python explore4.py 2>&1
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_t713jowz" && cat > insights.py <<'EOF'
import pandas as pd, json
df = pd.read_csv("games.csv")
OPS={'==':lambda s,v:s==v,'!=':lambda s,v:s!=v,'<':lambda s,v:s<v,'<=':lambda s,v:s<=v,
     '>':lambda s,v:s>v,'>=':lambda s,v:s>=v,'in':lambda s,v:s.isin(v)}
specs=[
 ("Steam Deck verified games are well-received far more often (about 73%) than other games (about 50%).", [["steam_deck_verified","==",1]]),
 ("Games that support Steam Cloud are well-received more often (about 66%) than those without it (about 46%).", [["cat_steam_cloud","==",1]]),
 ("Games without the single-player category are well-received far less often (about 23%) than single-player games (about 55%).", [["cat_single_player","==",0]]),
 ("Early Access games are well-received much less often (about 34%) than other games (about 55%).", [["genre_early_access","==",1]]),
 ("Games with in-app purchases are well-received much less often (about 20%) than other games (about 54%).", [["cat_in_app_purchases","==",1]]),
 ("Games with no Steam achievements are well-received less often (about 44%) than games with achievements (about 57%).", [["achievements","==",0]]),
 ("Games released in 2023 or later are well-received more often (about 68%) than earlier releases (about 48%), a market-timing trend rather than a design lever.", [["release_year",">=",2023]]),
]
out=[]
y=df.well_received
for stmt,group in specs:
    m=pd.Series(True,index=df.index)
    for c,op,v in group: m&=OPS[op](df[c],v)
    r={"statement":stmt,"group":group,
       "rate_in_group":round(float(y[m].mean()),3),
       "rate_elsewhere":round(float(y[~m].mean()),3),
       "n_in_group":int(m.sum())}
    out.append(r); print(r["n_in_group"], r["rate_in_group"], r["rate_elsewhere"], stmt[:50])
print(json.dumps({"insights":out}, ensure_ascii=False))
EOF
/c/Python314/python insights.py 2>&1
```
