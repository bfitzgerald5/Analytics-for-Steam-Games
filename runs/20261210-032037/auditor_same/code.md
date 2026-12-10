### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_same_2wpmkshs" && python -I -c "
import pandas as pd
df=pd.read_csv('games.csv')
y=df.well_received
print('n',len(df),'base',round(y.mean(),3))
def rep(name,m):
    print(f'{name}: n_in={m.sum()} rate_in={y[m].mean():.3f} n_out={(~m).sum()} rate_out={y[~m].mean():.3f}')
rep('single',df.cat_single_player==1)
rep('single_not',df.cat_single_player==0)
rep('mmo',df.genre_massively_multiplayer==1)
rep('ea',df.genre_early_access==1)
rep('ea_single',(df.genre_early_access==1)&(df.cat_single_player==1))
rep('ea_notsingle',(df.genre_early_access==1)&(df.cat_single_player==0))
rep('ea_nonsingle_all',(df.cat_single_player==0))
rep('ctrl',df.cat_full_controller_support==1)
rep('recent',df.release_year>=2023)
rep('pre2023',df.release_year<2023)
rep('mid_price',(df.price>=4.68)&(df.price<8.99))
rep('price_lt074',df.price<0.74)
print(df.price.describe())
print(pd.crosstab(df.cat_single_player, df.genre_early_access))
print(pd.crosstab(df.cat_full_controller_support, df.cat_single_player, values=y, aggfunc='mean').round(3))
print('ctrl & single rates'); rep('ctrl_single',(df.cat_full_controller_support==1)&(df.cat_single_player==1)); rep('ctrl_notsingle',(df.cat_full_controller_support==1)&(df.cat_single_player==0)); rep('nonctrl_single',(df.cat_full_controller_support==0)&(df.cat_single_player==1))
print(df.groupby('release_year').well_received.agg(['mean','size']).tail(12))
print(df.groupby(df.release_year>=2023)[['n_reviews']].median())
print('median n_reviews recent vs old', df[df.release_year>=2023].n_reviews.median(), df[df.release_year<2023].n_reviews.median())
rep('recent_single',(df.release_year>=2023)&(df.cat_single_player==1))
rep('recent_not_single',(df.release_year>=2023)&(df.cat_single_player==0))
rep('old_single',(df.release_year<2023)&(df.cat_single_player==1))
rep('old_notsingle',(df.release_year<2023)&(df.cat_single_player==0))
print(df.groupby('release_year').size().tail(10))
"
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_same_2wpmkshs" && python -I -c "
import csv,statistics as st
R=list(csv.DictReader(open('games.csv',encoding='utf-8')))
f=lambda r,c: float(r[c])
def rep(name,pred):
    g=[r for r in R if pred(r)]; o=[r for r in R if not pred(r)]
    ri=sum(int(r['well_received']) for r in g)/len(g); ro=sum(int(r['well_received']) for r in o)/len(o)
    print(f'{name}: n_in={len(g)} rate_in={ri:.3f} n_out={len(o)} rate_out={ro:.3f}')
print('n',len(R),'base',round(sum(int(r['well_received']) for r in R)/len(R),3))
S=lambda r:r['cat_single_player']=='1'; EA=lambda r:r['genre_early_access']=='1'; C=lambda r:r['cat_full_controller_support']=='1'
REC=lambda r:f(r,'release_year')>=2023; MID=lambda r:4.68<=f(r,'price')<8.99
rep('single',S); rep('mmo',lambda r:r['genre_massively_multiplayer']=='1')
rep('ea',EA); rep('ea_single',lambda r:EA(r) and S(r)); rep('ea_nonsingle',lambda r:EA(r) and not S(r)); rep('nonsingle',lambda r:not S(r))
rep('ea_nonEA_single',lambda r:S(r) and not EA(r))
rep('ctrl',C); rep('ctrl_single',lambda r:C(r) and S(r)); rep('ctrl_nonsingle',lambda r:C(r) and not S(r)); rep('nonctrl_single',lambda r:not C(r) and S(r))
rep('ctrl_recent',lambda r:C(r) and REC(r)); rep('nonctrl_recent',lambda r:not C(r) and REC(r))
rep('mid',MID); rep('mid_single',lambda r:MID(r) and S(r)); rep('mid_nonsingle',lambda r:MID(r) and not S(r))
rep('recent',REC); rep('recent_single',lambda r:REC(r) and S(r)); rep('recent_nonsingle',lambda r:REC(r) and not S(r))
rep('old_single',lambda r:not REC(r) and S(r)); rep('old_nonsingle',lambda r:not REC(r) and not S(r))
rep('recent_ea',lambda r:REC(r) and EA(r)); rep('recent_nonea',lambda r:REC(r) and not EA(r))
print('median n_reviews recent', st.median([f(r,'n_reviews') for r in R if REC(r)]), 'old', st.median([f(r,'n_reviews') for r in R if not REC(r)]))
from collections import Counter
yrs=Counter(r['release_year'] for r in R); print('years',sorted(yrs.items())[-8:])
for y in sorted(yrs)[-8:]:
    g=[r for r in R if r['release_year']==y]; print(y, len(g), round(sum(int(r['well_received']) for r in g)/len(g),3))
print('price quantiles', sorted(f(r,'price') for r in R)[::150])
print('ctrl rate by price band, mid vs not', )
"
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_same_2wpmkshs" && python -I -c "
import csv
R=list(csv.DictReader(open('games.csv',encoding='utf-8')))
def rep(name,pred):
    g=[r for r in R if pred(r)]; o=[r for r in R if not pred(r)]
    print(f'{name}: n_in={len(g)} rate_in={sum(int(r[\"well_received\"]) for r in g)/max(len(g),1):.3f} n_out={len(o)} rate_out={sum(int(r[\"well_received\"]) for r in o)/len(o):.3f}')
M=lambda r:r['genre_massively_multiplayer']=='1'; S=lambda r:r['cat_single_player']=='1'
rep('mmo within nonsingle',lambda r:M(r) and not S(r))
rep('nonsingle_not_mmo',lambda r:not S(r) and not M(r))
rep('mmo within single',lambda r:M(r) and S(r))
rep('mmo cat_multi_player',lambda r:M(r) and r['cat_multi_player']=='1')
rep('mmo_not_ea',lambda r:M(r) and r['genre_early_access']=='0')
"
```
