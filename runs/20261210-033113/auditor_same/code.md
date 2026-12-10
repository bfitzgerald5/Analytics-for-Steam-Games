### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_same_4yserzc9" && python -I -c "
import pandas as pd, numpy as np
from scipy import stats
df=pd.read_csv('games.csv'); y=df.well_received
print('rows',len(df),'base',round(y.mean(),4))
G={
 'mmo':df.genre_massively_multiplayer==1,
 'not_sp':df.cat_single_player==0,
 'iap':df.cat_in_app_purchases==1,
 'ea':df.genre_early_access==1,
 'cloud_ctrl':(df.cat_steam_cloud==1)&(df.cat_full_controller_support==1),
 'cloud':df.cat_steam_cloud==1,
 'ctrl':df.cat_full_controller_support==1,
 'ach20':df.achievements>=20,
 'ach0':df.achievements==0,
 'free':df.is_free==1,
 'mp':df.cat_multi_player==1,
 'ftp':df.genre_free_to_play==1,
}
for k,m in G.items():
  n=m.sum(); k_=y[m].sum()
  p=stats.binomtest(int(k_),int(n),y.mean()).pvalue if n>0 else None
  print(f'{k:10s} n={n:5d} in={y[m].mean():.3f} out={y[~m].mean():.3f} p={p:.2e}')
print()
print('overlaps with not_sp:'); 
for k in ['mmo','iap','ea','free','ftp','mp','ach20']: print(k, (G[k]&G['not_sp']).sum(), 'not_sp within', round(y[G[k]&G['not_sp']].mean(),3) if (G[k]&G['not_sp']).sum() else None)
print('not_sp & not mmo', (G['not_sp']&~G['mmo']).sum(), round(y[G['not_sp']&~G['mmo']].mean(),3))
print('not_sp & mmo', (G['not_sp']&G['mmo']).sum(), round(y[G['not_sp']&G['mmo']].mean(),3))
print('mmo & not sp: n',(G['mmo']&~G['not_sp']).sum())
print('iap&free',(G['iap']&G['free']).sum(), 'iap in free rate', round(y[G['iap']&G['free']].mean(),3) if (G['iap']&G['free']).sum() else None)
print('iap not free rate', round(y[G['iap']&~G['free']].mean(),3), (G['iap']&~G['free']).sum())
print('iap & ftp', (G['iap']&G['ftp']).sum())
print('ftp rate', round(y[G['ftp']].mean(),3), G['ftp'].sum(), 'ftp & not iap', round(y[G['ftp']&~G['iap']].mean(),3), (G['ftp']&~G['iap']).sum())
print('ea & ftp', (G['ea']&G['ftp']).sum(), round(y[G['ea']&G['ftp']].mean(),3) if (G['ea']&G['ftp']).sum() else None)
print('ea & price>0', (G['ea']&(df.price>0)).sum())
print()
print('cloud_ctrl by year rate and yr mean:', df.release_year[G['cloud_ctrl']].mean(), df.release_year[~G['cloud_ctrl']].mean())
print('ach20 year mean', df.release_year[G['ach20']].mean(), df.release_year[~G['ach20']].mean())
print('ach20 by year bucket:')
df['yb']=pd.cut(df.release_year,[2005,2012,2016,2019,2021,2023,2030])
print(df.assign(a=G['ach20']).groupby('yb').apply(lambda d: pd.Series({'n':len(d),'ach20_share':d.a.mean(),'wr_ach20':d.well_received[d.a].mean(),'wr_not':d.well_received[~d.a].mean()})).round(3))
print()
print('cloud_ctrl by year rate:')
print(df.assign(a=G['cloud_ctrl']).groupby('yb').apply(lambda d: pd.Series({'n':len(d),'share':d.a.mean(),'wr_in':d.well_received[d.a].mean(),'wr_out':d.well_received[~d.a].mean()})).round(3))
print()
print('cloud and ctrl, separately:', 'cloud only rate', round(y[G['cloud']&~G['ctrl']].mean(),3), (G['cloud']&~G['ctrl']).sum(), 'ctrl only', round(y[G['ctrl']&~G['cloud']].mean(),3),(G['ctrl']&~G['cloud']).sum(), 'neither', round(y[~G['cloud']&~G['ctrl']].mean(),3), (~G['cloud']&~G['ctrl']).sum())
print('cloud_ctrl & single', round(y[G['cloud_ctrl']&(df.cat_single_player==1)].mean(),3), (G['cloud_ctrl']&(df.cat_single_player==1)).sum())
print('cloud_ctrl & ach20', round(y[G['cloud_ctrl']&G['ach20']].mean(),3), (G['cloud_ctrl']&G['ach20']).sum())
print('cloud_ctrl & not ach20', round(y[G['cloud_ctrl']&~G['ach20']].mean(),3), (G['cloud_ctrl']&~G['ach20']).sum())
print('cloud_ctrl & not ach20 vs not cloud_ctrl & not ach20', round(y[~G['cloud_ctrl']&~G['ach20']].mean(),3))
print('ach20 & not cloud_ctrl', round(y[G['ach20']&~G['cloud_ctrl']].mean(),3))
print('ach20 & not cloud_ctrl & not ach0', round(y[G['ach20']&~G['cloud_ctrl']].mean(),3))
print('ach20 & ~cloud_ctrl rate', round(y[G['ach20']&~G['cloud_ctrl']].mean(),3))
print()
print('year>=2021 rate', round(y[df.release_year>=2021].mean(),3),(df.release_year>=2021).sum())
print('ea by year', df.groupby(G['ea']).release_year.mean())
print('ach20 & pre2016',round(y[G['ach20']&(df.release_year<2016)].mean(),3),(G['ach20']&(df.release_year<2016)).sum(), 'not ach20 pre2016', round(y[~G['ach20']&(df.release_year<2016)].mean(),3),(~G['ach20']&(df.release_year<2016)).sum())
print('ach20 & 2016+', round(y[G['ach20']&(df.release_year>=2016)].mean(),3),(G['ach20']&(df.release_year>=2016)).sum(), 'not ach20 2016+', round(y[~G['ach20']&(df.release_year>=2016)].mean(),3),(~G['ach20']&(df.release_year>=2016)).sum())
print()
print('ea & 2021+', round(y[G['ea']&(df.release_year>=2021)].mean(),3), (G['ea']&(df.release_year>=2021)).sum(), 'not ea 2021+', round(y[~G['ea']&(df.release_year>=2021)].mean(),3))
print('ea & pre2021', round(y[G['ea']&(df.release_year<2021)].mean(),3), (G['ea']&(df.release_year<2021)).sum(), 'not ea pre2021', round(y[~G['ea']&(df.release_year<2021)].mean(),3))
print()
print('mmo & pre2021', (G['mmo']&(df.release_year<2021)).sum(), 'mmo years', df.release_year[G['mmo']].describe().round(1).to_dict())
print('mmo names', df.name[G['mmo']].tolist()[:50])
"

```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_same_4yserzc9" && python -I -c "
import csv, math
rows=list(csv.DictReader(open('games.csv',encoding='utf-8')))
N=len(rows); Y=[int(r['well_received']) for r in rows]
def col(c): return [float(r[c]) for r in rows]
base=sum(Y)/N
print('rows',N,'base',round(base,4))
def stat(name,m):
    idx=[i for i in range(N) if m[i]]; n=len(idx)
    if n==0: print(name,'empty'); return
    k=sum(Y[i] for i in idx); out=[i for i in range(N) if not m[i]]
    ko=sum(Y[i] for i in out)
    p=k/n; po=ko/len(out); se=math.sqrt(base*(1-base)*(1/n))
    z=(p-base)/se
    print(f'{name:38s} n={n:5d} in={p:.3f} out={po:.3f} diff={p-po:+.3f} z_vs_base={z:+.2f}')
    return idx
c=lambda x: col(x)
mmo=[v==1 for v in c('genre_massively_multiplayer')]
sp=c('cat_single_player'); notsp=[v==0 for v in sp]
iap=[v==1 for v in c('cat_in_app_purchases')]
ea=[v==1 for v in c('genre_early_access')]
cl=[v==1 for v in c('cat_steam_cloud')]; ct=[v==1 for v in c('cat_full_controller_support')]
cc=[a and b for a,b in zip(cl,ct)]
ach=c('achievements'); a20=[v>=20 for v in ach]
free=[v==1 for v in c('is_free')]; ftp=[v==1 for v in c('genre_free_to_play')]
mp=[v==1 for v in c('cat_multi_player')]
yr=c('release_year')
print()
for nm,m in [('mmo',mmo),('not_sp',notsp),('iap',iap),('ea',ea),('cloud_ctrl',cc),('cloud',cl),('ctrl',ct),('ach20',a20),('free',free),('ftp',ftp),('multi_player',mp)]:
    stat(nm,m)
print()
both=lambda a,b:[x and y for x,y in zip(a,b)]
neg=lambda a:[not x for x in a]
print('--- overlaps')
stat('not_sp & mmo',both(notsp,mmo))
stat('not_sp & not mmo',both(notsp,neg(mmo)))
stat('not_sp & multi_player',both(notsp,mp))
stat('not_sp & not multi_player',both(notsp,neg(mp)))
stat('iap & free',both(iap,free))
stat('iap & not free',both(iap,neg(free)))
stat('iap & ftp',both(iap,ftp))
stat('iap & not ftp',both(iap,neg(ftp)))
stat('ftp & not iap',both(ftp,neg(iap)))
stat('ea & ftp',both(ea,ftp))
stat('ea & not ftp',both(ea,neg(ftp)))
stat('ea & pre2021',both(ea,[y<2021 for y in yr]))
stat('ea & 2021+',both(ea,[y>=2021 for y in yr]))
stat('not ea & 2021+',both(neg(ea),[y>=2021 for y in yr]))
stat('not ea & pre2021',both(neg(ea),[y<2021 for y in yr]))
stat('ach20 & pre2016',both(a20,[y<2016 for y in yr]))
stat('not ach20 & pre2016',both(neg(a20),[y<2016 for y in yr]))
stat('ach20 & 2016+',both(a20,[y>=2016 for y in yr]))
stat('not ach20 & 2016+',both(neg(a20),[y>=2016 for y in yr]))
stat('ach20 & not cc',both(a20,neg(cc)))
stat('not ach20 & not cc',both(neg(a20),neg(cc)))
stat('cc & ach20',both(cc,a20))
stat('cc & not ach20',both(cc,neg(a20)))
stat('cc & single',both(cc,[v==1 for v in sp]))
stat('cc & not single',both(cc,notsp))
stat('cloud only',both(cl,neg(ct)))
stat('ctrl only',both(ct,neg(cl)))
stat('neither',both(neg(cl),neg(ct)))
stat('cc & 2021+',both(cc,[y>=2021 for y in yr]))
stat('cc & pre2021',both(cc,[y<2021 for y in yr]))
stat('not cc & 2021+',both(neg(cc),[y>=2021 for y in yr]))
stat('not cc & pre2021',both(neg(cc),[y<2021 for y in yr]))
print()
print('release_year mean in/out for groups:')
for nm,m in [('mmo',mmo),('not_sp',notsp),('iap',iap),('ea',ea),('cc',cc),('ach20',a20)]:
    ii=[yr[i] for i in range(N) if m[i]]; oo=[yr[i] for i in range(N) if not m[i]]
    print(nm, round(sum(ii)/len(ii),2), round(sum(oo)/len(oo),2))
print('year rate:')
for lo,hi in [(2006,2012),(2013,2016),(2017,2019),(2020,2021),(2022,2023),(2024,2030)]:
    m=[lo<=y<=hi for y in yr]; stat(f'{lo}-{hi}',m)
print('single_player missing rate: 0-values count', sum(1 for v in sp if v==0))
print('mmo names:', [r['name'] for r,m in zip(rows,mmo) if m][:48])
"

```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_same_4yserzc9" && python -I -c "
import csv
rows=list(csv.DictReader(open('games.csv',encoding='utf-8')))
def g(r,c): return float(r[c])
def s(name,f):
    sub=[r for r in rows if f(r)]; n=len(sub)
    print(f'{name:28s} n={n:4d} rate={sum(int(r[\"well_received\"]) for r in sub)/max(n,1):.3f}')
s('free & iap', lambda r: g(r,'is_free')==1 and g(r,'cat_in_app_purchases')==1)
s('free & not iap', lambda r: g(r,'is_free')==1 and g(r,'cat_in_app_purchases')==0)
s('paid & iap', lambda r: g(r,'is_free')==0 and g(r,'cat_in_app_purchases')==1)
s('paid & not iap', lambda r: g(r,'is_free')==0 and g(r,'cat_in_app_purchases')==0)
s('iap & not sp', lambda r: g(r,'cat_in_app_purchases')==1 and g(r,'cat_single_player')==0)
s('iap & sp', lambda r: g(r,'cat_in_app_purchases')==1 and g(r,'cat_single_player')==1)
s('not sp & not mmo & not iap', lambda r: g(r,'cat_single_player')==0 and g(r,'genre_massively_multiplayer')==0 and g(r,'cat_in_app_purchases')==0)
s('ach20 & 2016+ & cc=0', lambda r: g(r,'achievements')>=20 and g(r,'release_year')>=2016 and not (g(r,'cat_steam_cloud')==1 and g(r,'cat_full_controller_support')==1))
s('ea & not free', lambda r: g(r,'genre_early_access')==1 and g(r,'is_free')==0)
s('not ea & not free', lambda r: g(r,'genre_early_access')==0 and g(r,'is_free')==0)
s('ea & free', lambda r: g(r,'genre_early_access')==1 and g(r,'is_free')==1)
s('not ea & free', lambda r: g(r,'genre_early_access')==0 and g(r,'is_free')==1)
" 2>&1

```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_same_4yserzc9" && python -I -c "
import csv
rows=list(csv.DictReader(open('games.csv',encoding='utf-8')))
def rate(f):
    ins=[r for r in rows if f(r)]; out=[r for r in rows if not f(r)]
    y=lambda L: sum(int(r['well_received']) for r in L)
    return len(ins), round(y(ins)/len(ins),4), len(out), round(y(out)/len(out),4)
print('ins2 not_sp', rate(lambda r: float(r['cat_single_player'])==0))
print('ins2 not_sp & not mmo', rate(lambda r: float(r['cat_single_player'])==0 and float(r['genre_massively_multiplayer'])==0))
print('ins6 ach20 & 2016+', rate(lambda r: float(r['achievements'])>=20 and float(r['release_year'])>=2016))
print('ins6 ach20 only', rate(lambda r: float(r['achievements'])>=20))
print('ins5 cc', rate(lambda r: float(r['cat_steam_cloud'])==1 and float(r['cat_full_controller_support'])==1))
print('ins1 mmo', rate(lambda r: float(r['genre_massively_multiplayer'])==1))
print('ins3 iap', rate(lambda r: float(r['cat_in_app_purchases'])==1))
print('ins4 ea', rate(lambda r: float(r['genre_early_access'])==1))
" 2>&1

```
