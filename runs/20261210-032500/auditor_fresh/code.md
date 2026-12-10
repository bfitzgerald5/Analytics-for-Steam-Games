### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_fresh__v1iwgxf" && wc -l games.csv && head -3 games.csv
```

### Ran

```bash
mkdir -p "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts_x9" && cat > "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts_x9/check.py" <<'EOF'
import csv, sys, math
path = sys.argv[1]
rows = list(csv.DictReader(open(path, encoding="utf-8")))
N = len(rows)
def f(r, c): return float(r[c])
y = [int(r["well_received"]) for r in rows]
print("N", N, "base rate", round(sum(y)/N, 3))
def rep(label, pred):
    ins = [i for i, r in enumerate(rows) if pred(r)]
    outs = [i for i in range(N) if i not in set(ins)]
    n = len(ins)
    if n == 0 or len(outs) == 0:
        print(label, "n=0"); return
    a = sum(y[i] for i in ins)/n; b = sum(y[i] for i in outs)/len(outs)
    # two-proportion z
    p = (sum(y[i] for i in ins)+sum(y[i] for i in outs))/N
    se = math.sqrt(p*(1-p)*(1/n+1/len(outs))) if 0<p<1 else float('nan')
    z = (a-b)/se if se else float('nan')
    print(f"{label:45s} n={n:4d} in={a:.3f} out={b:.3f} diff={a-b:+.3f} z={z:+.1f}")
rep("deck==1", lambda r: f(r,"steam_deck_verified")==1)
rep("cloud==1", lambda r: f(r,"cat_steam_cloud")==1)
rep("single_player==0", lambda r: f(r,"cat_single_player")==0)
rep("early_access==1", lambda r: f(r,"genre_early_access")==1)
rep("iap==1", lambda r: f(r,"cat_in_app_purchases")==1)
rep("achievements==0", lambda r: f(r,"achievements")==0)
rep("release_year>=2023", lambda r: f(r,"release_year")>=2023)
print("--- era splits (recent = year>=2021)")
for lab, rec in [("recent", True), ("older", False)]:
    sub = [r for r in rows if (f(r,"release_year")>=2021)==rec]
    print("##", lab, len(sub), round(sum(int(r["well_received"]) for r in sub)/len(sub),3))
    for name, pred in [("deck", lambda r: f(r,"steam_deck_verified")==1),
                       ("cloud", lambda r: f(r,"cat_steam_cloud")==1),
                       ("ach0", lambda r: f(r,"achievements")==0),
                       ("sp0", lambda r: f(r,"cat_single_player")==0),
                       ("ea", lambda r: f(r,"genre_early_access")==1),
                       ("iap", lambda r: f(r,"cat_in_app_purchases")==1)]:
        ins=[r for r in sub if pred(r)]; outs=[r for r in sub if not pred(r)]
        if ins and outs:
            print(f"   {name:6s} in n={len(ins):4d} {sum(int(r['well_received']) for r in ins)/len(ins):.3f}  out n={len(outs):4d} {sum(int(r['well_received']) for r in outs)/len(outs):.3f}")
print("--- deck by year")
from collections import defaultdict
d=defaultdict(lambda:[0,0,0,0])
for r in rows:
    k=int(f(r,"release_year")); dk=int(f(r,"steam_deck_verified"))
    d[(k,dk)][0]+=1; d[(k,dk)][1]+=int(r["well_received"])
for k in sorted(set(x[0] for x in d)):
    a=d.get((k,1),[0,0]); b=d.get((k,0),[0,0])
    print(k, "deck n",a[0], "rate", round(a[1]/a[0],2) if a[0] else None, "| non-deck n", b[0], "rate", round(b[1]/b[0],2) if b[0] else None)
print("--- year counts for groups")
for lab,pred in [("sp0",lambda r: f(r,"cat_single_player")==0),("ea",lambda r: f(r,"genre_early_access")==1),("iap",lambda r: f(r,"cat_in_app_purchases")==1),("ach0",lambda r: f(r,"achievements")==0)]:
    ys=[f(r,"release_year") for r in rows if pred(r)]
    print(lab, "median year", sorted(ys)[len(ys)//2] if ys else None, "share>=2023", round(sum(1 for v in ys if v>=2023)/len(ys),2) if ys else None)
print("--- overlaps")
print("sp0 & mmo", sum(1 for r in rows if f(r,"cat_single_player")==0 and f(r,"genre_massively_multiplayer")==1))
print("sp0 & ea", sum(1 for r in rows if f(r,"cat_single_player")==0 and f(r,"genre_early_access")==1))
print("sp0 & iap", sum(1 for r in rows if f(r,"cat_single_player")==0 and f(r,"cat_in_app_purchases")==1))
print("iap & free", sum(1 for r in rows if f(r,"cat_in_app_purchases")==1 and f(r,"is_free")==1), "iap n", sum(1 for r in rows if f(r,"cat_in_app_purchases")==1))
print("iap & ftp genre", sum(1 for r in rows if f(r,"cat_in_app_purchases")==1 and f(r,"genre_free_to_play")==1))
print("ea & ach0", sum(1 for r in rows if f(r,"genre_early_access")==1 and f(r,"achievements")==0))
print("MMO n", sum(1 for r in rows if f(r,"genre_massively_multiplayer")==1))
print("MMO rate", round(sum(int(r['well_received']) for r in rows if f(r,"genre_massively_multiplayer")==1)/max(1,sum(1 for r in rows if f(r,"genre_massively_multiplayer")==1)),3))
print("--- single-player==0 without MMO")
rep("sp0 & not mmo", lambda r: f(r,"cat_single_player")==0 and f(r,"genre_massively_multiplayer")==0)
print("--- achievements==0 by is single-player / free")
rep("ach0 & not free", lambda r: f(r,"achievements")==0 and f(r,"is_free")==0)
print("--- deck with cloud/controller check")
rep("deck & cloud==0", lambda r: f(r,"steam_deck_verified")==1 and f(r,"cat_steam_cloud")==0)
rep("deck & recent", lambda r: f(r,"steam_deck_verified")==1 and f(r,"release_year")>=2021)
rep("deck & older", lambda r: f(r,"steam_deck_verified")==1 and f(r,"release_year")<2021)
EOF
python -I "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts_x9/check.py" "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_fresh__v1iwgxf/games.csv"
```

### Ran

```bash
cat > "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts_x9/scan.py" <<'EOF'
import csv, sys, math
rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
N=len(rows); y=[int(r["well_received"]) for r in rows]
def stat(mask):
    ins=[i for i in range(N) if mask(rows[i])]
    outs=[i for i in range(N) if not mask(rows[i])]
    if len(ins)<20 or len(outs)<20: return None
    a=sum(y[i] for i in ins)/len(ins); b=sum(y[i] for i in outs)/len(outs)
    p=sum(y)/N; se=math.sqrt(p*(1-p)*(1/len(ins)+1/len(outs)))
    return len(ins),a,b,(a-b)/se
# IAP vs free-to-play
print("F2P genre==1 :", stat(lambda r: float(r["genre_free_to_play"])==1))
print("F2P & no IAP :", stat(lambda r: float(r["genre_free_to_play"])==1 and float(r["cat_in_app_purchases"])==0))
print("IAP & not F2P:", stat(lambda r: float(r["cat_in_app_purchases"])==1 and float(r["genre_free_to_play"])==0))
print("IAP & paid(price>0):", stat(lambda r: float(r["cat_in_app_purchases"])==1 and float(r["is_free"])==0))
print("is_free==1:", stat(lambda r: float(r["is_free"])==1))
# scan all binary features (both values) for largest |z|
feats=[c for c in rows[0] if c not in ("app_id","name","n_reviews","positive_ratio","well_received","store_followers")]
res=[]
for c in feats:
    vals=set(r[c] for r in rows)
    if vals <= {"0","1"}:
        s=stat(lambda r,c=c: float(r[c])==1)
        if s: res.append((abs(s[3]),c,"==1",s))
        s0=stat(lambda r,c=c: float(r[c])==0)
        if s0: res.append((abs(s0[3]),c,"==0",s0))
res.sort(reverse=True)
print("n tests approx", len(res))
for z,c,op,s in res[:12]:
    print(f"{c:35s}{op} n={s[0]:4d} in={s[1]:.3f} out={s[2]:.3f} z={s[3]:+.2f}")
EOF
python -I "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts_x9/scan.py" "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_fresh__v1iwgxf/games.csv"
```

### Ran

```bash
rm -rf "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts_x9" && echo removed
```
