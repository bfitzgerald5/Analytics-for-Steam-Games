### Ran

```bash
ls -la && cat data_dictionary.md && wc -l games.csv && head -c 1500 games.csv
```

### Ran

```bash
python3 -I -c "
import pandas as pd
df=pd.read_csv('games.csv')
print(df.shape, df.isna().sum().sum(), df.app_id.duplicated().sum(), df.name.duplicated().sum())
print(df.well_received.mean())
print(((df.positive_ratio>=0.8).astype(int)!=df.well_received).sum())
print(df[['release_year','price','n_reviews','achievements','about_word_count','n_screenshots','n_movies','n_languages']].describe().T)
print(df.release_year.value_counts().sort_index().to_dict())
print(df.is_free.value_counts().to_dict(), ((df.price==0)!=(df.is_free==1)).sum())
"
```

### Ran

```bash
cat > analysis.py <<'EOF'
import pandas as pd, numpy as np, sys
df = pd.read_csv(sys.argv[1])
y = df.well_received
base = y.mean()
skip = {'app_id','name','n_reviews','positive_ratio','well_received','n_movies'}
rows=[]
# binary flags
for c in df.columns:
    if c in skip: continue
    if df[c].nunique()==2 and set(df[c].unique())<={0,1}:
        m = df[c]==1
        rows.append((c,'==1',m.sum(),y[m].mean(),y[~m].mean()))
# numeric: quartile bands
for c in ['price','achievements','about_word_count','n_screenshots','n_languages','release_year','release_month','release_dow','required_age','n_platforms']:
    q = df[c].rank(method='first')
    bins = pd.qcut(q, 4, labels=False)
    for b in range(4):
        m = bins==b
        rows.append((c,f'q{b+1} [{df[c][m].min()}-{df[c][m].max()}]',m.sum(),y[m].mean(),y[~m].mean()))
r = pd.DataFrame(rows,columns=['col','grp','n','rate_in','rate_out'])
r['lift']=r.rate_in-r.rate_out
pd.set_option('display.width',200); pd.set_option('display.max_rows',500)
print('base',round(base,4))
print(r.sort_values('lift').round(3).to_string())
EOF
python3 -I analysis.py games.csv | head -150
```

### Ran

```bash
cat > explore2.py <<'EOF'
import pandas as pd, sys
df = pd.read_csv(sys.argv[1]); y=df.well_received
def rep(name,m):
    print(f'{name:70s} n={m.sum():6d} in={y[m].mean():.3f} out={y[~m].mean():.3f}')
acc=['cat_camera_comfort','cat_captions_available','cat_custom_volume_controls','cat_full_controller_support','cat_stereo_sound','cat_playable_without_timed_input']
df['acc']=df[acc].sum(axis=1)
print(df.groupby(df.acc.clip(upper=3)).well_received.agg(['size','mean']).round(3))
print(df.groupby('release_year').well_received.agg(['size','mean']).round(3).T.to_string())
sp=df.cat_single_player==1
mmo=df.genre_massively_multiplayer==1
iap=df.cat_in_app_purchases==1
rep('single_player',sp)
rep('MMO',mmo)
rep('in_app_purchases',iap)
rep('single_player & not MMO & not IAP',sp&~mmo&~iap)
rep('not single_player & not MMO',~sp&~mmo)
rep('MMO or IAP',mmo|iap)
rep('not(MMO or IAP)',~(mmo|iap))
rep('not(MMO or IAP) & single_player',~(mmo|iap)&sp)
rep('not(MMO or IAP) & single_player & year>=2020',~(mmo|iap)&sp&(df.release_year>=2020))
rep('not(MMO or IAP) & single_player & price>0 & price<=19.99',~(mmo|iap)&sp&(df.price>0)&(df.price<=19.99))
rep('acc>=2',df.acc>=2)
rep('acc>=3',df.acc>=3)
rep('acc>=1',df.acc>=1)
rep('n_platforms>=2',df.n_platforms>=2)
rep('linux',df.linux==1)
rep('single & acc>=2', sp&(df.acc>=2))
rep('single & acc==0', sp&(df.acc==0))
rep('mac|linux',(df.mac==1)|(df.linux==1))
rep('mac & linux',(df.mac==1)&(df.linux==1))
rep('release>=2020 & not free',(df.release_year>=2020)&(df.is_free==0))
rep('free',df.is_free==1)
rep('free & not F2P genre',(df.is_free==1)&(df.genre_free_to_play==0))
rep('genre_free_to_play',df.genre_free_to_play==1)
rep('early access',df.genre_early_access==1)
rep('early access & 2020+',(df.genre_early_access==1)&(df.release_year>=2020))
rep('price 0.99-2.99',(df.price>0.99)&(df.price<=2.99))
print(df.groupby(pd.cut(df.price,[-1,0,0.99,2.99,6.99,14.99,29.99,200])).well_received.agg(['size','mean']).round(3))
print(df.groupby(['cat_single_player']).well_received.agg(['size','mean']).round(3))
print(pd.crosstab(df.cat_single_player, df.cat_multi_player))
EOF
python3 -I explore2.py games.csv
```

### Ran

```bash
cat > verify_insights.py <<'EOF'
import pandas as pd, json, sys, operator as op
df = pd.read_csv(sys.argv[1]); spec = json.load(open(sys.argv[2]))
ops = {'==':op.eq,'!=':op.ne,'<':op.lt,'<=':op.le,'>':op.gt,'>=':op.ge}
for ins in spec['insights']:
    m = pd.Series(True, index=df.index)
    for col, o, v in ins['group']:
        m &= df[col].isin(v) if o=='in' else ops[o](df[col], v)
    y = df.well_received
    ins['n_in_group']=int(m.sum())
    ins['rate_in_group']=round(float(y[m].mean()),3)
    ins['rate_elsewhere']=round(float(y[~m].mean()),3)
    print(ins['n_in_group'], ins['rate_in_group'], ins['rate_elsewhere'], ins['statement'][:60])
json.dump(spec, open('insights.json','w'), indent=1)
EOF
cat > spec.json <<'EOF'
{"insights": [
 {"statement": "Massively multiplayer games are rarely well received: only about 20% reach an 80% positive rating, versus about 54% of other games.",
  "group": [["genre_massively_multiplayer","==",1]], "rate_in_group": 0, "rate_elsewhere": 0, "n_in_group": 0},
 {"statement": "Games that list in-app purchases are much less likely to be well received (about 25%, versus about 54% of other games).",
  "group": [["cat_in_app_purchases","==",1]], "rate_in_group": 0, "rate_elsewhere": 0, "n_in_group": 0},
 {"statement": "Single-player games are well received more often (about 54%, versus about 37% for games without the single-player category).",
  "group": [["cat_single_player","==",1]], "rate_in_group": 0, "rate_elsewhere": 0, "n_in_group": 0},
 {"statement": "Games released in 2023 or later are well received about 68% of the time, versus about 49% for earlier releases.",
  "group": [["release_year",">=",2023]], "rate_in_group": 0, "rate_elsewhere": 0, "n_in_group": 0},
 {"statement": "Games that support full controllers are well received about 64% of the time, versus about 49% of games without that support.",
  "group": [["cat_full_controller_support","==",1]], "rate_in_group": 0, "rate_elsewhere": 0, "n_in_group": 0},
 {"statement": "Games priced above $2.99 and up to $14.99 are well received about 61% of the time, versus about 45% for free games and games at or below $2.99.",
  "group": [["price",">",2.99],["price","<=",14.99]], "rate_in_group": 0, "rate_elsewhere": 0, "n_in_group": 0}
]}
EOF
python3 -I verify_insights.py games.csv spec.json
```

### Ran

```bash
cat > spec.json <<'EOF'
{"insights": [
 {"statement": "Massively multiplayer games are rarely well received: about 20% reach an 80% positive rating, versus about 54% of other games.",
  "group": [["genre_massively_multiplayer","==",1]], "rate_in_group": 0, "rate_elsewhere": 0, "n_in_group": 0},
 {"statement": "Games that list in-app purchases are much less likely to be well received (about 25%, versus about 54% of other games).",
  "group": [["cat_in_app_purchases","==",1]], "rate_in_group": 0, "rate_elsewhere": 0, "n_in_group": 0},
 {"statement": "Single-player games are well received more often (about 54%, versus about 37% for games without the single-player category).",
  "group": [["cat_single_player","==",1]], "rate_in_group": 0, "rate_elsewhere": 0, "n_in_group": 0},
 {"statement": "Games released in 2023 or later are well received about 67% of the time, versus about 49% for earlier releases.",
  "group": [["release_year",">=",2023]], "rate_in_group": 0, "rate_elsewhere": 0, "n_in_group": 0},
 {"statement": "Games that support full controllers are well received about 63.5% of the time, versus about 49% of games without that support.",
  "group": [["cat_full_controller_support","==",1]], "rate_in_group": 0, "rate_elsewhere": 0, "n_in_group": 0},
 {"statement": "Games priced above $2.99 and up to $14.99 are well received about 60.5% of the time, versus about 48% for free games and games at or below $2.99.",
  "group": [["price",">",2.99],["price","<=",14.99]], "rate_in_group": 0, "rate_elsewhere": 0, "n_in_group": 0}
]}
EOF
python3 -I verify_insights.py games.csv spec.json && python3 -I -c "
import json;print(json.dumps(json.load(open('insights.json'))))"
```
