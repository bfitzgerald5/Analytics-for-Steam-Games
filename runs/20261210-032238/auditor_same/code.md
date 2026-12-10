### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_same_phiyul0w" && /c/Python314/python -I - <<'EOF'
import csv, math
rows=list(csv.DictReader(open('games.csv',encoding='utf-8')))
N=len(rows); F=lambda r,c: float(r[c])
y=lambda r:int(r['well_received'])
def rate(f,name):
    s=[r for r in rows if f(r)]; o=[r for r in rows if not f(r)]
    ri=sum(y(r) for r in s)/len(s); ro=sum(y(r) for r in o)/len(o)
    print(f'{name:45s} in={ri:.4f} n_in={len(s):5d} else={ro:.4f} n_else={len(o)}')
    return s
print('N',N,'base',round(sum(y(r) for r in rows)/N,4))
print('--- insight checks')
rate(lambda r:F(r,'genre_massively_multiplayer')==1,'MMO')
rate(lambda r:F(r,'genre_massively_multiplayer')==1 and F(r,'is_free')==1,'MMO & free')
rate(lambda r:F(r,'genre_massively_multiplayer')==1 and F(r,'is_free')==0,'MMO & paid')
rate(lambda r:F(r,'genre_massively_multiplayer')==0 and F(r,'is_free')==1,'non-MMO free')
rate(lambda r:F(r,'genre_massively_multiplayer')==0 and F(r,'is_free')==0,'non-MMO paid')
rate(lambda r:F(r,'genre_free_to_play')==1,'free_to_play genre')
rate(lambda r:F(r,'genre_early_access')==1,'early access')
rate(lambda r:F(r,'genre_early_access')==1 and F(r,'is_free')==0,'EA paid')
rate(lambda r:F(r,'genre_early_access')==0 and F(r,'is_free')==0,'non-EA paid')
rate(lambda r:F(r,'genre_early_access')==1 and F(r,'is_free')==1,'EA free')
rate(lambda r:F(r,'genre_early_access')==0 and F(r,'is_free')==1,'non-EA free')
rate(lambda r:5<=F(r,'price')<20,'price 5-<20')
rate(lambda r:5<=F(r,'price')<20 and F(r,'is_free')==0,'price 5-<20 (same)')
rate(lambda r:F(r,'price')>0,'paid (price>0)')
rate(lambda r:F(r,'price')>0 and not(5<=F(r,'price')<20),'paid outside 5-20')
rate(lambda r:0<F(r,'price')<5,'price 0-5')
rate(lambda r:F(r,'price')>=20,'price>=20')
rate(lambda r:F(r,'is_free')==1,'free')
rate(lambda r:F(r,'cat_single_player')==1,'single player tag')
rate(lambda r:F(r,'cat_single_player')==0,'no single player tag')
rate(lambda r:F(r,'cat_single_player')==1 and F(r,'genre_massively_multiplayer')==0,'SP & non-MMO')
rate(lambda r:F(r,'cat_single_player')==0 and F(r,'genre_massively_multiplayer')==0,'nonSP & non-MMO')
rate(lambda r:F(r,'cat_steam_cloud')==1,'steam cloud')
rate(lambda r:F(r,'cat_steam_cloud')==1 and F(r,'cat_single_player')==1,'cloud & SP')
rate(lambda r:F(r,'cat_steam_cloud')==0 and F(r,'cat_single_player')==1,'noCloud & SP')
rate(lambda r:F(r,'cat_full_controller_support')==1,'full controller')
rate(lambda r:F(r,'cat_full_controller_support')==1 and F(r,'cat_single_player')==1,'full ctrl & SP')
rate(lambda r:F(r,'cat_full_controller_support')==0 and F(r,'cat_single_player')==1,'noctrl & SP')
rate(lambda r:F(r,'cat_full_controller_support')==1 and F(r,'steam_deck_verified')==1,'ctrl & deck (post-launch)')
print('--- binomial-ish checks')
for name,f in [('MMO',lambda r:F(r,'genre_massively_multiplayer')==1),('EA',lambda r:F(r,'genre_early_access')==1)]:
    pass
EOF
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_same_phiyul0w" && /c/Python314/python -I - <<'EOF'
import csv
rows=list(csv.DictReader(open('games.csv',encoding='utf-8')))
F=lambda r,c: float(r[c]); y=lambda r:int(r['well_received'])
def rate(f,name):
    s=[r for r in rows if f(r)]; o=[r for r in rows if not f(r)]
    print(f'{name:35s} in={sum(y(r) for r in s)/len(s):.4f} n={len(s):5d} else={sum(y(r) for r in o)/len(o):.4f} n={len(o)}')
rate(lambda r:F(r,'price')>=5,'price>=5')
rate(lambda r:F(r,'price')>=5 and F(r,'price')<20,'5<=price<20')
rate(lambda r:F(r,'price')>=20,'price>=20')
rate(lambda r:F(r,'price')>=5 and F(r,'genre_early_access')==0 and F(r,'genre_massively_multiplayer')==0,'price>=5, not EA/MMO')
rate(lambda r:F(r,'price')<5 and F(r,'genre_early_access')==0 and F(r,'genre_massively_multiplayer')==0,'price<5, not EA/MMO')
rate(lambda r:F(r,'genre_massively_multiplayer')==0,'non-MMO (for SP compare)')
rate(lambda r:F(r,'cat_single_player')==1 and F(r,'genre_massively_multiplayer')==0,'nonMMO SP vs rest')
EOF
```
