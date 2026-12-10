### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_hi3pb45v" && ls -la && wc -l games.csv && head -c 1500 games.csv && which python python3; python3 -c "import pandas; print(pandas.__version__)"
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_hi3pb45v" && /c/Python314/python -I -c "import pandas, numpy; print(pandas.__version__, numpy.__version__)"; /c/Python314/python -I -c "import matplotlib; print('mpl ok')"
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_hi3pb45v" && /c/Python314/python -I - <<'EOF'
import csv, statistics as st
rows=list(csv.DictReader(open('games.csv',encoding='utf-8')))
N=len(rows); print('N',N)
y=[int(r['well_received']) for r in rows]; base=sum(y)/N; print('base',round(base,4), sum(y))
cols=[c for c in rows[0].keys() if c not in ('app_id','name','n_reviews','positive_ratio','well_received')]
# check missing/nonnumeric
bad={}
for c in cols:
    vals=[r[c] for r in rows]
    nonnum=[v for v in vals if v.strip()=='' or not v.replace('.','',1).replace('-','',1).isdigit()]
    if nonnum: bad[c]=(len(nonnum), nonnum[:3])
print('nonnumeric:',bad)
bins=[c for c in cols if set(r[c] for r in rows) <= {'0','1'}]
print('binary count',len(bins))
print('numeric non-binary:',[c for c in cols if c not in bins])
EOF
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_hi3pb45v" && /c/Python314/python -I - <<'EOF'
import csv
rows=list(csv.DictReader(open('games.csv',encoding='utf-8')))
N=len(rows); y=[int(r['well_received']) for r in rows]; base=sum(y)/N
skip={'app_id','name','n_reviews','positive_ratio','well_received'}
cols=[c for c in rows[0] if c not in skip]
out=[]
def rate(idx):
    if not idx: return None
    return sum(y[i] for i in idx)/len(idx), len(idx)
for c in cols:
    v=[float(r[c]) for r in rows]
    uniq=sorted(set(v))
    if set(uniq)<= {0.0,1.0}:
        i1=[i for i in range(N) if v[i]==1]; i0=[i for i in range(N) if v[i]==0]
        r1=rate(i1); r0=rate(i0)
        out.append((abs(r1[0]-r0[0]), c, '==1', r1, r0, 'eq'))
    else:
        # thresholds at deciles of unique values
        cand=sorted(set(round(sorted(v)[int(N*q)],6) for q in [i/10 for i in range(1,10)]))
        for t in cand:
            for op in ['>=','<']:
                idx=[i for i in range(N) if (v[i]>=t if op=='>=' else v[i]<t)]
                if len(idx)<60 or N-len(idx)<60: continue
                ins=rate(idx); oth=rate([i for i in range(N) if i not in set(idx)])
                out.append((abs(ins[0]-oth[0]), c, f'{op}{t}', ins, oth, 'num'))
out.sort(reverse=True)
seen=set()
for d,c,cond,ins,oth,_ in out[:45]:
    print(f'{c:32s} {cond:14s} in={ins[0]:.3f} n={ins[1]:4d} else={oth[0]:.3f} diff={d:.3f}')
EOF
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_hi3pb45v" && /c/Python314/python -I - <<'EOF'
import csv
rows=list(csv.DictReader(open('games.csv',encoding='utf-8')))
N=len(rows); y=[int(r['well_received']) for r in rows]
skip={'app_id','name','n_reviews','positive_ratio','well_received'}
cols=[c for c in rows[0] if c not in skip]
out=[]
def rate(idx):
    return sum(y[i] for i in idx)/len(idx), len(idx)
for c in cols:
    v=[float(r[c]) for r in rows]
    if set(v)<= {0.0,1.0}:
        i1=[i for i in range(N) if v[i]==1]; i0=[i for i in range(N) if v[i]==0]
        if len(i1)<40 or len(i0)<40: 
            if len(i1)>0 and len(i0)>0: print('SMALL',c,len(i1),len(i0))
            continue
        r1=rate(i1); r0=rate(i0)
        out.append((abs(r1[0]-r0[0]), c, '==1', r1, r0))
    else:
        cand=sorted(set(sorted(v)[int(N*q)] for q in [i/20 for i in range(1,20)]))
        for t in cand:
            idx=[i for i in range(N) if v[i]>=t]; oth=[i for i in range(N) if v[i]<t]
            if len(idx)<60 or len(oth)<60: continue
            ins=rate(idx); o=rate(oth)
            out.append((abs(ins[0]-o[0]), c, f'>={t:g}', ins, o))
out.sort(reverse=True)
for d,c,cond,ins,oth in out[:45]:
    print(f'{c:32s} {cond:14s} in={ins[0]:.3f} n={ins[1]:4d} else={oth[0]:.3f} diff={d:.3f}')
EOF
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_hi3pb45v" && /c/Python314/python -I - <<'EOF'
import csv
rows=list(csv.DictReader(open('games.csv',encoding='utf-8')))
N=len(rows)
def rate(f):
    s=[r for r in rows if f(r)]
    if not s: return None
    return round(sum(int(r['well_received']) for r in s)/len(s),3), len(s)
F=lambda c: float(c)
tests={
 'is_free=1':lambda r:F(r['is_free'])==1,
 'price==0 (free)':lambda r:F(r['price'])==0,
 'price 0<p<1':lambda r:0<F(r['price'])<1,
 'price 1-5':lambda r:1<=F(r['price'])<5,
 'price 5-20':lambda r:5<=F(r['price'])<20,
 'price>=20':lambda r:F(r['price'])>=20,
 'single_player=1':lambda r:F(r['cat_single_player'])==1,
 'single_player=1 & MMO=0':lambda r:F(r['cat_single_player'])==1 and F(r['genre_massively_multiplayer'])==0,
 'single_player=0':lambda r:F(r['cat_single_player'])==0,
 'MMO=1':lambda r:F(r['genre_massively_multiplayer'])==1,
 'early_access=1':lambda r:F(r['genre_early_access'])==1,
 'early_access=1 & price>0':lambda r:F(r['genre_early_access'])==1 and F(r['price'])>0,
 'early_access=0 & price>=1':lambda r:F(r['genre_early_access'])==0 and F(r['price'])>=1,
 'online_pvp=1':lambda r:F(r['cat_online_pvp'])==1,
 'pvp=1':lambda r:F(r['cat_pvp'])==1,
 'steam_cloud=1':lambda r:F(r['cat_steam_cloud'])==1,
 'achievements=0':lambda r:F(r['achievements'])==0,
 'achievements>=20':lambda r:F(r['achievements'])>=20,
 'n_screenshots>=5':lambda r:F(r['n_screenshots'])>=5,
 'n_screenshots<=2':lambda r:F(r['n_screenshots'])<=2,
 'n_movies>=1':lambda r:F(r['n_movies'])>=1,
 'n_movies=0':lambda r:F(r['n_movies'])==0,
 'n_languages>=10':lambda r:F(r['n_languages'])>=10,
 'n_languages<=2':lambda r:F(r['n_languages'])<=2,
 'about_wc>=300':lambda r:F(r['about_word_count'])>=300,
 'about_wc<50':lambda r:F(r['about_word_count'])<50,
 'n_platforms=3':lambda r:F(r['n_platforms'])==3,
 'n_platforms=1':lambda r:F(r['n_platforms'])==1,
 'linux=1':lambda r:F(r['linux'])==1,
 'mac=1':lambda r:F(r['mac'])==1,
 'self_published=1':lambda r:F(r['self_published'])==1,
 'self_published=0':lambda r:F(r['self_published'])==0,
 'has_website=1':lambda r:F(r['has_website'])==1,
 'has_website=0':lambda r:F(r['has_website'])==0,
 'full_controller=1':lambda r:F(r['cat_full_controller_support'])==1,
 'indie=1':lambda r:F(r['genre_indie'])==1,
 'indie=0':lambda r:F(r['genre_indie'])==0,
 'action=1':lambda r:F(r['genre_action'])==1,
 'casual=1':lambda r:F(r['genre_casual'])==1,
 'casual=0':lambda r:F(r['genre_casual'])==0,
 'free_to_play=1':lambda r:F(r['genre_free_to_play'])==1,
 'required_age>0':lambda r:F(r['required_age'])>0,
 'year<2015':lambda r:F(r['release_year'])<2015,
 'year 2015-2017':lambda r:2015<=F(r['release_year'])<=2017,
 'year 2018-2020':lambda r:2018<=F(r['release_year'])<=2020,
 'year 2021-2023':lambda r:2021<=F(r['release_year'])<=2023,
 'year>=2024':lambda r:F(r['release_year'])>=2024,
 'steam_deck=1':lambda r:F(r['steam_deck_verified'])==1,
 'month 11-12':lambda r:F(r['release_month'])>=11,
 'month 1-3':lambda r:F(r['release_month'])<=3,
 'dow 5-6 weekend':lambda r:F(r['release_dow'])>=5,
 'dow 0-4':lambda r:F(r['release_dow'])<=4,
}
print('base', round(sum(int(r['well_received']) for r in rows)/N,3))
for k,f in tests.items(): print(f'{k:28s}', rate(f))
EOF
```

### Wrote `insights.py`

```
"""Compute rates for the final insight groups in games.csv (stdlib only)."""
import csv
import json

rows = list(csv.DictReader(open("games.csv", encoding="utf-8")))
OPS = {
    "==": lambda a, b: a == b, "!=": lambda a, b: a != b,
    "<": lambda a, b: a < b, "<=": lambda a, b: a <= b,
    ">": lambda a, b: a > b, ">=": lambda a, b: a >= b,
    "in": lambda a, b: a in b,
}


def matches(r, conds):
    for col, op, val in conds:
        x = float(r[col])
        if op == "in":
            if x not in val:
                return False
        elif not OPS[op](x, val):
            return False
    return True


GROUPS = [
    ("Massively multiplayer games are rarely well-received: only 8% of them reach 80% positive reviews, versus about 55% of other games.",
     [["genre_massively_multiplayer", "==", 1]]),
    ("Early-access games are well-received less often (34%) than other games (55%).",
     [["genre_early_access", "==", 1]]),
    ("Paid games priced from $5 up to (not including) $20 are well-received at about 62%, versus about 42% for games outside that band.",
     [["price", ">=", 5], ["price", "<", 20]]),
    ("Single-player games are well-received at 55%, versus 23% for games not tagged single-player.",
     [["cat_single_player", "==", 1]]),
    ("Games with Steam Cloud are well-received at 66%, versus 46% without it.",
     [["cat_steam_cloud", "==", 1]]),
    ("Games with full controller support are well-received at 66%, versus 48% without it.",
     [["cat_full_controller_support", "==", 1]]),
]

y = [int(r["well_received"]) for r in rows]
out = []
for statement, group in GROUPS:
    inside = [i for i, r in enumerate(rows) if matches(r, group)]
    inset = set(inside)
    outside = [i for i in range(len(rows)) if i not in inset]
    rin = sum(y[i] for i in inside) / len(inside)
    rout = sum(y[i] for i in outside) / len(outside)
    print(f"n_in={len(inside):4d} rate_in={rin:.4f} rate_else={rout:.4f}  {group}")
    out.append({"statement": statement, "group": group,
                "rate_in_group": round(rin, 4), "rate_elsewhere": round(rout, 4),
                "n_in_group": len(inside)})

with open("insights.json", "w", encoding="utf-8") as f:
    json.dump({"insights": out}, f, indent=1)
print(json.dumps({"insights": out}))

```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_hi3pb45v" && /c/Python314/python -I - <<'EOF'
import csv, json
rows=list(csv.DictReader(open('games.csv',encoding='utf-8')))
y=[int(r['well_received']) for r in rows]
OPS={'==':lambda a,b:a==b,'!=':lambda a,b:a!=b,'<':lambda a,b:a<b,'<=':lambda a,b:a<=b,'>':lambda a,b:a>b,'>=':lambda a,b:a>=b,'in':lambda a,b:a in b}
def m(r,g):
    for c,op,v in g:
        x=float(r[c])
        if op=='in':
            if x not in v: return False
        elif not OPS[op](x,v): return False
    return True
GROUPS=[
 ("Massively multiplayer games are rarely well-received: about 8% reach 80% positive reviews, versus about 55% of other games.", [["genre_massively_multiplayer","==",1]]),
 ("Early-access games are well-received less often (about 34%) than other games (about 55%).", [["genre_early_access","==",1]]),
 ("Paid games priced from $5 up to (but not including) $20 are well-received about 62% of the time, versus about 42% of other games.", [["price",">=",5],["price","<",20]]),
 ("Single-player-tagged games are well-received about 55% of the time, versus about 23% of games without that tag.", [["cat_single_player","==",1]]),
 ("Games listing Steam Cloud are well-received about 66% of the time, versus about 46% without it.", [["cat_steam_cloud","==",1]]),
 ("Games with full controller support are well-received about 66% of the time, versus about 48% without it.", [["cat_full_controller_support","==",1]]),
]
out=[]
for s,g in GROUPS:
    ins=[i for i,r in enumerate(rows) if m(r,g)]; S=set(ins); oth=[i for i in range(len(rows)) if i not in S]
    ri=sum(y[i] for i in ins)/len(ins); ro=sum(y[i] for i in oth)/len(oth)
    print(f'n={len(ins):4d} in={ri:.4f} else={ro:.4f} {g}')
    out.append({"statement":s,"group":g,"rate_in_group":round(ri,4),"rate_elsewhere":round(ro,4),"n_in_group":len(ins)})
json.dump({"insights":out},open('insights.json','w',encoding='utf-8'),indent=1)
print(json.dumps({"insights":out}))
EOF
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_hi3pb45v" && /c/Python314/python -I - <<'EOF'
import json
d=json.load(open('insights.json',encoding='utf-8'))
for i in d['insights']:
    if i['group'][0][0]=='price':
        i['statement']="Paid games priced from $5 up to (but not including) $20 are well-received about 62% of the time, versus about 49% of other games."
json.dump(d,open('insights.json','w',encoding='utf-8'),indent=1)
print(json.dumps(d))
EOF
```
