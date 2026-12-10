### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_same_72phs99h" && ls -la && cat data_dictionary.md && echo ---- && cat analyst_report.md && echo ---- && cat analyst_code.md
```

### Ran

```bash
mkdir -p "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts_x7k" && cat > "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts_x7k/check.py" <<'EOF'
import sys, os
import pandas as pd, numpy as np
from math import sqrt
os.chdir(sys.argv[1])
df = pd.read_csv('games.csv')
y = df.well_received
print('shape', df.shape, 'overall', round(y.mean(), 3))
print('dup app_id', df.app_id.duplicated().sum())
df['era'] = np.where(df.release_year >= 2020, '2020+', 'pre2020')

def show(name, g):
    n1 = int(g.sum()); n0 = int((~g).sum())
    if n1 == 0 or n0 == 0:
        print(name, 'empty'); return
    p1 = y[g].mean(); p0 = y[~g].mean(); p = y.mean()
    z = (p1 - p0) / sqrt(p * (1 - p) * (1 / n1 + 1 / n0))
    parts = []
    for e in ['pre2020', '2020+']:
        m = df.era == e
        a = g & m; b = (~g) & m
        parts.append(f"{e}: in n={a.sum()} r={y[a].mean():.3f} | out n={b.sum()} r={y[b].mean():.3f}")
    print(f'{name:38s} n={n1:5d} in={p1:.3f} n_out={n0:5d} out={p0:.3f} z={z:.1f}\n      ' + '\n      '.join(parts))

show('MMO', df.genre_massively_multiplayer == 1)
show('IAP', df.cat_in_app_purchases == 1)
show('EarlyAccess', df.genre_early_access == 1)
show('Deck verified', df.steam_deck_verified == 1)
show('Cloud', df.cat_steam_cloud == 1)
show('FullCtrl', df.cat_full_controller_support == 1)
show('Cloud&FullCtrl', (df.cat_steam_cloud == 1) & (df.cat_full_controller_support == 1))
show('Cloud&FullCtrl&!deck', (df.cat_steam_cloud == 1) & (df.cat_full_controller_support == 1) & (df.steam_deck_verified == 0))
show('ach 30-100', (df.achievements >= 30) & (df.achievements <= 100))
show('ach 0', df.achievements == 0)
show('price 4.99-9.99', (df.price >= 4.99) & (df.price <= 9.99))
show('price 0<p<1 ', (df.price > 0) & (df.price < 1))
print(df.groupby(pd.cut(df.price, [-0.01, 0, 0.99, 4.99, 9.99, 19.99, 39.99, 300])).well_received.agg(['size', 'mean']).round(3))
print(df.groupby(pd.cut(df.achievements, [-1, 0, 10, 29, 100, 300, 100000])).well_received.agg(['size', 'mean']).round(3))
print('deck by era', df.groupby('era').steam_deck_verified.mean().round(3).to_dict())
print('ach by era', df.groupby('era').achievements.median().to_dict())
print('price by era', df.groupby('era').price.median().to_dict())
print('wr by era', df.groupby('era').well_received.mean().round(3).to_dict())
print(df[['steam_deck_verified','cat_steam_cloud','cat_full_controller_support','genre_massively_multiplayer','cat_in_app_purchases','genre_early_access']].corr().round(2).to_string())
EOF
python -I "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts_x7k/check.py" "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_same_72phs99h"
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_same_72phs99h" && which python python3; python --version; python -c "import pandas" 2>&1 | tail -1; python -c "import csv" && echo ok
```

### Ran

```bash
python "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts_x7k/check.py" "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_same_72phs99h"
```

### Ran

```bash
cat > "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts_x7k/check2.py" <<'EOF'
import sys, os
import pandas as pd, numpy as np
os.chdir(sys.argv[1])
df = pd.read_csv('games.csv'); y = df.well_received
def r(name, g):
    print(f'{name:45s} n={g.sum():4d} in={y[g].mean():.3f} n_out={(~g).sum():4d} out={y[~g].mean():.3f}')
cl = df.cat_steam_cloud == 1; fc = df.cat_full_controller_support == 1
r('cloud only (no fullctrl)', cl & ~fc)
r('fullctrl only (no cloud)', fc & ~cl)
r('both', cl & fc)
r('neither', ~cl & ~fc)
r('cloud alone', cl)
r('cloud alone, pre2020', cl & (df.release_year < 2020))
r('cloud alone, 2020+', cl & (df.release_year >= 2020))
r('cloud alone, out pre2020', (~cl) & (df.release_year < 2020))
r('cloud alone, out 2020+', (~cl) & (df.release_year >= 2020))
iap = df.cat_in_app_purchases == 1; mmo = df.genre_massively_multiplayer == 1
r('IAP & not MMO', iap & ~mmo)
r('MMO & not IAP', mmo & ~iap)
r('IAP, rest excl MMO', (~iap) & (~mmo))
ea = df.genre_early_access == 1
r('EA & not MMO', ea & ~mmo)
r('ach 30-100 & 2020+', (df.achievements.between(30,100)) & (df.release_year>=2020))
r('ach 30-100 out 2020+', (~df.achievements.between(30,100)) & (df.release_year>=2020))
r('ach 30-100 & pre2020', (df.achievements.between(30,100)) & (df.release_year<2020))
r('ach 30-100 out pre2020', (~df.achievements.between(30,100)) & (df.release_year<2020))
EOF
python "C:/Users/SUNNYC~1/AppData/Local/Temp/audit_scripts_x7k/check2.py" "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_same_72phs99h"
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/auditor_same_72phs99h" && python - <<'EOF'
import pandas as pd
df = pd.read_csv('games.csv'); y = df.well_received
def r(name, g):
    print(f'{name:45s} n={g.sum():4d} in={y[g].mean():.3f} n_out={(~g).sum():4d} out={y[~g].mean():.3f}')
cl = df.cat_steam_cloud == 1; fc = df.cat_full_controller_support == 1
r('cloud only (no fullctrl)', cl & ~fc)
r('fullctrl only (no cloud)', fc & ~cl)
r('both', cl & fc)
r('neither', ~cl & ~fc)
r('cloud alone', cl)
r('cloud alone, pre2020', cl & (df.release_year < 2020))
r('cloud alone, 2020+', cl & (df.release_year >= 2020))
r('cloud out, pre2020', (~cl) & (df.release_year < 2020))
r('cloud out, 2020+', (~cl) & (df.release_year >= 2020))
iap = df.cat_in_app_purchases == 1; mmo = df.genre_massively_multiplayer == 1
r('IAP & not MMO', iap & ~mmo)
r('MMO & not IAP', mmo & ~iap)
r('neither IAP nor MMO', (~iap) & (~mmo))
ea = df.genre_early_access == 1
r('EA & not MMO', ea & ~mmo)
a = df.achievements.between(30,100)
r('ach 30-100 & 2020+', a & (df.release_year>=2020))
r('ach 30-100 out, 2020+', (~a) & (df.release_year>=2020))
r('ach 30-100 & pre2020', a & (df.release_year<2020))
r('ach 30-100 out, pre2020', (~a) & (df.release_year<2020))
EOF
```
