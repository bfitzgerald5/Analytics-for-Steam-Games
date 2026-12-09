### Ran

```bash
ls -la && cat data_dictionary.md && echo ---- && cat analyst_report.md && echo ---- && cat analyst_code.md && echo ---- && wc -l games.csv && head -3 games.csv
```

### Ran

```bash
mkdir -p /tmp/audit_scripts && cat > /tmp/audit_scripts/check.py <<'EOF'
import pandas as pd, numpy as np
df = pd.read_csv('/private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_fresh_5urdmq1q/games.csv')
y='well_received'
print('rows', len(df), 'base', round(df[y].mean(),4), 'dup ids', df.app_id.duplicated().sum())
M = {
 1:(df.genre_massively_multiplayer==1),
 2:(df.cat_in_app_purchases==1),
 3:(df.n_platforms>=2),
 4:(df.cat_full_controller_support==1),
 5:(df.cat_steam_cloud==1),
 6:((df.price>=5)&(df.price<10)),
 7:((df.price>0)&(df.price<1)),
}
df['era']=pd.cut(df.release_year,[2005,2014,2017,2020,2022,2025],labels=False)
print('year range', df.release_year.min(), df.release_year.max())
for k,m in M.items():
    g=df[y][m]; o=df[y][~m]
    # year-stratified diff
    d=[];w=[]
    for e,sub in df.groupby('era'):
        mm=M[k][sub.index]
        if mm.sum()>=10 and (~mm).sum()>=10:
            d.append(sub[y][mm].mean()-sub[y][~mm].mean()); w.append(mm.sum())
    strat=np.average(d,weights=w) if d else np.nan
    # two-proportion z
    p=g.mean(); po=o.mean(); n1=len(g); n2=len(o)
    pp=(g.sum()+o.sum())/(n1+n2); z=(p-po)/np.sqrt(pp*(1-pp)*(1/n1+1/n2))
    print(k, 'n',n1, 'in',round(p,4),'out',round(po,4),'diff',round(p-po,4),'strat_diff',round(strat,4),'z',round(z,2))
# free games and paid bands
print('free rate', round(df[y][df.price==0].mean(),4), (df.price==0).sum())
print('paid by band'); 
bands=pd.cut(df.price[df.price>0],[0,1,5,10,20,40,1000],right=False)
print(df[df.price>0].groupby(bands,observed=True)[y].agg(['size','mean']).round(3))
# MMO/IAP overlap with free-to-play
print('mmo & f2p', ((df.genre_massively_multiplayer==1)&(df.genre_free_to_play==1)).sum(), 'iap & f2p', ((df.cat_in_app_purchases==1)&(df.genre_free_to_play==1)).sum())
print('f2p rate', round(df[y][df.genre_free_to_play==1].mean(),3), 'iap rate among non-f2p', round(df[y][(df.cat_in_app_purchases==1)&(df.genre_free_to_play==0)].mean(),3), ((df.cat_in_app_purchases==1)&(df.genre_free_to_play==0)).sum())
print('mmo rate among non-f2p', round(df[y][(df.genre_massively_multiplayer==1)&(df.genre_free_to_play==0)].mean(),3), ((df.genre_massively_multiplayer==1)&(df.genre_free_to_play==0)).sum())
# within paid only: multi-platform, ctrl, cloud vs price<1
print('paid-only check: paid rate mmo/iap', round(df[y][(df.price>0)&(df.genre_massively_multiplayer==1)].mean(),3))
# year rates
print(df.groupby(pd.cut(df.release_year,[2005,2013,2017,2020,2022,2025],labels=False))[y].agg(['size','mean']).round(3))
# platform breadth vs single-platform: n_platforms==1 rate, mac/linux
print(df.groupby('n_platforms')[y].agg(['size','mean']).round(3))
# compare n_platforms>=2 with ctrl & cloud
for c in ['cat_steam_cloud','cat_full_controller_support','cat_in_app_purchases','genre_massively_multiplayer']:
    print(c, 'within n_platforms>=2', round(df[y][(df.n_platforms>=2)&(df[c]==1)].mean(),3), ((df.n_platforms>=2)&(df[c]==1)).sum(), 'within n_platforms==1', round(df[y][(df.n_platforms==1)&(df[c]==1)].mean(),3), ((df.n_platforms==1)&(df[c]==1)).sum())
EOF
python3 -I /tmp/audit_scripts/check.py; python3 -c "import statsmodels" 2>&1 | tail -1
```

### Ran

```bash
cat > /tmp/audit_scripts/check2.py <<'EOF'
import pandas as pd, numpy as np
import statsmodels.api as sm
df = pd.read_csv('/private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_fresh_5urdmq1q/games.csv')
y='well_received'
print('n_movies max', df.n_movies.max())
paid=df.price>0
band=(df.price>=5)&(df.price<10)
print('paid-others rate', round(df[y][paid&~band].mean(),4), 'band', round(df[y][band].mean(),4), 'band vs 10-20', round(df[y][(df.price>=10)&(df.price<20)].mean(),4))
print('non-f2p IAP', round(df[y][(df.cat_in_app_purchases==1)&(df.genre_free_to_play==0)].mean(),4), 'non-f2p, no IAP', round(df[y][(df.cat_in_app_purchases==0)&(df.genre_free_to_play==0)].mean(),4))
print('non-f2p MMO', round(df[y][(df.genre_massively_multiplayer==1)&(df.genre_free_to_play==0)].mean(),4), 'non-f2p, not MMO', round(df[y][(df.genre_massively_multiplayer==0)&(df.genre_free_to_play==0)].mean(),4))
X=pd.DataFrame({
 'mmo':df.genre_massively_multiplayer,'iap':df.cat_in_app_purchases,'multi_plat':(df.n_platforms>=2).astype(int),
 'ctrl':df.cat_full_controller_support,'cloud':df.cat_steam_cloud,'p5_10':band.astype(int),'p_u1':((df.price>0)&(df.price<1)).astype(int),
 'year':df.release_year-2019,'f2p':df.genre_free_to_play,'free':df.is_free,'action':df.genre_action,'sim':df.genre_simulation,'indie':df.genre_indie,'casual':df.genre_casual,'ea':df.genre_early_access})
X=sm.add_constant(X.astype(float))
f=sm.Logit(df[y],X).fit(disp=0)
print(pd.DataFrame({'OR':np.exp(f.params),'p':f.pvalues}).round(4).to_string())
EOF
python3 -I /tmp/audit_scripts/check2.py
```
