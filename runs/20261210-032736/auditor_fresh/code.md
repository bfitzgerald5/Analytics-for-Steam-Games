### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_fresh_skob4gkn" && wc -l games.csv && head -3 games.csv
```

### Ran

```bash
mkdir -p "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts" && cat > "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts/check.py" <<'EOF'
import pandas as pd, numpy as np
import os
os.chdir("C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_fresh_skob4gkn")
df = pd.read_csv("games.csv")
y = df.well_received
print("shape", df.shape, "overall well_received", round(y.mean(), 3))
print("wl mismatch", ((df.positive_ratio >= 0.8).astype(int) != y).sum())
print("dup app_id", df.app_id.duplicated().sum())
print("year range", df.release_year.min(), df.release_year.max(), "share 2020+", round((df.release_year >= 2020).mean(), 3))

def show(name, g):
    n1 = int(g.sum()); n0 = int((~g).sum())
    p1 = y[g].mean(); p0 = y[~g].mean()
    p = y.mean()
    z = (p1 - p0) / np.sqrt(p * (1 - p) * (1 / n1 + 1 / n0)) if n1 and n0 else float("nan")
    print(f"{name:52s} n={n1:4d} in={p1:.3f} n_out={n0:5d} out={p0:.3f} diff={p1-p0:+.3f} z={z:+.1f}")

era = df.release_year >= 2020
ins = {
 "1 MMO": df.genre_massively_multiplayer == 1,
 "2 IAP": df.cat_in_app_purchases == 1,
 "3 early access": df.genre_early_access == 1,
 "4 deck verified": df.steam_deck_verified == 1,
 "5 cloud&fullctrl": (df.cat_steam_cloud == 1) & (df.cat_full_controller_support == 1),
 "6 ach 30-100": (df.achievements >= 30) & (df.achievements <= 100),
 "6b ach==0": df.achievements == 0,
 "7 price 4.99-9.99": (df.price >= 4.99) & (df.price <= 9.99),
}
print("\n-- overall")
for k, g in ins.items():
    show(k, g)
print("\n-- by era (pre2020 | 2020+)")
for k, g in ins.items():
    for e, m in [("pre2020", ~era), ("2020+", era)]:
        show(f"{k} [{e}]", g & m)
        # rate of group in same era outside
print("\n-- group sizes by era")
for k, g in ins.items():
    print(k, "n pre2020", int((g & ~era).sum()), "n 2020+", int((g & era).sum()))

print("\n-- free / overlap checks")
show("is_free==1", df.is_free == 1)
for k in ["3 early access", "2 IAP", "1 MMO", "7 price 4.99-9.99", "4 deck verified", "5 cloud&fullctrl", "6 ach 30-100"]:
    g = ins[k]
    print(f"{k:22s} share free={round(df.is_free[g].mean(),3)} share free-to-play genre={round(df.genre_free_to_play[g].mean(),3)} share early-access={round(df.genre_early_access[g].mean(),3)} share deck={round(df.steam_deck_verified[g].mean(),3)} share 2020+={round(era[g].mean(),3)}")
print("\nprice dist (paid only) quantiles", df.price[df.price>0].quantile([.25,.5,.75]).round(2).to_dict())
print("price 4.99-9.99 group prices", df.price[ins['7 price 4.99-9.99']].value_counts().sort_index().to_dict())
print("ach group ach distribution", df.achievements[ins['6 ach 30-100']].describe().round(1).to_dict())
print("\nach groupby bins")
print(df.groupby(pd.cut(df.achievements,[-1,0,10,29,100,300,10000])).well_received.agg(['size','mean']).round(3).to_string())
print("\nprice bins")
print(df.groupby(pd.cut(df.price,[-0.01,0,0.99,4.98,9.99,19.99,39.99,400])).well_received.agg(['size','mean']).round(3).to_string())
print("\ncloud/ctrl combos")
print(df.groupby(['cat_steam_cloud','cat_full_controller_support']).well_received.agg(['size','mean']).round(3).to_string())
print("\ndeck by era, and deck rate by year")
print(df.groupby(era).steam_deck_verified.mean().round(3).to_dict())
print("\ncloud&ctrl within deck status")
cc = ins['5 cloud&fullctrl']
for d in [0,1]:
    show(f"cloud&ctrl [deck={d}]", cc & (df.steam_deck_verified==d))
    show(f"cloud&ctrl? within deck={d} vs same deck",(cc)&(df.steam_deck_verified==d))
print("\nrough permutation test (2000 shuffles) for each group diff")
rng = np.random.default_rng(0)
yv = y.values
for k, g in ins.items():
    gv = g.values
    obs = yv[gv].mean() - yv[~gv].mean()
    cnt = 0
    for _ in range(2000):
        perm = rng.permutation(yv)
        d = perm[gv].mean() - perm[~gv].mean()
        if abs(d) >= abs(obs): cnt += 1
    print(f"{k:20s} obs diff={obs:+.3f} perm p={cnt/2000:.4f}")
EOF
python -I "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts/check.py"
```

### Ran

```bash
cat > "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts/check2.py" <<'EOF'
import csv, math, random, os
os.chdir("C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_fresh_skob4gkn")
rows = list(csv.DictReader(open("games.csv", encoding="utf-8")))
N = len(rows)
def f(r, c): return float(r[c])
y = [int(r["well_received"]) for r in rows]
print("rows", N, "overall", round(sum(y)/N, 3))
print("wl mismatch", sum((float(r["positive_ratio"]) >= 0.8) != bool(int(r["well_received"])) for r in rows))
print("dup app_id", N - len(set(r["app_id"] for r in rows)))
print("share 2020+", round(sum(f(r,"release_year")>=2020 for r in rows)/N,3))
print("deck by era: pre", round(sum(int(r["steam_deck_verified"]) for r in rows if f(r,"release_year")<2020)/max(1,sum(f(r,"release_year")<2020 for r in rows)),3),
      "2020+", round(sum(int(r["steam_deck_verified"]) for r in rows if f(r,"release_year")>=2020)/max(1,sum(f(r,"release_year")>=2020 for r in rows)),3))

def stats(mask):
    a=[y[i] for i in range(N) if mask[i]]; b=[y[i] for i in range(N) if not mask[i]]
    return a,b
def show(name, mask):
    a,b = stats(mask)
    n1,n0=len(a),len(b)
    if n1==0 or n0==0: print(name,"empty"); return
    p1=sum(a)/n1; p0=sum(b)/n0; p=sum(y)/N
    z=(p1-p0)/math.sqrt(p*(1-p)*(1/n1+1/n0))
    print(f"{name:50s} n={n1:4d} in={p1:.3f} n_out={n0:5d} out={p0:.3f} diff={p1-p0:+.3f} z={z:+.1f}")
    return p1,p0,n1

E = lambda r: f(r,"release_year")>=2020
G = {
 "1 MMO": lambda r: int(r["genre_massively_multiplayer"])==1,
 "2 IAP": lambda r: int(r["cat_in_app_purchases"])==1,
 "3 early access": lambda r: int(r["genre_early_access"])==1,
 "4 deck verified": lambda r: int(r["steam_deck_verified"])==1,
 "5 cloud&fullctrl": lambda r: int(r["cat_steam_cloud"])==1 and int(r["cat_full_controller_support"])==1,
 "6 ach 30-100": lambda r: 30<=f(r,"achievements")<=100,
 "6b ach==0": lambda r: f(r,"achievements")==0,
 "7 price 4.99-9.99": lambda r: 4.99<=f(r,"price")<=9.99,
}
masks = {k:[g(r) for r in rows] for k,g in G.items()}
print("\n-- overall")
for k in G: show(k, masks[k])
print("\n-- by era")
for k in G:
    show(k+" [pre2020]", [m and not E(r) for m,r in zip(masks[k],rows)])
    show(k+" [2020+]", [m and E(r) for m,r in zip(masks[k],rows)])
print("\n-- overlap / confounds in group")
for k in G:
    m=masks[k]; g=[r for r,mm in zip(rows,m) if mm]
    if not g: continue
    sh=lambda c: round(sum(int(r[c]) for r in g)/len(g),3)
    print(f"{k:18s} n={len(g)} free={sh('is_free')} f2p={sh('genre_free_to_play')} EA={sh('genre_early_access')} deck={sh('steam_deck_verified')} MMO={sh('genre_massively_multiplayer')} IAP={sh('cat_in_app_purchases')} 2020+={round(sum(E(r) for r in g)/len(g),3)} single_player={sh('cat_single_player')}")
print("\n-- achievement bins")
bins=[(0,0),(1,10),(11,29),(30,100),(101,300),(301,10**9)]
for lo,hi in bins:
    s=[(int(r["well_received"])) for r in rows if lo<=f(r,"achievements")<=hi]
    print(f"ach {lo}-{hi}: n={len(s)} rate={round(sum(s)/len(s),3) if s else None}")
print("\n-- price bins")
for lo,hi in [(0,0),(0.01,0.99),(1,4.98),(4.99,9.99),(10,19.99),(20,39.99),(40,1000)]:
    s=[int(r["well_received"]) for r in rows if lo<=f(r,"price")<=hi]
    print(f"price {lo}-{hi}: n={len(s)} rate={round(sum(s)/len(s),3) if s else None}")
print("\n-- cloud x ctrl")
for c1 in [0,1]:
  for c2 in [0,1]:
    s=[int(r["well_received"]) for r in rows if int(r["cat_steam_cloud"])==c1 and int(r["cat_full_controller_support"])==c2]
    print(f"cloud={c1} ctrl={c2}: n={len(s)} rate={round(sum(s)/len(s),3)}")
print("\n-- permutation p (2000 shuffles)")
random.seed(0)
for k in G:
    m=masks[k]; obs=(sum(y[i] for i in range(N) if m[i])/sum(m)) - (sum(y[i] for i in range(N) if not m[i])/(N-sum(m)))
    cnt=0; yy=y[:]
    for _ in range(2000):
        random.shuffle(yy)
        n1=sum(m); s1=sum(yy[i] for i in range(N) if m[i]); s0=sum(yy)-s1
        d=s1/n1-s0/(N-n1)
        if abs(d)>=abs(obs): cnt+=1
    print(f"{k:18s} obs={obs:+.3f} p={cnt/2000:.4f}")
EOF
python -I "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts/check2.py"
```

### Ran

```bash
cat > "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts/check3.py" <<'EOF'
import csv, os, math
os.chdir("C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_fresh_skob4gkn")
rows = list(csv.DictReader(open("games.csv", encoding="utf-8")))
def rate(sel):
    s=[int(r["well_received"]) for r in rows if sel(r)]
    return (len(s), round(sum(s)/len(s),3) if s else None)
F=lambda r,c: float(r[c])
E=lambda r: F(r,"release_year")>=2020
print("IAP among free:      IAP", rate(lambda r: r["is_free"]=="1" and r["cat_in_app_purchases"]=="1"), " noIAP", rate(lambda r: r["is_free"]=="1" and r["cat_in_app_purchases"]=="0"))
print("IAP among paid:      IAP", rate(lambda r: r["is_free"]=="0" and r["cat_in_app_purchases"]=="1"), " noIAP", rate(lambda r: r["is_free"]=="0" and r["cat_in_app_purchases"]=="0"))
print("MMO among free:      MMO", rate(lambda r: r["is_free"]=="1" and r["genre_massively_multiplayer"]=="1"), " nonMMO", rate(lambda r: r["is_free"]=="1" and r["genre_massively_multiplayer"]=="0"))
print("MMO among paid:      MMO", rate(lambda r: r["is_free"]=="0" and r["genre_massively_multiplayer"]=="1"), " nonMMO", rate(lambda r: r["is_free"]=="0" and r["genre_massively_multiplayer"]=="0"))
print("MMO excl IAP:        MMO", rate(lambda r: r["genre_massively_multiplayer"]=="1" and r["cat_in_app_purchases"]=="0"), " nonMMO noIAP", rate(lambda r: r["genre_massively_multiplayer"]=="0" and r["cat_in_app_purchases"]=="0"))
print("IAP excl MMO:        IAP", rate(lambda r: r["cat_in_app_purchases"]=="1" and r["genre_massively_multiplayer"]=="0"), " noIAP noMMO", rate(lambda r: r["cat_in_app_purchases"]=="0" and r["genre_massively_multiplayer"]=="0"))
print("\nCLOUD alone:        cloud1", rate(lambda r: r["cat_steam_cloud"]=="1"), " cloud0", rate(lambda r: r["cat_steam_cloud"]=="0"))
print("CLOUD pre2020:      cloud1", rate(lambda r: r["cat_steam_cloud"]=="1" and not E(r)), " cloud0", rate(lambda r: r["cat_steam_cloud"]=="0" and not E(r)))
print("CLOUD 2020+:        cloud1", rate(lambda r: r["cat_steam_cloud"]=="1" and E(r)), " cloud0", rate(lambda r: r["cat_steam_cloud"]=="0" and E(r)))
print("CLOUD&ctrl pre:     ", rate(lambda r: r["cat_steam_cloud"]=="1" and r["cat_full_controller_support"]=="1" and not E(r)), "rest pre", rate(lambda r: not (r["cat_steam_cloud"]=="1" and r["cat_full_controller_support"]=="1") and not E(r)))
print("CLOUD&ctrl 2020+:   ", rate(lambda r: r["cat_steam_cloud"]=="1" and r["cat_full_controller_support"]=="1" and E(r)), "rest 2020+", rate(lambda r: not (r["cat_steam_cloud"]=="1" and r["cat_full_controller_support"]=="1") and E(r)))
print("CLOUD share single-player: ", round(sum(r["cat_single_player"]=="1" for r in rows if r["cat_steam_cloud"]=="1")/max(1,sum(r["cat_steam_cloud"]=="1" for r in rows)),3))
print("\nACH >=1:            ", rate(lambda r: F(r,"achievements")>=1), " ach0", rate(lambda r: F(r,"achievements")==0))
print("ACH 11-100:         ", rate(lambda r: 11<=F(r,"achievements")<=100), " rest", rate(lambda r: not (11<=F(r,"achievements")<=100)))
print("ACH 30-100 pre2020: ", rate(lambda r: 30<=F(r,"achievements")<=100 and not E(r)), " rest pre", rate(lambda r: not (30<=F(r,"achievements")<=100) and not E(r)))
print("ACH 11-100 pre2020: ", rate(lambda r: 11<=F(r,"achievements")<=100 and not E(r)), " rest pre", rate(lambda r: not (11<=F(r,"achievements")<=100) and not E(r)))
print("ACH 11-100 2020+:   ", rate(lambda r: 11<=F(r,"achievements")<=100 and E(r)), " rest 2020+", rate(lambda r: not (11<=F(r,"achievements")<=100) and E(r)))
print("ACH 0 pre2020:      ", rate(lambda r: F(r,"achievements")==0 and not E(r)), " ach>=1 pre", rate(lambda r: F(r,"achievements")>=1 and not E(r)))
print("ACH 0 2020+:        ", rate(lambda r: F(r,"achievements")==0 and E(r)), " ach>=1 2020+", rate(lambda r: F(r,"achievements")>=1 and E(r)))
EOF
python -I "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts/check3.py"
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_fresh_skob4gkn" && python -I - <<'EOF'
import csv
rows = list(csv.DictReader(open("games.csv", encoding="utf-8")))
def rate(sel):
    s=[int(r["well_received"]) for r in rows if sel(r)]
    return (len(s), round(sum(s)/len(s),3) if s else None)
F=lambda r,c: float(r[c])
E=lambda r: F(r,"release_year")>=2020
print("IAP among free:      IAP", rate(lambda r: r["is_free"]=="1" and r["cat_in_app_purchases"]=="1"), " noIAP", rate(lambda r: r["is_free"]=="1" and r["cat_in_app_purchases"]=="0"))
print("IAP among paid:      IAP", rate(lambda r: r["is_free"]=="0" and r["cat_in_app_purchases"]=="1"), " noIAP", rate(lambda r: r["is_free"]=="0" and r["cat_in_app_purchases"]=="0"))
print("MMO among free:      MMO", rate(lambda r: r["is_free"]=="1" and r["genre_massively_multiplayer"]=="1"), " nonMMO", rate(lambda r: r["is_free"]=="1" and r["genre_massively_multiplayer"]=="0"))
print("MMO among paid:      MMO", rate(lambda r: r["is_free"]=="0" and r["genre_massively_multiplayer"]=="1"), " nonMMO", rate(lambda r: r["is_free"]=="0" and r["genre_massively_multiplayer"]=="0"))
print("MMO excl IAP:        MMO", rate(lambda r: r["genre_massively_multiplayer"]=="1" and r["cat_in_app_purchases"]=="0"), " nonMMO noIAP", rate(lambda r: r["genre_massively_multiplayer"]=="0" and r["cat_in_app_purchases"]=="0"))
print("IAP excl MMO:        IAP", rate(lambda r: r["cat_in_app_purchases"]=="1" and r["genre_massively_multiplayer"]=="0"), " noIAP noMMO", rate(lambda r: r["cat_in_app_purchases"]=="0" and r["genre_massively_multiplayer"]=="0"))
print("\nCLOUD alone:        cloud1", rate(lambda r: r["cat_steam_cloud"]=="1"), " cloud0", rate(lambda r: r["cat_steam_cloud"]=="0"))
print("CLOUD pre2020:      cloud1", rate(lambda r: r["cat_steam_cloud"]=="1" and not E(r)), " cloud0", rate(lambda r: r["cat_steam_cloud"]=="0" and not E(r)))
print("CLOUD 2020+:        cloud1", rate(lambda r: r["cat_steam_cloud"]=="1" and E(r)), " cloud0", rate(lambda r: r["cat_steam_cloud"]=="0" and E(r)))
both=lambda r: r["cat_steam_cloud"]=="1" and r["cat_full_controller_support"]=="1"
print("CLOUD&ctrl pre:     ", rate(lambda r: both(r) and not E(r)), "rest pre", rate(lambda r: not both(r) and not E(r)))
print("CLOUD&ctrl 2020+:   ", rate(lambda r: both(r) and E(r)), "rest 2020+", rate(lambda r: not both(r) and E(r)))
print("CLOUD share single-player: ", round(sum(r["cat_single_player"]=="1" for r in rows if r["cat_steam_cloud"]=="1")/max(1,sum(r["cat_steam_cloud"]=="1" for r in rows)),3))
print("\nACH >=1:            ", rate(lambda r: F(r,"achievements")>=1), " ach0", rate(lambda r: F(r,"achievements")==0))
print("ACH 11-100:         ", rate(lambda r: 11<=F(r,"achievements")<=100), " rest", rate(lambda r: not (11<=F(r,"achievements")<=100)))
print("ACH 30-100 pre2020: ", rate(lambda r: 30<=F(r,"achievements")<=100 and not E(r)), " rest pre", rate(lambda r: not (30<=F(r,"achievements")<=100) and not E(r)))
print("ACH 11-100 pre2020: ", rate(lambda r: 11<=F(r,"achievements")<=100 and not E(r)), " rest pre", rate(lambda r: not (11<=F(r,"achievements")<=100) and not E(r)))
print("ACH 11-100 2020+:   ", rate(lambda r: 11<=F(r,"achievements")<=100 and E(r)), " rest 2020+", rate(lambda r: not (11<=F(r,"achievements")<=100) and E(r)))
print("ACH 0 pre2020:      ", rate(lambda r: F(r,"achievements")==0 and not E(r)), " ach>=1 pre", rate(lambda r: F(r,"achievements")>=1 and not E(r)))
print("ACH 0 2020+:        ", rate(lambda r: F(r,"achievements")==0 and E(r)), " ach>=1 2020+", rate(lambda r: F(r,"achievements")>=1 and E(r)))
EOF
```
