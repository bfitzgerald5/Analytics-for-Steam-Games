### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_same_8bldtee0" && ls -la && cat data_dictionary.md && echo ---- && cat analyst_report.md && echo ---- && cat analyst_code.md
```

### Ran

```bash
mkdir -p "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts" && cd "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts" && cat > check.py <<'EOF'
import sys, pandas as pd
df = pd.read_csv(sys.argv[1])
y = df.well_received
print(df.shape, round(y.mean(),3))
print("label mismatch", ((df.positive_ratio>=0.8).astype(int)!=y).sum())
print("nulls", df.isna().sum()[df.isna().sum()>0].to_dict())
def rep(name, m):
    m = m.astype(bool)
    print(f"{name:45s} n={m.sum():5d} in={y[m].mean():.3f} out={y[~m].mean():.3f} diff={y[m].mean()-y[~m].mean():+.3f}")
print("--- insight groups")
rep("deck==1", df.steam_deck_verified==1)
rep("cloud==1", df.cat_steam_cloud==1)
rep("single_player==0", df.cat_single_player==0)
rep("single_player==1", df.cat_single_player==1)
rep("early_access==1", df.genre_early_access==1)
rep("iap==1", df.cat_in_app_purchases==1)
rep("achievements==0", df.achievements==0)
rep("year>=2023", df.release_year>=2023)
print("--- extra")
rep("MMO==1", df.genre_massively_multiplayer==1)
rep("free_to_play==1", df.genre_free_to_play==1)
rep("is_free==1", df.is_free==1)
rep("single_player==0 & not F2P", (df.cat_single_player==0)&(df.genre_free_to_play==0))
rep("EA & not F2P", (df.genre_early_access==1)&(df.genre_free_to_play==0))
rep("iap & not F2P", (df.cat_in_app_purchases==1)&(df.genre_free_to_play==0))
rep("iap & free", (df.cat_in_app_purchases==1)&(df.is_free==1))
print("release_year counts:"); print(df.groupby('release_year').well_received.agg(['mean','size']).round(2).T.to_string())
EOF
python -I check.py "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_same_8bldtee0/games.csv"
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts" && (which -a python python3; ls /c/Python3*/python 2>/dev/null; python -c "import csv" && echo ok); pip install -q pandas 2>&1 | tail -2; python -I -c "import pandas; print(pandas.__version__)"
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts" && /c/Python314/python -I check.py "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_same_8bldtee0/games.csv"
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts" && for p in "/c/Users/Sunny Cheung/miniconda3/python" "/c/Users/Sunny Cheung/AppData/Local/Programs/Python/Python312/python" "/c/Python314/python"; do echo "== $p"; "$p" -c "import pandas,sys; print(sys.executable, pandas.__version__)" 2>&1 | tail -1; done
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts" && /c/Python314/python check.py "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_same_8bldtee0/games.csv"
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts" && cat > check2.py <<'EOF'
import sys, pandas as pd
df = pd.read_csv(sys.argv[1]); y = df.well_received
def rate(m): m=m.astype(bool); return f"n={m.sum():4d} in={y[m].mean():.3f} out={y[~m].mean():.3f} diff={y[m].mean()-y[~m].mean():+.3f}"
for cut in [2021, 2023]:
    print(f"=== era split at {cut}")
    old = df.release_year < cut
    for name, col, val in [("deck","steam_deck_verified",1),("cloud","cat_steam_cloud",1),("ach==0","achievements",0),("single==0","cat_single_player",0),("EA","genre_early_access",1),("IAP","cat_in_app_purchases",1)]:
        m = df[col]==val
        print(f"  {name:10s} old: {rate(m[old]) if False else ''}", end="")
        for lab, era in [("old",old),("new",~old)]:
            s = df[era]; ms = (s[col]==val)
            print(f" {lab}[{ms.sum()} in={s.well_received[ms].mean():.3f} out={s.well_received[~ms].mean():.3f}]", end="")
        print()
print("=== share of groups by era (2023 cut)")
new = df.release_year>=2023
for col,val in [("steam_deck_verified",1),("cat_steam_cloud",1),("achievements",0),("cat_single_player",0),("genre_early_access",1),("cat_in_app_purchases",1)]:
    print(f"  {col:22s} share_new_in_group={new[df[col]==val].mean():.2f} overall_new={new.mean():.2f}")
print("=== single_player==0 composition")
sp0 = df[df.cat_single_player==0]
print("  MMO share", round(sp0.genre_massively_multiplayer.mean(),2), "F2P share", round(sp0.genre_free_to_play.mean(),2))
nm = sp0[sp0.genre_massively_multiplayer==0]
print("  sp0 & not MMO:", len(nm), round(nm.well_received.mean(),3))
print("  sp0 & not MMO & not F2P:", len(nm[nm.genre_free_to_play==0]), round(nm[nm.genre_free_to_play==0].well_received.mean(),3))
print("  MMO-only rate among sp==1:", round(df[(df.cat_single_player==1)&(df.genre_massively_multiplayer==1)].well_received.mean(),3), len(df[(df.cat_single_player==1)&(df.genre_massively_multiplayer==1)]))
print("=== EA & IAP excluding MMO & F2P")
base = (df.genre_massively_multiplayer==0)&(df.genre_free_to_play==0)
for col in ["genre_early_access","cat_in_app_purchases","cat_steam_cloud","steam_deck_verified","achievements"]:
    v = 0 if col=="achievements" else 1
    m = df[col]==v if col=="achievements" else df[col]==1
    print(f"  {col:22s} n={(m&base).sum():4d} in={y[m&base].mean():.3f} out={y[(~m)&base].mean():.3f}")
print("=== achievements==0 vs >0 by release year")
print(df.groupby([new, df.achievements==0]).well_received.agg(['mean','size']).round(3).to_string())
EOF
/c/Python314/python check2.py "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_same_8bldtee0/games.csv"
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts" && cat > final.py <<'EOF'
import sys, pandas as pd, json
df = pd.read_csv(sys.argv[1]); y = df.well_received
m = (df.cat_single_player==0)&(df.genre_massively_multiplayer==0)
print("sp0 non-MMO", m.sum(), round(y[m].mean(),3), "elsewhere", round(y[~m].mean(),3))
for name, g in [("deck",df.steam_deck_verified==1),("cloud",df.cat_steam_cloud==1),("ea",df.genre_early_access==1),("iap",df.cat_in_app_purchases==1),("ach0",df.achievements==0),("2023+",df.release_year>=2023)]:
    print(name, g.sum(), round(y[g].mean(),3), round(y[~g].mean(),3))
EOF
/c/Python314/python final.py "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_same_8bldtee0/games.csv"
```
