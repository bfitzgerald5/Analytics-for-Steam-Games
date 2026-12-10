### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_fresh_0qlr6hjk" && wc -l games.csv && head -3 games.csv && which python python3
```

### Ran

```bash
mkdir -p "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts" && cat > "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts/check.py" <<'EOF'
import csv, sys, math
from math import comb
path = sys.argv[1]
rows = list(csv.DictReader(open(path, encoding='utf-8')))
N = len(rows)
F = lambda r, c: float(r[c])
y = [int(r['well_received']) for r in rows]
print('N', N, 'base', round(sum(y)/N, 4))

def fisher_p(a, b, c, d):
    # two-sided Fisher exact on 2x2: a=in&1, b=in&0, c=out&1, d=out&0
    n1, n2, k = a+b, c+d, a+c
    tot = comb(n1+n2, k)
    def p(x):
        return comb(n1, x)*comb(n2, k-x)/tot
    p0 = p(a)
    return min(1.0, sum(p(x) for x in range(max(0, k-n2), min(n1, k)+1) if p(x) <= p0*(1+1e-9)))

def test(name, pred):
    ins = [i for i, r in enumerate(rows) if pred(r)]
    S = set(ins)
    oth = [i for i in range(N) if i not in S]
    a = sum(y[i] for i in ins); b = len(ins)-a
    c = sum(y[i] for i in oth); d = len(oth)-c
    ri = a/len(ins) if ins else float('nan'); ro = c/len(oth) if oth else float('nan')
    p = fisher_p(a, b, c, d) if ins and oth else float('nan')
    print(f'{name:55s} n_in={len(ins):5d} in={ri:.3f} else={ro:.3f} diff={ri-ro:+.3f} p={p:.2g}')

print('--- analyst groups')
test('MMO=1', lambda r: F(r,'genre_massively_multiplayer')==1)
test('MMO=0', lambda r: F(r,'genre_massively_multiplayer')==0)
test('early_access=1', lambda r: F(r,'genre_early_access')==1)
test('early_access=0', lambda r: F(r,'genre_early_access')==0)
test('5<=price<20', lambda r: 5<=F(r,'price')<20)
test('price 1-5', lambda r: 1<=F(r,'price')<5)
test('price>=20', lambda r: F(r,'price')>=20)
test('price 0<p<1', lambda r: 0<F(r,'price')<1)
test('price==0', lambda r: F(r,'price')==0)
test('single_player=1', lambda r: F(r,'cat_single_player')==1)
test('single_player=0', lambda r: F(r,'cat_single_player')==0)
test('steam_cloud=1', lambda r: F(r,'cat_steam_cloud')==1)
test('steam_cloud=0', lambda r: F(r,'cat_steam_cloud')==0)
test('full_controller=1', lambda r: F(r,'cat_full_controller_support')==1)
test('full_controller=0', lambda r: F(r,'cat_full_controller_support')==0)

print('--- confounds / overlaps')
test('MMO=1 & single_player=1', lambda r: F(r,'genre_massively_multiplayer')==1 and F(r,'cat_single_player')==1)
test('single_player=1 & MMO=0', lambda r: F(r,'cat_single_player')==1 and F(r,'genre_massively_multiplayer')==0)
test('early_access=1 & price>0', lambda r: F(r,'genre_early_access')==1 and F(r,'price')>0)
test('early_access=1 & price==0', lambda r: F(r,'genre_early_access')==1 and F(r,'price')==0)
test('price 5-20 & early_access=0', lambda r: 5<=F(r,'price')<20 and F(r,'genre_early_access')==0)
test('price 5-20 & single_player=0', lambda r: 5<=F(r,'price')<20 and F(r,'cat_single_player')==0)
test('steam_cloud=1 & single_player=0', lambda r: F(r,'cat_steam_cloud')==1 and F(r,'cat_single_player')==0)
test('steam_cloud=1 & single_player=1', lambda r: F(r,'cat_steam_cloud')==1 and F(r,'cat_single_player')==1)
test('full_ctrl=1 & single_player=0', lambda r: F(r,'cat_full_controller_support')==1 and F(r,'cat_single_player')==0)
test('full_ctrl=1 & single_player=1', lambda r: F(r,'cat_full_controller_support')==1 and F(r,'cat_single_player')==1)
test('full_ctrl=1 & multi_player=1', lambda r: F(r,'cat_full_controller_support')==1 and F(r,'cat_multi_player')==1)
test('single_player=0 & MMO=0 (baseline)', lambda r: F(r,'cat_single_player')==0 and F(r,'genre_massively_multiplayer')==0)
test('steam_cloud=1 & full_ctrl=1', lambda r: F(r,'cat_steam_cloud')==1 and F(r,'cat_full_controller_support')==1)
test('windows-only? n_platforms==1', lambda r: F(r,'n_platforms')==1)
test('year>=2024', lambda r: F(r,'release_year')>=2024)
test('year<2015', lambda r: F(r,'release_year')<2015)
test('MMO=1 & price 5-20', lambda r: F(r,'genre_massively_multiplayer')==1 and 5<=F(r,'price')<20)

print('--- mean of price, MMO, steam cloud by single_player')
for sp in (0,1):
    s=[r for r in rows if F(r,'cat_single_player')==sp]
    print('single_player',sp,'n',len(s),'mean price',round(sum(F(r,'price') for r in s)/len(s),2),
          'steam_cloud rate',round(sum(F(r,'cat_steam_cloud') for r in s)/len(s),3),
          'full_ctrl rate',round(sum(F(r,'cat_full_controller_support') for r in s)/len(s),3))
EOF
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_fresh_0qlr6hjk" && /c/Python314/python -I "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts/check.py" games.csv
```

### Ran

```bash
cat > "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts/check2.py" <<'EOF'
import csv, sys
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8')))
N=len(rows); y=[int(r['well_received']) for r in rows]
F=lambda r,c: float(r[c])
def rate(pred):
    idx=[i for i,r in enumerate(rows) if pred(r)]
    return len(idx), round(sum(y[i] for i in idx)/len(idx),3) if idx else None
print('price>=5', rate(lambda r: F(r,'price')>=5), 'price<5', rate(lambda r: F(r,'price')<5))
print('price>=5 & not EA', rate(lambda r: F(r,'price')>=5 and F(r,'genre_early_access')==0))
print('cloud=1 & full=0', rate(lambda r: F(r,'cat_steam_cloud')==1 and F(r,'cat_full_controller_support')==0))
print('cloud=0 & full=1', rate(lambda r: F(r,'cat_steam_cloud')==0 and F(r,'cat_full_controller_support')==1))
print('cloud=0 & full=0', rate(lambda r: F(r,'cat_steam_cloud')==0 and F(r,'cat_full_controller_support')==0))
print('cloud=1 & full=1', rate(lambda r: F(r,'cat_steam_cloud')==1 and F(r,'cat_full_controller_support')==1))
print('full=1 & cloud=0', rate(lambda r: F(r,'cat_full_controller_support')==1 and F(r,'cat_steam_cloud')==0))
for lo,hi in [(2006,2014),(2015,2019),(2020,2023),(2024,2030)]:
    print('year',lo,hi,'cloud=1',rate(lambda r: lo<=F(r,'release_year')<=hi and F(r,'cat_steam_cloud')==1),
          'cloud=0',rate(lambda r: lo<=F(r,'release_year')<=hi and F(r,'cat_steam_cloud')==0))
    print('year',lo,hi,'full=1',rate(lambda r: lo<=F(r,'release_year')<=hi and F(r,'cat_full_controller_support')==1),
          'full=0',rate(lambda r: lo<=F(r,'release_year')<=hi and F(r,'cat_full_controller_support')==0))
print('MMO=1 n_reviews-free check: MMO rate', rate(lambda r: F(r,'genre_massively_multiplayer')==1))
print('MMO=1 & free', rate(lambda r: F(r,'genre_massively_multiplayer')==1 and F(r,'price')==0))
print('MMO=1 & paid', rate(lambda r: F(r,'genre_massively_multiplayer')==1 and F(r,'price')>0))
print('MMO=0 single=1', rate(lambda r: F(r,'genre_massively_multiplayer')==0 and F(r,'cat_single_player')==1))
print('MMO=0 single=0', rate(lambda r: F(r,'genre_massively_multiplayer')==0 and F(r,'cat_single_player')==0))
EOF
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_fresh_0qlr6hjk" && /c/Python314/python -I "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts/check2.py" games.csv
```
