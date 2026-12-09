### Ran

```bash
ls -la && cat data_dictionary.md && echo ---- && cat analyst_report.md && echo ---- && cat analyst_code.md
```

### Ran

```bash
mkdir -p /tmp/audit_scripts_$$ && cd /tmp/audit_scripts_$$ && cat > check.py <<'EOF'
import sys, pandas as pd, numpy as np
from scipy import stats
p = sys.argv[1]
df = pd.read_csv(p)
y = 'well_received'
print('shape', df.shape, 'base', round(df[y].mean(),4))
print('dup app_id', df.app_id.duplicated().sum(), 'dup name', df.name.duplicated().sum())
print('nulls', int(df.isna().sum().sum()))
print('wr consistent mismatches', int(((df.positive_ratio>=0.8).astype(int)!=df[y]).sum()))
print('n_movies unique', df.n_movies.unique()[:5])
print('n_reviews<20', int((df.n_reviews<20).sum()))
print('is_free vs price0 mismatch', int(((df.price==0).astype(int)!=df.is_free).sum()))
print('platform mismatch', int((df.n_platforms != df[['windows','mac','linux']].sum(axis=1)).sum()))
print('price<0', int((df.price<0).sum()), 'price value counts top', df.price.value_counts().head(8).to_dict())
print('ach0 n', int((df.achievements==0).sum()))
print('year range', df.release_year.min(), df.release_year.max())
print('windows==0 count', int((df.windows==0).sum()))
print('genre_free_to_play & is_free', pd.crosstab(df.genre_free_to_play, df.is_free).to_dict())
print()
G = {
 'mmo': lambda d: d.genre_massively_multiplayer==1,
 'iap': lambda d: d.cat_in_app_purchases==1,
 'multi_plat': lambda d: d.n_platforms>=2,
 'ctrl': lambda d: d.cat_full_controller_support==1,
 'cloud': lambda d: d.cat_steam_cloud==1,
 'p5_10': lambda d: (d.price>=5)&(d.price<10),
 'paid_u1': lambda d: (d.price>0)&(d.price<1),
}
for k,f in G.items():
    m = f(df)
    a, b = df[y][m], df[y][~m]
    ct = pd.crosstab(m, df[y])
    chi = stats.chi2_contingency(ct)[1]
    # era strat: year buckets
    df['era'] = pd.cut(df.release_year,[2005,2012,2016,2019,2022,2026],labels=False)
    diffs=[];ws=[];rows=[]
    for e,g in df.groupby('era'):
        mm=f(g); 
        if mm.sum()>=20 and (~mm).sum()>=20:
            diffs.append(g[y][mm].mean()-g[y][~mm].mean()); ws.append(mm.sum())
            rows.append((int(e), int(mm.sum()), round(g[y][mm].mean(),3), round(g[y][~mm].mean(),3)))
    print(f"{k}: n={m.sum()} in={a.mean():.4f} out={b.mean():.4f} diff={a.mean()-b.mean():+.4f} chi_p={chi:.2e} strat_diff={np.average(diffs,weights=ws):+.4f}")
    print('   by era (era,n_in,in,out):', rows)
    # year composition
    print('   mean release_year in/out', round(df.release_year[m].mean(),2), round(df.release_year[~m].mean(),2))
EOF
python3 -I check.py /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_same_m6wafvz_/games.csv 2>&1 | head -120
```

### Ran

```bash
cd /tmp/audit_scripts_$$ && cat > check2.py <<'EOF'
import sys, pandas as pd, numpy as np
df = pd.read_csv(sys.argv[1]); y='well_received'
# IAP vs free-to-play confound
print(pd.crosstab([df.is_free, df.genre_free_to_play], df.cat_in_app_purchases, values=df[y], aggfunc='mean').round(3))
print(pd.crosstab([df.is_free, df.genre_free_to_play], df.cat_in_app_purchases))
print('mmo & iap n', int(((df.genre_massively_multiplayer==1)&(df.cat_in_app_purchases==1)).sum()))
print('mmo by is_free', pd.crosstab(df.genre_massively_multiplayer, df.is_free, values=df[y], aggfunc='mean').round(3).to_dict(), pd.crosstab(df.genre_massively_multiplayer, df.is_free).to_dict())
# paid-only comparisons
paid = df[df.price>0]
for nm,m in [('iap',paid.cat_in_app_purchases==1),('mmo',paid.genre_massively_multiplayer==1),('p5_10',(paid.price>=5)&(paid.price<10)),('paid_u1',paid.price<1)]:
    print('paid-only', nm, int(m.sum()), round(paid[y][m].mean(),3), round(paid[y][~m].mean(),3))
free = df[df.price==0]
print('free iap', int((free.cat_in_app_purchases==1).sum()), round(free[y][free.cat_in_app_purchases==1].mean(),3), round(free[y][free.cat_in_app_purchases==0].mean(),3))
# logistic regression via IRLS
def logit(X, yv, it=50):
    X=np.column_stack([np.ones(len(X)), X.astype(float)]); b=np.zeros(X.shape[1])
    for _ in range(it):
        p=1/(1+np.exp(-X@b)); W=p*(1-p)+1e-9
        H=X.T@(X*W[:,None]); g=X.T@(yv-p)
        step=np.linalg.solve(H,g); b+=step
        if np.abs(step).max()<1e-8: break
    se=np.sqrt(np.diag(np.linalg.inv(H)))
    return b, se
df['year']=df.release_year-2019
genres=[c for c in df.columns if c.startswith('genre_')]
cats=[c for c in df.columns if c.startswith('cat_')]
base_ctrl=['year','is_free']+genres
ins = {
 'mmo':(df.genre_massively_multiplayer),
 'iap':(df.cat_in_app_purchases),
 'multi':((df.n_platforms>=2).astype(int)),
 'ctrl':(df.cat_full_controller_support),
 'cloud':(df.cat_steam_cloud),
 'p5_10':((df.price>=5)&(df.price<10)).astype(int),
 'paid_u1':((df.price>0)&(df.price<1)).astype(int),
}
yv=df[y].values
# Model A: year + genres + is_free + all insight vars (joint)
for label, cols in [
  ('year+genre+free only', base_ctrl),
  ('joint all insights', base_ctrl+list(ins.keys())),
]:
    X=pd.DataFrame({c:(ins[c] if c in ins else df[c]) for c in cols})
    b,se=logit(X.values,yv)
    names=['const']+cols
    print('--',label)
    for n,bb,s in zip(names,b,se):
        if n in ins or n in ('is_free',):
            print(f'  {n:10s} OR={np.exp(bb):.3f} z={bb/s:+.2f} p={2*(1-__import__("math").erf(abs(bb/s)/2**0.5))/2*2 if False else 0:.0f}')
EOF
python3 -I check2.py /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_same_m6wafvz_/games.csv 2>&1 | head -80
```

### Ran

```bash
mkdir -p /tmp/audit_scripts_x && cd /tmp/audit_scripts_x && cat > check2.py <<'EOF'
import sys, math, pandas as pd, numpy as np
df = pd.read_csv(sys.argv[1]); y='well_received'
print(pd.crosstab([df.is_free, df.genre_free_to_play], df.cat_in_app_purchases, values=df[y], aggfunc='mean').round(3))
print(pd.crosstab([df.is_free, df.genre_free_to_play], df.cat_in_app_purchases))
print('mmo&iap n', int(((df.genre_massively_multiplayer==1)&(df.cat_in_app_purchases==1)).sum()))
paid = df[df.price>0]
for nm,m in [('iap',paid.cat_in_app_purchases==1),('mmo',paid.genre_massively_multiplayer==1),('p5_10',(paid.price>=5)&(paid.price<10)),('paid_u1',paid.price<1)]:
    print('paid-only', nm, int(m.sum()), round(paid[y][m].mean(),3), round(paid[y][~m].mean(),3))
def logit(X, yv, it=100):
    X=np.column_stack([np.ones(len(X)), X.astype(float)]); b=np.zeros(X.shape[1])
    for _ in range(it):
        p=1/(1+np.exp(-X@b)); W=p*(1-p)+1e-9
        H=X.T@(X*W[:,None]); g=X.T@(yv-p)
        step=np.linalg.solve(H,g); b+=step
        if np.abs(step).max()<1e-8: break
    se=np.sqrt(np.diag(np.linalg.inv(H)))
    return b, se
df['year']=df.release_year-2019
genres=[c for c in df.columns if c.startswith('genre_')]
ins = {
 'mmo':df.genre_massively_multiplayer,
 'iap':df.cat_in_app_purchases,
 'multi':(df.n_platforms>=2).astype(int),
 'ctrl':df.cat_full_controller_support,
 'cloud':df.cat_steam_cloud,
 'p5_10':((df.price>=5)&(df.price<10)).astype(int),
 'paid_u1':((df.price>0)&(df.price<1)).astype(int),
}
yv=df[y].values.astype(float)
for label, extra in [('year+genres+is_free', []), ('+ all insight vars jointly', list(ins))]:
    cols = {'year':df.year,'is_free':df.is_free}
    cols.update({g:df[g] for g in genres})
    cols.update({k:ins[k] for k in extra})
    X=pd.DataFrame(cols)
    b,se=logit(X.values,yv)
    print('--',label)
    for i,n in enumerate(X.columns):
        if n in ins or n=='is_free':
            z=b[i+1]/se[i+1]; p=math.erfc(abs(z)/math.sqrt(2))
            print(f'  {n:9s} OR={math.exp(b[i+1]):.3f} z={z:+.2f} p={p:.2g}')
EOF
python3 -I check2.py /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_same_m6wafvz_/games.csv 2>&1 | head -80
```

### Ran

```bash
cd /tmp/audit_scripts_x && sed -i 's/step=np.linalg.solve(H,g)/step=np.linalg.solve(H+1e-6*np.eye(len(H)),g)/; s/p=1\/(1+np.exp(-X@b))/p=1\/(1+np.exp(-np.clip(X@b,-30,30)))/; s/OR={math.exp(b\[i+1\]):.3f}/OR={math.exp(max(min(b[i+1],20),-20)):.3f}/' check2.py && python3 -I check2.py /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_same_m6wafvz_/games.csv 2>&1 | tail -20; python3 -I -c "
import pandas as pd
df=pd.read_csv('/private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_same_m6wafvz_/games.csv')
print(df.filter(like='genre_').sum().to_dict())"
```

### Ran

```bash
cd /tmp/audit_scripts_x && cat > check3.py <<'EOF'
import sys, math, pandas as pd, numpy as np
df = pd.read_csv(sys.argv[1]); y='well_received'
def logit(X, yv, it=200):
    X=np.column_stack([np.ones(len(X)), X.astype(float)]); b=np.zeros(X.shape[1])
    for _ in range(it):
        eta=np.clip(X@b,-30,30); p=1/(1+np.exp(-eta)); W=p*(1-p)+1e-9
        H=X.T@(X*W[:,None])+1e-6*np.eye(X.shape[1]); g=X.T@(yv-p)
        step=np.linalg.solve(H,g); b+=step
        if np.abs(step).max()<1e-8: break
    se=np.sqrt(np.clip(np.diag(np.linalg.inv(H)),0,None))
    return b, se
df['year']=df.release_year-2019
genres=[c for c in df.columns if c.startswith('genre_') and c!='genre_massively_multiplayer' and c!='genre_free_to_play']
ins = {
 'mmo':df.genre_massively_multiplayer,
 'iap':df.cat_in_app_purchases,
 'multi':(df.n_platforms>=2).astype(int),
 'ctrl':df.cat_full_controller_support,
 'cloud':df.cat_steam_cloud,
 'p5_10':((df.price>=5)&(df.price<10)).astype(int),
 'paid_u1':((df.price>0)&(df.price<1)).astype(int),
}
yv=df[y].values.astype(float)
for label, extra in [('year+genres+is_free', []), ('+ all insight vars jointly', list(ins))]:
    cols={'year':df.year,'is_free':df.is_free,'f2p':df.genre_free_to_play}
    cols.update({g:df[g] for g in genres}); cols.update({k:ins[k] for k in extra})
    X=pd.DataFrame(cols)
    b,se=logit(X.values,yv)
    print('--',label)
    for i,n in enumerate(X.columns):
        if n in ins or n in ('is_free','f2p'):
            z=b[i+1]/se[i+1]; p=math.erfc(abs(z)/math.sqrt(2))
            print(f'  {n:9s} OR={math.exp(max(min(b[i+1],20),-20)):.3f} z={z:+.2f} p={p:.2g}')
EOF
python3 -I check3.py /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_same_m6wafvz_/games.csv 2>&1 | tail -30
```

### Ran

```bash
cd /tmp/audit_scripts_x && cat > check4.py <<'EOF'
import sys, pandas as pd
df=pd.read_csv(sys.argv[1]); y='well_received'
paid=df[df.price>0]
b=pd.cut(paid.price,[0,1,2,3,5,7,10,15,20,30,1000],right=False)
print(paid.groupby(b,observed=True)[y].agg(['size','mean']).round(3))
print('free rate', round(df[df.price==0][y].mean(),3), int((df.price==0).sum()))
m=(paid.price>=5)&(paid.price<10)
print('p5_10 vs other paid', round(paid[y][m].mean(),4), round(paid[y][~m].mean(),4))
m2=paid.price<1
print('paid_u1 vs other paid', round(paid[y][m2].mean(),4), round(paid[y][~m2].mean(),4))
EOF
python3 -I check4.py /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_same_m6wafvz_/games.csv
```

### Ran

```bash
cd /tmp/audit_scripts_x && cat > check5.py <<'EOF'
import sys, pandas as pd, math
from scipy import stats
df=pd.read_csv(sys.argv[1]); y='well_received'
m=(df.price>=5)&(df.price<15)
print('5-15', int(m.sum()), round(df[y][m].mean(),4), round(df[y][~m].mean(),4))
ct=pd.crosstab(m, df[y]); print('chi p', stats.chi2_contingency(ct)[1])
EOF
python3 -I check5.py /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_same_m6wafvz_/games.csv
```
