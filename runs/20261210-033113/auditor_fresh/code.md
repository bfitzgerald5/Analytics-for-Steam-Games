### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_fresh_kstyatc6" && ls -la && cat data_dictionary.md && echo ---- && cat analyst_report.md && echo ---- && cat analyst_code.md && echo ---- && head -5 games.csv && wc -l games.csv
```

### Ran

```bash
mkdir -p "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts" && cat > "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts/audit.py" <<'EOF'
import sys, pandas as pd
from scipy import stats
df = pd.read_csv(sys.argv[1])
y = df.well_received
print("rows", len(df), "base", round(y.mean(),4))
def show(name, m):
    n=int(m.sum()); a=y[m]; b=y[~m]
    p = stats.fisher_exact([[a.sum(), n-a.sum()],[b.sum(), len(b)-b.sum()]])[1] if n>0 else float('nan')
    print(f"{name:55s} n={n:4d} in={a.mean():.3f} out={b.mean():.3f} diff={a.mean()-b.mean():+.3f} p={p:.2g}")
show("MMO", df.genre_massively_multiplayer==1)
show("not single_player", df.cat_single_player==0)
show("IAP", df.cat_in_app_purchases==1)
show("early access", df.genre_early_access==1)
show("cloud & full ctrl", (df.cat_steam_cloud==1)&(df.cat_full_controller_support==1))
show("cloud only", (df.cat_steam_cloud==1)&(df.cat_full_controller_support==0))
show("full ctrl only", (df.cat_steam_cloud==0)&(df.cat_full_controller_support==1))
show("ach>=20", df.achievements>=20)
show("ach>=20 & single", (df.achievements>=20)&(df.cat_single_player==1))
print("--- confounders / checks")
print("single_player count:", df.cat_single_player.value_counts().to_dict())
print("MMO & not single:", pd.crosstab(df.genre_massively_multiplayer, df.cat_single_player).to_dict())
print("MMO & IAP:", pd.crosstab(df.genre_massively_multiplayer, df.cat_in_app_purchases).to_dict())
print("F2P:", pd.crosstab(df.genre_free_to_play, df.cat_in_app_purchases).to_dict())
show("free_to_play", df.genre_free_to_play==1)
show("is_free", df.is_free==1)
show("not single & not F2P", (df.cat_single_player==0)&(df.genre_free_to_play==0))
show("single_player==0 & is_free==0", (df.cat_single_player==0)&(df.is_free==0))
show("IAP & not F2P", (df.cat_in_app_purchases==1)&(df.genre_free_to_play==0))
show("IAP & F2P", (df.cat_in_app_purchases==1)&(df.genre_free_to_play==1))
show("F2P & no IAP", (df.cat_in_app_purchases==0)&(df.genre_free_to_play==1))
show("EA & price>0", (df.genre_early_access==1)&(df.is_free==0))
show("EA & free", (df.genre_early_access==1)&(df.is_free==1))
show("EA & not F2P", (df.genre_early_access==1)&(df.genre_free_to_play==0))
show("not EA & not F2P & paid", (df.genre_early_access==0)&(df.genre_free_to_play==0)&(df.is_free==0))
show("ach>=20 & not F2P", (df.achievements>=20)&(df.genre_free_to_play==0))
show("ach>=20 & paid", (df.achievements>=20)&(df.is_free==0))
show("ach>=20 & 2021+", (df.achievements>=20)&(df.release_year>=2021))
show("ach>=20 & <=2017", (df.achievements>=20)&(df.release_year<=2017))
show("ach>=20 & genre_indie", (df.achievements>=20)&(df.genre_indie==1))
print("ach>=20 by year:", df.groupby(df.achievements>=20).release_year.mean().round(2).to_dict())
print("ach>=20 by price mean:", df.groupby(df.achievements>=20).price.mean().round(2).to_dict())
print("ach>=20 by n_screenshots mean:", df.groupby(df.achievements>=20).n_screenshots.mean().round(2).to_dict())
print("ach>=20 by about_word_count mean:", df.groupby(df.achievements>=20).about_word_count.mean().round(1).to_dict())
print("cloud&ctrl by year:", df.groupby((df.cat_steam_cloud==1)&(df.cat_full_controller_support==1)).release_year.mean().round(2).to_dict())
print("cloud&ctrl by price mean:", df.groupby((df.cat_steam_cloud==1)&(df.cat_full_controller_support==1)).price.mean().round(2).to_dict())
print("EA by year:", df.groupby(df.genre_early_access).release_year.mean().round(2).to_dict())
print("SP0 by year:", df.groupby(df.cat_single_player==0).release_year.mean().round(2).to_dict())
show("cat_steam_cloud", df.cat_steam_cloud==1)
show("full ctrl", df.cat_full_controller_support==1)
show("partial ctrl", df.cat_partial_controller_support==1)
show("ach>=20 & cloud & ctrl", (df.achievements>=20)&(df.cat_steam_cloud==1)&(df.cat_full_controller_support==1))
show("cloud&ctrl & deck", (df.cat_steam_cloud==1)&(df.cat_full_controller_support==1)&(df.steam_deck_verified==1))
show("steam_deck_verified", df.steam_deck_verified==1)
show("ctrl any (full or partial)", (df.cat_full_controller_support==1)|(df.cat_partial_controller_support==1))
EOF
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_fresh_kstyatc6" && python -I "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts/audit.py" games.csv
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_fresh_kstyatc6" && python -c "import pandas, scipy; print(pandas.__version__, scipy.__version__)" 2>&1; python "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts/audit.py" games.csv 2>&1 | head -120
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts" && python - <<'EOF'
import re
s = open("audit.py").read()
s = s.replace("from scipy import stats\n", "import math\n")
s = s.replace("""    p = stats.fisher_exact([[a.sum(), n-a.sum()],[b.sum(), len(b)-b.sum()]])[1] if n>0 else float('nan')""",
"""    p1=a.mean(); p0=b.mean(); pp=y.mean()
    se=math.sqrt(pp*(1-pp)*(1/max(n,1)+1/max(len(b),1)))
    z=(p1-p0)/se if se>0 else 0
    p=math.erfc(abs(z)/math.sqrt(2))""")
open("audit.py","w").write(s)
EOF
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_fresh_kstyatc6" && python "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts/audit.py" games.csv 2>&1
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts" && cat > extra.py <<'EOF'
import sys, pandas as pd
df = pd.read_csv(sys.argv[1]); y=df.well_received
new = df.release_year>=2021
old = ~new
print("2021+ n", new.sum(), "rate", round(y[new].mean(),3), "| <=2020 n", old.sum(), "rate", round(y[old].mean(),3))
for nm,m in [("ach>=20",df.achievements>=20),("cloud",df.cat_steam_cloud==1),("cloud&ctrl",(df.cat_steam_cloud==1)&(df.cat_full_controller_support==1)),("MMO",df.genre_massively_multiplayer==1),("IAP",df.cat_in_app_purchases==1)]:
    for lab,era in [("2021+",new),("<=2020",old)]:
        g=m&era; r=~m&era
        print(f"{nm:12s} {lab:7s} n_in={g.sum():4d} in={y[g].mean():.3f} out={y[r].mean():.3f} diff={y[g].mean()-y[r].mean():+.3f}")
print("MMO & no IAP: n", ((df.genre_massively_multiplayer==1)&(df.cat_in_app_purchases==0)).sum(), "rate", round(y[(df.genre_massively_multiplayer==1)&(df.cat_in_app_purchases==0)].mean(),3))
print("MMO & no F2P: n", ((df.genre_massively_multiplayer==1)&(df.genre_free_to_play==0)).sum(), "rate", round(y[(df.genre_massively_multiplayer==1)&(df.genre_free_to_play==0)].mean(),3))
print("MMO & no F2P & no IAP: n", ((df.genre_massively_multiplayer==1)&(df.genre_free_to_play==0)&(df.cat_in_app_purchases==0)).sum(), "rate", round(y[(df.genre_massively_multiplayer==1)&(df.genre_free_to_play==0)&(df.cat_in_app_purchases==0)].mean(),3))
print("ach>=20 & cloud: n", ((df.achievements>=20)&(df.cat_steam_cloud==1)).sum(), round(y[(df.achievements>=20)&(df.cat_steam_cloud==1)].mean(),3))
print("ach>=20 & no cloud: n", ((df.achievements>=20)&(df.cat_steam_cloud==0)).sum(), round(y[(df.achievements>=20)&(df.cat_steam_cloud==0)].mean(),3))
print("ach>=20 & no cloud & 2021+ n", ((df.achievements>=20)&(df.cat_steam_cloud==0)&new).sum())
print("cloud&ctrl & ach<20 n", ((df.achievements<20)&(df.cat_steam_cloud==1)&(df.cat_full_controller_support==1)).sum(), round(y[(df.achievements<20)&(df.cat_steam_cloud==1)&(df.cat_full_controller_support==1)].mean(),3))
EOF
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_fresh_kstyatc6" && python "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts/extra.py" games.csv 2>&1
```

### Ran

```bash
rm -rf "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts" && ls "C:/Users/SUNNYC~1/AppData/Local/Temp/" | grep -c audit_scripts; ls "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_fresh_kstyatc6"
```
