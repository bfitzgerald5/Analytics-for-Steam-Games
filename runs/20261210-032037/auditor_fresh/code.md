### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_fresh_b9_u30l7" && ls -la && wc -l games.csv && head -3 games.csv
```

### Ran

```bash
mkdir -p "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts_x7" && cat > "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts_x7/check.py" <<'EOF'
import csv, sys, math, random
path = sys.argv[1]
rows = list(csv.DictReader(open(path, encoding='utf-8')))
N = len(rows)
y = [int(r['well_received']) for r in rows]
print('N', N, 'base', round(sum(y)/N, 3))
F = lambda r, c: float(r[c])

def stats(name, pred):
    g = [i for i, r in enumerate(rows) if pred(r)]
    o = [i for i in range(N) if i not in set(g)]
    n = len(g)
    if n == 0 or len(o) == 0:
        print(name, 'empty'); return None
    ri = sum(y[i] for i in g)/n
    ro = sum(y[i] for i in o)/len(o)
    # 95% Wilson-ish normal CI for difference
    se = math.sqrt(ri*(1-ri)/n + ro*(1-ro)/len(o)) if n and len(o) else 0
    print(f'{name}: n_in={n} rate_in={ri:.3f} n_else={len(o)} rate_else={ro:.3f} diff={ri-ro:+.3f} se={se:.3f}')
    return ri, ro, n, g

def perm_p(pred, B=2000, seed=1):
    random.seed(seed)
    g = [pred(r) for r in rows]
    obs = abs(sum(y[i] for i in range(N) if g[i])/max(1,sum(g)) - sum(y[i] for i in range(N) if not g[i])/max(1,N-sum(g)))
    cnt = 0
    yy = y[:]
    for _ in range(B):
        random.shuffle(yy)
        a = [yy[i] for i in range(N) if g[i]]; b = [yy[i] for i in range(N) if not g[i]]
        if abs(sum(a)/len(a) - sum(b)/len(b)) >= obs: cnt += 1
    return (cnt+1)/(B+1)

checks = {
 'I1 single': lambda r: r['cat_single_player']=='1',
 'I2 mmo': lambda r: r['genre_massively_multiplayer']=='1',
 'I3 early_access': lambda r: r['genre_early_access']=='1',
 'I4 price 4.68-8.99': lambda r: 4.68 <= F(r,'price') < 8.99,
 'I5 full ctrl': lambda r: r['cat_full_controller_support']=='1',
 'I6 release>=2023': lambda r: F(r,'release_year') >= 2023,
}
for k, p in checks.items():
    stats(k, p)
    print('   perm p =', round(perm_p(p, B=1000), 4))

print('--- I1 single: by ea and mmo')
stats('single & not EA', lambda r: r['cat_single_player']=='1' and r['genre_early_access']=='0')
stats('not single & not EA', lambda r: r['cat_single_player']=='0' and r['genre_early_access']=='0')
stats('single & not MMO', lambda r: r['cat_single_player']=='1' and r['genre_massively_multiplayer']=='0')
stats('not single & not MMO', lambda r: r['cat_single_player']=='0' and r['genre_massively_multiplayer']=='0')
print('--- I2 MMO: n with cat_single_player=0 and multi_player')
stats('mmo & multi_player', lambda r: r['genre_massively_multiplayer']=='1' and r['cat_multi_player']=='1')
stats('mmo & single', lambda r: r['genre_massively_multiplayer']=='1' and r['cat_single_player']=='1')
stats('nonMMO & multi_player', lambda r: r['genre_massively_multiplayer']=='0' and r['cat_multi_player']=='1')
print('--- I3 EA: by price and free')
stats('EA & free', lambda r: r['genre_early_access']=='1' and r['is_free']=='1')
stats('EA & paid', lambda r: r['genre_early_access']=='1' and r['is_free']=='0')
stats('EA & 2023+', lambda r: r['genre_early_access']=='1' and F(r,'release_year')>=2023)
stats('EA & pre2023', lambda r: r['genre_early_access']=='1' and F(r,'release_year')<2023)
print('--- I4 price: quintile cuts and sweeps')
s = sorted(F(r,'price') for r in rows)
print('price quantiles', [s[int(N*k/10)] for k in range(1,10)])
print('price==0 count', sum(1 for r in rows if F(r,'price')==0), 'rate', round(sum(y[i] for i in range(N) if F(rows[i],'price')==0)/max(1,sum(1 for r in rows if F(r,'price')==0)),3))
for lo,hi in [(0,0.74),(0.74,4.68),(4.68,8.99),(8.99,19.99),(19.99,1e9),(0.01,4.68),(0.01,0.74),(0.74,8.99)]:
    stats(f'price [{lo},{hi})', lambda r,lo=lo,hi=hi: lo<=F(r,'price')<hi)
print('--- I5 controller: by single player')
stats('ctrl & single', lambda r: r['cat_full_controller_support']=='1' and r['cat_single_player']=='1')
stats('ctrl & not single', lambda r: r['cat_full_controller_support']=='1' and r['cat_single_player']=='0')
stats('no ctrl & single', lambda r: r['cat_full_controller_support']=='0' and r['cat_single_player']=='1')
stats('no ctrl & not single', lambda r: r['cat_full_controller_support']=='0' and r['cat_single_player']=='0')
stats('ctrl & not EA', lambda r: r['cat_full_controller_support']=='1' and r['genre_early_access']=='0')
stats('no ctrl & not EA', lambda r: r['cat_full_controller_support']=='0' and r['genre_early_access']=='0')
print('--- I6 recency: release_year rates')
for yr in range(2006, 2027):
    g=[r for r in rows if int(F(r,'release_year'))==yr]
    if g: print(yr, len(g), round(sum(int(r['well_received']) for r in g)/len(g),3))
stats('2023+ & single', lambda r: F(r,'release_year')>=2023 and r['cat_single_player']=='1')
stats('pre2023 & single', lambda r: F(r,'release_year')<2023 and r['cat_single_player']=='1')
stats('2023+ & not single', lambda r: F(r,'release_year')>=2023 and r['cat_single_player']=='0')
stats('pre2023 & not single', lambda r: F(r,'release_year')<2023 and r['cat_single_player']=='0')
print('--- I6 recency: store_followers/positive_ratio check excluded (not needed)')
EOF
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_fresh_b9_u30l7" && python -I "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts_x7/check.py" games.csv
```
