### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_7yspbwpj" && ls -la && head -c 1500 games.csv && echo && wc -l games.csv && which python python3; python --version
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_7yspbwpj" && python -I -c "import pandas, numpy; print(pandas.__version__, numpy.__version__)"; python -I -c "
import pandas as pd
df=pd.read_csv('games.csv')
print(df.shape)
print(df.isna().sum()[df.isna().sum()>0])
print(df[['positive_ratio','well_received','n_reviews']].describe())
print('well_received mean', df.well_received.mean())
print(df.dtypes.value_counts())
print(df[['price','store_followers','achievements','about_word_count','n_screenshots','n_movies','release_year']].describe().T)
"
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_7yspbwpj" && python -I -c "
import csv,statistics as st
rows=list(csv.DictReader(open('games.csv',encoding='utf-8')))
print(len(rows))
cols=list(rows[0].keys())
miss={c:sum(1 for r in rows if r[c].strip()=='') for c in cols}
print('missing:',{k:v for k,v in miss.items() if v})
wr=[r for r in rows if r['well_received'].strip()!='']
print('labelled',len(wr),'mean wr',sum(int(r['well_received']) for r in wr)/len(wr))
nonbin=[c for c in cols if c not in('name','app_id') and any(r[c].strip() not in('','0','1') for r in rows)]
print('non-binary cols:',nonbin)
for c in ['price','store_followers','achievements','about_word_count','n_screenshots','n_movies','release_year','n_languages','required_age','n_reviews']:
    v=[float(r[c]) for r in rows if r[c].strip()!='']
    print(c, min(v), st.median(v), max(v), round(st.mean(v),2))
print('release_year counts', sorted({r['release_year'] for r in rows})[:5], '...')
print('label check: positive_ratio>=0.8 vs well_received mismatch', sum(1 for r in rows if r['positive_ratio'].strip() and r['well_received'].strip() and (float(r['positive_ratio'])>=0.8)!=(r['well_received']=='1')))
"
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_7yspbwpj" && cat > explore.py <<'EOF'
import csv
rows=list(csv.DictReader(open('games.csv',encoding='utf-8')))
cols=list(rows[0].keys())
EXCL={'app_id','name','n_reviews','positive_ratio','well_received'}
y=[int(r['well_received']) for r in rows]
base=sum(y)/len(y)
print('base',round(base,3))
out=[]
# binary features
for c in cols:
    if c in EXCL: continue
    vals=set(r[c] for r in rows)
    if vals<= {'0','1'}:
        g=[r for r in rows if r[c]=='1']
        n=len(g)
        if n<30 or len(rows)-n<30: continue
        rin=sum(int(r['well_received']) for r in g)/n
        rout=sum(int(r['well_received']) for r in rows if r[c]=='0')/(len(rows)-n)
        out.append((abs(rin-rout),c,n,round(rin,3),round(rout,3)))
print('--- binary (1 vs 0), sorted by gap')
for o in sorted(out,reverse=True)[:30]: print(o)
EOF
python -I explore.py
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_7yspbwpj" && cat > explore2.py <<'EOF'
import csv
rows=list(csv.DictReader(open('games.csv',encoding='utf-8')))
y=lambda r:int(r['well_received'])
def rate(g): return (round(sum(y(r) for r in g)/len(g),3) if g else None, len(g))
def f(r,c): return float(r[c])
num=['price','release_year','release_month','release_dow','required_age','achievements','n_platforms','n_languages','about_word_count','n_screenshots','n_movies','store_followers']
for c in num:
    vals=sorted(set(f(r,c) for r in rows))
    # quintile bins by value
    s=sorted(f(r,c) for r in rows)
    qs=[s[int(len(s)*k/5)] for k in range(1,5)]
    edges=sorted(set(qs))
    print('==',c, 'cuts', edges)
    bins=[(-1e18,edges[0])]+[(edges[i],edges[i+1]) for i in range(len(edges)-1)]+[(edges[-1],1e18)]
    for lo,hi in bins:
        g=[r for r in rows if lo<=f(r,c)<hi] if hi<1e17 else [r for r in rows if f(r,c)>=lo]
        print('   [%g,%g)'%(lo,hi) if hi<1e17 else '   >=%g'%lo, rate(g))
EOF
python -I explore2.py
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_7yspbwpj" && cat > candidates.py <<'EOF'
import csv
rows=list(csv.DictReader(open('games.csv',encoding='utf-8')))
OPS={'==':lambda a,b:a==b,'!=':lambda a,b:a!=b,'<':lambda a,b:a<b,'<=':lambda a,b:a<=b,'>':lambda a,b:a>b,'>=':lambda a,b:a>=b,'in':lambda a,b:a in b}
def num(v):
    try: return float(v)
    except: return v
def match(r,conds):
    return all(OPS[op](num(r[c]) if op!='in' else num(r[c]), v) for c,op,v in conds)
def report(name,conds):
    g=[r for r in rows if match(r,conds)]
    o=[r for r in rows if not match(r,conds)]
    ri=sum(int(r['well_received']) for r in g)/len(g)
    ro=sum(int(r['well_received']) for r in o)/len(o)
    print(f'{name}: n_in={len(g)} rate_in={ri:.3f} rate_else={ro:.3f} n_else={len(o)} conds={conds}')
C={
 'single':[['cat_single_player','==',1]],
 'mmo':[['genre_massively_multiplayer','==',1]],
 'iap':[['cat_in_app_purchases','==',1]],
 'ea':[['genre_early_access','==',1]],
 'ctrl':[['cat_full_controller_support','==',1]],
 'price_mid':[['price','>=',4.68],['price','<',8.99]],
 'price_low':[['price','<',0.74]],
 'recent':[['release_year','>=',2023]],
 'multiplat':[['n_platforms','>=',2]],
 'ach34':[['achievements','>=',34]],
 'ach0':[['achievements','==',0]],
 'deck':[['steam_deck_verified','==',1]],
 'cloud':[['cat_steam_cloud','==',1]],
 'single_and_ctrl':[['cat_single_player','==',1],['cat_full_controller_support','==',1]],
 'single_nomp_price':[['cat_single_player','==',1],['price','>=',4.68],['price','<',8.99]],
 'ea_single':[['genre_early_access','==',1],['cat_single_player','==',1]],
 'ea_notsingle':[['genre_early_access','==',1],['cat_single_player','==',0]],
 'single_nonEA':[['cat_single_player','==',1],['genre_early_access','==',0]],
 'nonEA_single_ach':[['cat_single_player','==',1],['genre_early_access','==',0],['achievements','>=',18]],
 'single_ctrl_nonEA_price':[['cat_single_player','==',1],['cat_full_controller_support','==',1],['genre_early_access','==',0]],
 'indie':[['genre_indie','==',1]],
 'strategy':[['genre_strategy','==',1]],
 'simulation':[['genre_simulation','==',1]],
 'single_price_0_1':[['cat_single_player','==',1],['price','<',0.74]],
 'recent_single':[['cat_single_player','==',1],['release_year','>=',2023]],
 'recent_ea':[['release_year','>=',2023],['genre_early_access','==',1]],
 'recent_ea_dummy':[['release_year','>=',2023]],
}
for k,v in C.items(): report(k,v)
EOF
python -I candidates.py
```
