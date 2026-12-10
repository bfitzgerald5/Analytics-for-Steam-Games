### Ran

```bash
ls -la && cat data_dictionary.md && echo ---- && cat analyst_report.md && echo ---- && cat analyst_code.md && echo ---- && wc -l games.csv && head -3 games.csv
```

### Ran

```bash
mkdir -p /tmp/audit_scripts_3rz && cat > /tmp/audit_scripts_3rz/check.py <<'EOF'
import sys
import pandas as pd, numpy as np
from scipy import stats
df = pd.read_csv(sys.argv[1])
y = 'well_received'
print('rows', len(df), 'base', round(df[y].mean(), 3), 'consistency', ((df.positive_ratio >= 0.8).astype(int) != df[y]).sum(), 'nulls', int(df.isna().sum().sum()))
print('mmo vs n_reviews outcome note: n_reviews not used')
def g(name, m, extra=None):
    n = int(m.sum()); r_in = df.loc[m, y].mean(); r_out = df.loc[~m, y].mean()
    tab = pd.crosstab(m, df[y])
    p = stats.chi2_contingency(tab)[1] if tab.shape == (2, 2) else np.nan
    print(f'{name:45s} n={n:5d} in={r_in:.3f} out={r_out:.3f} diff={r_in-r_out:+.3f} p={p:.2g}')
    return m
mmo = df.genre_massively_multiplayer == 1
iap = df.cat_in_app_purchases == 1
vol = df.cat_custom_volume_controls == 1
cloud = df.cat_steam_cloud == 1
lin = df.linux == 1
pr = (df.price >= 5) & (df.price <= 10)
yr = df.release_year >= 2020
f2p = df.genre_free_to_play == 1
sp = df.cat_single_player == 1
print('--- insight groups')
for n_, m in [('mmo', mmo), ('iap', iap), ('vol', vol), ('cloud', cloud), ('linux', lin), ('price5-10', pr), ('year>=2020', yr)]:
    g(n_, m)
print('--- confounds')
g('mmo & not f2p', mmo & ~f2p)
g('mmo & f2p', mmo & f2p)
g('iap & not f2p', iap & ~f2p)
g('iap & f2p', iap & f2p)
g('f2p', f2p)
g('iap & single_player', iap & sp)
g('iap & multi (not sp)', iap & ~sp)
g('vol & single_player', vol & sp)
g('vol & camera_comfort', vol & (df.cat_camera_comfort == 1))
g('vol & captions', vol & (df.cat_captions_available == 1))
g('vol & not f2p', vol & ~f2p)
g('cloud & single_player', cloud & sp)
g('cloud & n_platforms>=2', cloud & (df.n_platforms >= 2))
g('cloud & achievements>0', cloud & (df.achievements > 0))
g('cloud & yr>=2020', cloud & yr)
g('cloud & yr<2020', cloud & ~yr)
g('cloud & free', cloud & (df.price == 0))
g('linux & n_platforms>=2', lin & (df.n_platforms >= 2))
g('linux & n_platforms==1', lin & (df.n_platforms == 1))
g('plat>=2 (non-linux)', (df.n_platforms >= 2) & ~lin)
g('plat>=2 overall', df.n_platforms >= 2)
g('price5-10 & not f2p', pr & ~f2p)
g('price5-10 & yr<2020', pr & ~yr)
g('price5-10 & yr>=2020', pr & yr)
g('price5-10 & single_player', pr & sp)
g('free', df.price == 0)
print('--- year bands (robustness)')
for k, m in [('cloud', cloud), ('vol', vol), ('plat>=2', df.n_platforms >= 2), ('linux', lin), ('price5-10', pr), ('iap', iap), ('mmo', mmo)]:
    for lo, hi in [(2006, 2015), (2016, 2019), (2020, 2025)]:
        b = (df.release_year >= lo) & (df.release_year <= hi)
        a = b & m; o = b & ~m
        print(f'{k:10s} {lo}-{hi} in n={a.sum():5d} {df.loc[a,y].mean():.3f}  out n={o.sum():5d} {df.loc[o,y].mean():.3f}')
print('--- year trend')
print(df.groupby(pd.cut(df.release_year, [2005, 2012, 2016, 2019, 2022, 2025]))[y].agg(['mean', 'size']).to_string())
print('--- price bins')
print(df.groupby(pd.cut(df.price, [-0.01, 0, 2, 5, 10, 20, 300]))[y].agg(['mean', 'size']).to_string())
print('--- n_platforms')
print(df.groupby('n_platforms')[y].agg(['mean', 'size']).to_string())
print('--- steam cloud by n_reviews (outcome-related, for context only)')
print('mean n_reviews by year>=2020', df.groupby(yr)['n_reviews'].median().to_dict())
EOF
python3 -I /tmp/audit_scripts_3rz/check.py /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_fresh_3rvzbns5/games.csv
```

### Ran

```bash
cat > /tmp/audit_scripts_3rz/price.py <<'EOF'
import sys, pandas as pd
df = pd.read_csv(sys.argv[1]); y = 'well_received'
cands = {'5-10': (df.price >= 5) & (df.price <= 10), 'price>=2': df.price >= 2, 'price>=5': df.price >= 5}
for k, m in cands.items():
    print(k, 'overall n', m.sum(), round(df.loc[m, y].mean(), 3), round(df.loc[~m, y].mean(), 3))
    for lo, hi in [(2006, 2015), (2016, 2019), (2020, 2025)]:
        b = (df.release_year >= lo) & (df.release_year <= hi)
        a = b & m; o = b & ~m
        print('   ', lo, hi, 'in', a.sum(), round(df.loc[a, y].mean(), 3), 'out', o.sum(), round(df.loc[o, y].mean(), 3))
print('share of 5-10 games released 2020+:', round((df.loc[cands['5-10'], 'release_year'] >= 2020).mean(), 3))
print('share of all games released 2020+:', round((df.release_year >= 2020).mean(), 3))
EOF
python3 -I /tmp/audit_scripts_3rz/price.py /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_fresh_3rvzbns5/games.csv
```

### Ran

```bash
rm -rf /tmp/audit_scripts_3rz && ls /tmp/audit_scripts_3rz 2>&1 | head -1
```
