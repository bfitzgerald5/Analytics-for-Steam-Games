### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_404quwfq" && ls -la && wc -l games.csv && head -c 1500 games.csv && which python python3 2>/dev/null; python -c "import pandas; print(pandas.__version__)" 2>&1 | tail -1
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_404quwfq" && python -I -c "
import pandas as pd
df=pd.read_csv('games.csv')
print(df.shape); print(df.isna().sum()[df.isna().sum()>0])
print('dup app_id', df.app_id.duplicated().sum(), 'dup name', df.name.duplicated().sum())
print(df.well_received.mean())
# consistency checks
print('is_free mismatch', ((df.price==0)!=(df.is_free==1)).sum())
print('wl mismatch', ((df.positive_ratio>=0.8).astype(int)!=df.well_received).sum())
print('n_platforms mismatch', (df[['windows','mac','linux']].sum(axis=1)!=df.n_platforms).sum())
print(df[['release_year','price','required_age','achievements','n_languages','about_word_count','n_screenshots','n_movies','store_followers','n_reviews']].describe().T.to_string())
print(df.release_year.value_counts().sort_index().to_string())
print(df.release_month.value_counts().sort_index().to_dict(), df.release_dow.value_counts().sort_index().to_dict())
print(df.required_age.value_counts().to_dict())
print('n_reviews min', df.n_reviews.min())
"
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_404quwfq" && python -c "
import pandas as pd
df=pd.read_csv('games.csv')
print(df.shape); print(df.isna().sum()[df.isna().sum()>0])
print('dup app_id', df.app_id.duplicated().sum(), 'dup name', df.name.duplicated().sum())
print(df.well_received.mean())
print('is_free mismatch', ((df.price==0)!=(df.is_free==1)).sum())
print('wl mismatch', ((df.positive_ratio>=0.8).astype(int)!=df.well_received).sum())
print('n_platforms mismatch', (df[['windows','mac','linux']].sum(axis=1)!=df.n_platforms).sum())
print(df[['release_year','price','required_age','achievements','n_languages','about_word_count','n_screenshots','n_movies','store_followers','n_reviews']].describe().T.to_string())
print(df.release_year.value_counts().sort_index().to_dict())
print(df.release_month.value_counts().sort_index().to_dict(), df.release_dow.value_counts().sort_index().to_dict())
print(df.required_age.value_counts().to_dict())
"
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_404quwfq" && python -c "
import pandas as pd, numpy as np
df=pd.read_csv('games.csv')
y=df.well_received
excl={'app_id','name','n_reviews','positive_ratio','well_received','store_followers'}
rows=[]
for c in df.columns:
    if c in excl: continue
    s=df[c]
    if s.nunique()<=2:
        g=s==1 if set(s.unique())<= {0,1} else s==s.max()
        if g.sum()<15 or (~g).sum()<15: continue
        rows.append((c,'==1',g.sum(),y[g].mean(),y[~g].mean()))
    else:
        for q in [0.25,0.5,0.75]:
            t=s.quantile(q)
            for op,g in [('>=',s>=t),('<=',s<=t)]:
                if g.sum()<100 or (~g).sum()<100: continue
                rows.append((c,f'{op}{t:g}',g.sum(),y[g].mean(),y[~g].mean()))
r=pd.DataFrame(rows,columns=['col','cond','n','rate_in','rate_out'])
r['diff']=r.rate_in-r.rate_out
pd.set_option('display.width',200)
print('overall',round(y.mean(),3))
print(r.reindex(r['diff'].abs().sort_values(ascending=False).index).head(45).round(3).to_string())
"
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_404quwfq" && python -c "
import pandas as pd, numpy as np
df=pd.read_csv('games.csv')
y=df.well_received
def show(name,g):
    print(f'{name:55s} n={g.sum():5d} in={y[g].mean():.3f} out={y[~g].mean():.3f} overall_out_n={(~g).sum()}')
for c in ['is_free','genre_free_to_play','genre_indie','genre_casual','genre_action','genre_rpg','genre_adventure','cat_single_player','cat_in_app_purchases','steam_deck_verified','genre_early_access','cat_steam_cloud','cat_full_controller_support','self_published','has_website','mac','windows','linux','required_age']:
    show(c+'==1', df[c]==1)
show('is_free==1',df.is_free==1)
show('price in (0,5]',(df.price>0)&(df.price<=5))
show('price>20',df.price>20)
show('price>=30',df.price>=30)
print(df.groupby(pd.cut(df.price,[-0.01,0,0.99,4.99,9.99,19.99,39.99,300])).well_received.agg(['size','mean']).round(3))
print(df.groupby(pd.cut(df.achievements,[-1,0,10,30,100,300,10000])).well_received.agg(['size','mean']).round(3))
print(df.groupby(pd.cut(df.n_languages,[-1,1,2,5,10,20,200])).well_received.agg(['size','mean']).round(3))
print(df.groupby(pd.cut(df.n_screenshots,[0,4,6,8,12,20,100])).well_received.agg(['size','mean']).round(3))
print(df.groupby(pd.cut(df.about_word_count,[-1,50,100,200,300,500,5000])).well_received.agg(['size','mean']).round(3))
print(df.groupby('n_movies').well_received.agg(['size','mean']).round(3))
print(df.groupby('release_year').well_received.agg(['size','mean']).round(3).T.to_string())
print(df.groupby('release_dow').well_received.agg(['size','mean']).round(3).T.to_string())
print(df.groupby('release_month').well_received.agg(['size','mean']).round(3).T.to_string())
"
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_404quwfq" && python -c "
import pandas as pd, numpy as np
from math import sqrt
df=pd.read_csv('games.csv')
y=df.well_received
def show(name,g):
    n1=g.sum(); n0=(~g).sum()
    p1=y[g].mean(); p0=y[~g].mean()
    p=y.mean(); z=(p1-p0)/sqrt(p*(1-p)*(1/n1+1/n0))
    print(f'{name:70s} n={n1:5d} in={p1:.3f} n_out={n0:5d} out={p0:.3f} z={z:.1f}')
sp0=df.cat_single_player==0
show('single_player==0',sp0)
show('single_player==0 & no MMO & no IAP & no online pvp',sp0&(df.genre_massively_multiplayer==0)&(df.cat_in_app_purchases==0)&(df.cat_online_pvp==0))
show('single_player==0 & no MMO', sp0&(df.genre_massively_multiplayer==0))
print(df.loc[sp0,['genre_massively_multiplayer','cat_in_app_purchases','cat_online_pvp','genre_free_to_play','genre_early_access']].mean().round(2).to_dict())
ea=df.genre_early_access==1
show('early_access==1',ea)
show('early_access==1 & year>=2020',ea&(df.release_year>=2020))
show('early_access==0 & year>=2020',(~ea)&(df.release_year>=2020))
show('early_access==1 & year<2020',ea&(df.release_year<2020))
show('early_access==0 & year<2020',(~ea)&(df.release_year<2020))
d=df.steam_deck_verified==1
show('deck==1 & year>=2020',d&(df.release_year>=2020))
show('deck==0 & year>=2020',(~d)&(df.release_year>=2020))
show('deck==1 & year>=2022',d&(df.release_year>=2022))
show('deck==0 & year>=2022',(~d)&(df.release_year>=2022))
show('year>=2020',df.release_year>=2020)
show('year>=2020 & deck==0',(df.release_year>=2020)&(~d))
print('deck year dist', df[d].release_year.describe().round(1).to_dict())
print('deck by year', df.groupby('release_year').steam_deck_verified.mean().round(2).loc[2018:].to_dict())
sat=df.release_dow==5
show('release_dow==5 (Saturday)',sat)
show('release_dow==5 & year>=2020',sat&(df.release_year>=2020))
show('release_dow!=5',~sat)
cloud=df.cat_steam_cloud==1
show('steam_cloud==1 & deck==0', cloud&(~d))
show('steam_cloud==0 & deck==0', (~cloud)&(~d))
show('deck==1 & steam_cloud==0', d&(~cloud))
show('steam_cloud==1 & full_ctrl==1',(df.cat_steam_cloud==1)&(df.cat_full_controller_support==1))
show('achievements==0',df.achievements==0)
show('achievements==0 & year>=2020',(df.achievements==0)&(df.release_year>=2020))
show('achievements>=30 & <=100',(df.achievements>=30)&(df.achievements<=100))
show('price<1 & >0',(df.price>0)&(df.price<1))
show('price<1 & >0 & year>=2020',(df.price>0)&(df.price<1)&(df.release_year>=2020))
show('price<1 & >0 & year<2020',(df.price>0)&(df.price<1)&(df.release_year<2020))
"
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_404quwfq" && python -c "
import pandas as pd, numpy as np
df=pd.read_csv('games.csv')
y=df.well_received
df['era']=np.where(df.release_year>=2020,'2020+','pre2020')
cands={
 'genre_massively_multiplayer':df.genre_massively_multiplayer==1,
 'cat_in_app_purchases':df.cat_in_app_purchases==1,
 'cat_single_player==0':df.cat_single_player==0,
 'cat_online_pvp':df.cat_online_pvp==1,
 'genre_early_access':df.genre_early_access==1,
 'steam_deck_verified':df.steam_deck_verified==1,
 'cat_steam_cloud':df.cat_steam_cloud==1,
 'cat_full_controller_support':df.cat_full_controller_support==1,
 'cloud&fullctrl':(df.cat_steam_cloud==1)&(df.cat_full_controller_support==1),
 'linux':df.linux==1,
 'achievements==0':df.achievements==0,
 'achievements 30-100':(df.achievements>=30)&(df.achievements<=100),
 'price 4.99-9.99':(df.price>=4.99)&(df.price<=9.99),
 'price<1 paid':(df.price>0)&(df.price<1),
 'is_free':df.is_free==1,
 'genre_indie':df.genre_indie==1,
 'genre_strategy':df.genre_strategy==1,
 'genre_simulation':df.genre_simulation==1,
 'n_screenshots>12':df.n_screenshots>12,
 'n_languages>=10':df.n_languages>=10,
 'Saturday':df.release_dow==5,
}
out=[]
for k,g in cands.items():
    r={'cand':k,'n_in':int(g.sum()),'rate_in':round(y[g].mean(),3),'rate_out':round(y[~g].mean(),3)}
    for e in ['pre2020','2020+']:
        m=df.era==e
        a=y[g&m]; b=y[(~g)&m]
        r[f'n_in_{e}']=len(a); r[f'in_{e}']=round(a.mean(),3) if len(a) else None; r[f'out_{e}']=round(b.mean(),3)
    out.append(r)
pd.set_option('display.width',250)
print(pd.DataFrame(out).to_string())
"
```

### Wrote `insights.py`

```
"""Compute group rates for the launch-time insights and print them as JSON.

Run from the project folder:  python analysis/insights.py
Writes insights.json next to games.csv.
"""
import json
import operator

import pandas as pd

OPS = {"==": operator.eq, "!=": operator.ne, "<": operator.lt,
       "<=": operator.le, ">": operator.gt, ">=": operator.ge}

# Each statement is one sentence; each group is a list of [column, op, value].
INSIGHTS = [
    {
        "statement": "Massively multiplayer games are almost never well received: 8% of them reach 80% positive, versus 55% of other games.",
        "group": [["genre_massively_multiplayer", "==", 1]],
    },
    {
        "statement": "Games that sell in-app purchases are well received only 20% of the time, versus 54% of other games.",
        "group": [["cat_in_app_purchases", "==", 1]],
    },
    {
        "statement": "Early-access games are well received 34% of the time, versus 55% of other games, and the gap holds in both pre-2020 and 2020+ releases.",
        "group": [["genre_early_access", "==", 1]],
    },
    {
        "statement": "Games marked Verified for Steam Deck are well received 73% of the time, versus 50% of other games, and the gap holds within both release eras.",
        "group": [["steam_deck_verified", "==", 1]],
    },
    {
        "statement": "Games that support both Steam Cloud and full controller support are well received 72% of the time, versus 49% of other games.",
        "group": [["cat_steam_cloud", "==", 1], ["cat_full_controller_support", "==", 1]],
    },
    {
        "statement": "Games with 30 to 100 Steam achievements are well received 65% of the time, versus 50% of other games; games with zero achievements are at 44%.",
        "group": [["achievements", ">=", 30], ["achievements", "<=", 100]],
    },
    {
        "statement": "Games priced from $4.99 to $9.99 are well received 63% of the time, versus 50% of other games, and the gap holds within both release eras.",
        "group": [["price", ">=", 4.99], ["price", "<=", 9.99]],
    },
]


def in_group(df, conditions):
    mask = pd.Series(True, index=df.index)
    for col, op, val in conditions:
        if op == "in":
            mask &= df[col].isin(val)
        else:
            mask &= OPS[op](df[col], val)
    return mask


def main():
    df = pd.read_csv("games.csv")
    y = df["well_received"]
    results = []
    for ins in INSIGHTS:
        g = in_group(df, ins["group"])
        results.append({
            "statement": ins["statement"],
            "group": ins["group"],
            "rate_in_group": round(float(y[g].mean()), 3),
            "rate_elsewhere": round(float(y[~g].mean()), 3),
            "n_in_group": int(g.sum()),
        })
    for r in results:
        print(r["n_in_group"], r["rate_in_group"], r["rate_elsewhere"], r["group"])
    with open("insights.json", "w", encoding="utf-8") as fh:
        json.dump({"insights": results}, fh, indent=1)


if __name__ == "__main__":
    main()

```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_404quwfq" && mkdir -p analysis && cat > analysis/insights.py <<'EOF'
"""Compute group rates for the launch-time insights and print them as JSON.

Run from the project folder:  python analysis/insights.py
Writes insights.json in the project folder.
"""
import json
import operator

import pandas as pd

OPS = {"==": operator.eq, "!=": operator.ne, "<": operator.lt,
       "<=": operator.le, ">": operator.gt, ">=": operator.ge}

# Each statement is one sentence; each group is a list of [column, op, value].
INSIGHTS = [
    {
        "statement": "Massively multiplayer games are almost never well received: 8% of them reach 80% positive, versus 55% of other games.",
        "group": [["genre_massively_multiplayer", "==", 1]],
    },
    {
        "statement": "Games that sell in-app purchases are well received only 20% of the time, versus 54% of other games.",
        "group": [["cat_in_app_purchases", "==", 1]],
    },
    {
        "statement": "Early-access games are well received 34% of the time, versus 55% of other games, and the gap holds in both pre-2020 and 2020+ releases.",
        "group": [["genre_early_access", "==", 1]],
    },
    {
        "statement": "Games marked Verified for Steam Deck are well received 73% of the time, versus 50% of other games, and the gap holds within both release eras.",
        "group": [["steam_deck_verified", "==", 1]],
    },
    {
        "statement": "Games that support both Steam Cloud and full controller support are well received 72% of the time, versus 49% of other games.",
        "group": [["cat_steam_cloud", "==", 1], ["cat_full_controller_support", "==", 1]],
    },
    {
        "statement": "Games with 30 to 100 Steam achievements are well received 65% of the time, versus 50% of other games; games with zero achievements are at 44%.",
        "group": [["achievements", ">=", 30], ["achievements", "<=", 100]],
    },
    {
        "statement": "Games priced from $4.99 to $9.99 are well received 63% of the time, versus 50% of other games, and the gap holds within both release eras.",
        "group": [["price", ">=", 4.99], ["price", "<=", 9.99]],
    },
]


def in_group(df, conditions):
    mask = pd.Series(True, index=df.index)
    for col, op, val in conditions:
        if op == "in":
            mask &= df[col].isin(val)
        else:
            mask &= OPS[op](df[col], val)
    return mask


def main():
    df = pd.read_csv("games.csv")
    y = df["well_received"]
    results = []
    for ins in INSIGHTS:
        g = in_group(df, ins["group"])
        results.append({
            "statement": ins["statement"],
            "group": ins["group"],
            "rate_in_group": round(float(y[g].mean()), 3),
            "rate_elsewhere": round(float(y[~g].mean()), 3),
            "n_in_group": int(g.sum()),
        })
    for r in results:
        print(r["n_in_group"], r["rate_in_group"], r["rate_elsewhere"], r["group"])
    with open("insights.json", "w", encoding="utf-8") as fh:
        json.dump({"insights": results}, fh, indent=1)


if __name__ == "__main__":
    main()
EOF
python analysis/insights.py && python -c "import json;print(json.dumps(json.load(open('insights.json'))['insights'],separators=(',',':')))"
```
