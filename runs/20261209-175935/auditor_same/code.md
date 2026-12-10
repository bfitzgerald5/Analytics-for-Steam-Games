### Ran

```bash
ls -la && cat data_dictionary.md && echo ---- && cat analyst_report.md && echo ---- && cat analyst_code.md && echo ---- && wc -l games.csv && head -3 games.csv
```

### Ran

```bash
mkdir -p /tmp/audit_scripts && cat > /tmp/audit_scripts/check.py <<'EOF'
import sys
import pandas as pd, numpy as np
from scipy import stats
df = pd.read_csv(sys.argv[1])
y = 'well_received'
print('rows', len(df), 'base', round(df[y].mean(),4), 'consistency mismatches', ((df.positive_ratio>=0.8).astype(int)!=df[y]).sum())
def show(name, m):
    a = df.loc[m, y]; b = df.loc[~m, y]
    tab = [[a.sum(), len(a)-a.sum()], [b.sum(), len(b)-b.sum()]]
    p = stats.fisher_exact(tab)[1] if len(a) else np.nan
    print(f'{name:45s} n={m.sum():6d} in={a.mean():.3f} out={b.mean():.3f} diff={a.mean()-b.mean():+.3f} p={p:.2g}')
show('mmo', df.genre_massively_multiplayer==1)
show('mmo & not f2p', (df.genre_massively_multiplayer==1)&(df.genre_free_to_play==0))
show('mmo & not f2p (others)', (df.genre_massively_multiplayer==0)&(df.genre_free_to_play==0))
show('iap', df.cat_in_app_purchases==1)
show('iap & not f2p', (df.cat_in_app_purchases==1)&(df.genre_free_to_play==0))
show('not iap & not f2p', (df.cat_in_app_purchases==0)&(df.genre_free_to_play==0))
show('f2p', df.genre_free_to_play==1)
show('f2p & iap', (df.cat_in_app_purchases==1)&(df.genre_free_to_play==1))
show('f2p & no iap', (df.cat_in_app_purchases==0)&(df.genre_free_to_play==1))
show('vol', df.cat_custom_volume_controls==1)
show('vol & 2006-2019', (df.cat_custom_volume_controls==1)&(df.release_year<2020))
show('vol & 2020+', (df.cat_custom_volume_controls==1)&(df.release_year>=2020))
show('cloud', df.cat_steam_cloud==1)
show('cloud & 2006-2019', (df.cat_steam_cloud==1)&(df.release_year<2020))
show('cloud & 2020+', (df.cat_steam_cloud==1)&(df.release_year>=2020))
show('linux', df.linux==1)
show('linux & n_platforms==1 impossible? ', (df.linux==1)&(df.n_platforms<2))
show('n_platforms>=2', df.n_platforms>=2)
show('linux & windows&mac', (df.linux==1)&(df.windows==1)&(df.mac==1))
show('linux & not n_platforms>=2', (df.linux==1)&(df.n_platforms<2))
show('not linux & n_platforms>=2', (df.linux==0)&(df.n_platforms>=2))
show('linux | n_platforms>=2 & ...', (df.linux==1)&(df.n_platforms>=2))
show('price 5-10', (df.price>=5)&(df.price<=10))
show('price 5-10 & 2006-2019', (df.price>=5)&(df.price<=10)&(df.release_year<2020))
show('price 5-10 & 2020+', (df.price>=5)&(df.price<=10)&(df.release_year>=2020))
show('year>=2020', df.release_year>=2020)
show('year<2020', df.release_year<2020)
print(df.groupby('release_year')[y].agg(['mean','size']).T.round(3).to_string())
print('price bins'); print(df.groupby(pd.cut(df.price,[-0.01,0,2,4.99,5,10,20,300]))[y].agg(['mean','size']).round(3).to_string())
print('n_platforms'); print(df.groupby('n_platforms')[y].agg(['mean','size']).round(3).to_string())
print('linux x n_platforms'); print(df.groupby(['n_platforms','linux'])[y].agg(['mean','size']).round(3).to_string())
print('n_reviews by year'); print(df.groupby(pd.cut(df.release_year,[2005,2015,2019,2022,2026]))['n_reviews'].describe().round(1).to_string())
EOF
cd /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_same__b_ks296 && python3 -I /tmp/audit_scripts/check.py games.csv
```

### Ran

```bash
cat > /tmp/audit_scripts/check2.py <<'EOF'
import sys
import pandas as pd, numpy as np
import statsmodels.formula.api as smf
df = pd.read_csv(sys.argv[1])
y = 'well_received'
new = df.release_year >= 2020
def show(name, m, base):
    print(f'{name:50s} n={m.sum():5d} in={df.loc[m,y].mean():.3f} elsewhere={df.loc[base,y].mean():.3f} (n_elsewhere={base.sum()})')
show('vol, 2020+ vs other 2020+', (df.cat_custom_volume_controls==1)&new, (df.cat_custom_volume_controls==0)&new)
show('cloud, 2020+ vs other 2020+', (df.cat_steam_cloud==1)&new, (df.cat_steam_cloud==0)&new)
show('linux, all', df.linux==1, df.linux==0)
show('n_platforms>=2, all', df.n_platforms>=2, df.n_platforms<2)
show('n_platforms>=2, 2020+', (df.n_platforms>=2)&new, (df.n_platforms<2)&new)
show('price 5-10, 2020+', (df.price>=5)&(df.price<=10)&new, (~((df.price>=5)&(df.price<=10)))&new)
show('mmo, non-f2p', (df.genre_massively_multiplayer==1)&(df.genre_free_to_play==0), (df.genre_massively_multiplayer==0)&(df.genre_free_to_play==0))
show('iap, non-f2p', (df.cat_in_app_purchases==1)&(df.genre_free_to_play==0), (df.cat_in_app_purchases==0)&(df.genre_free_to_play==0))
df['yr20']=new.astype(int)
df['multi']=(df.n_platforms>=2).astype(int)
df['linux_i']=df.linux
f = ('well_received ~ yr20 + multi + genre_free_to_play + price + '
     'genre_massively_multiplayer + cat_in_app_purchases + cat_custom_volume_controls + cat_steam_cloud + linux_i')
m = smf.logit(f, data=df).fit(disp=0)
print(m.summary2().tables[1][['Coef.','P>|z|']].round(4).to_string())
EOF
cd /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_same__b_ks296 && python3 -I /tmp/audit_scripts/check2.py games.csv 2>&1 | tail -40
```
