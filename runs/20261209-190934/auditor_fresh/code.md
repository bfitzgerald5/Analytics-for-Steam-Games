### Ran

```bash
ls -la && cat data_dictionary.md && echo ---- && cat analyst_report.md && echo ---- && cat analyst_code.md && echo ---- && head -3 games.csv && wc -l games.csv
```

### Ran

```bash
mkdir -p /tmp/audit_scripts && cat > /tmp/audit_scripts/check.py <<'EOF'
import sys, pandas as pd
df = pd.read_csv(sys.argv[1])
y = df.well_received
print("n", len(df), "base", round(y.mean(),3), "dup name", df.name.duplicated().sum())
def show(name, m):
    print(f"{name:60s} n={int(m.sum()):4d} in={y[m].mean():.3f} else={y[~m].mean():.3f} gap={y[m].mean()-y[~m].mean():+.3f}")
show("cloud & price>0.99", (df.cat_steam_cloud==1)&(df.price>0.99))
show("cloud & price>0.99 (alt: cloud only)", (df.cat_steam_cloud==1))
show("price>0.99 only", df.price>0.99)
show("cloud==0 & price>0.99", (df.cat_steam_cloud==0)&(df.price>0.99))
show("cloud==1 & price<=0.99", (df.cat_steam_cloud==1)&(df.price<=0.99))
show("full_controller", df.cat_full_controller_support==1)
show("full_controller & partial", (df.cat_full_controller_support==1)|(df.cat_partial_controller_support==1))
show("n_platforms>1", df.n_platforms>1)
show("n_platforms==1", df.n_platforms==1)
show("is_free==1", df.is_free==1)
show("price>0 (paid)", df.price>0)
show("MMO", df.genre_massively_multiplayer==1)
show("release_year>=2021", df.release_year>=2021)
show("release_year>=2021 & is_free==0", (df.release_year>=2021)&(df.is_free==0))
print("year counts", df.release_year.value_counts().sort_index().to_dict())
print("year rates", y.groupby(df.release_year).agg(['mean','size']).round(2).to_dict())
print("n_platforms x is_free", pd.crosstab(df.n_platforms, df.is_free).to_dict())
print("platform: mac", df.mac.mean().round(3), "linux", df.linux.mean().round(3), "windows", df.windows.mean().round(3))
print("n_platforms>1 & free", y[(df.n_platforms>1)&(df.is_free==1)].mean().round(3), int(((df.n_platforms>1)&(df.is_free==1)).sum()))
print("n_platforms==1 & free", y[(df.n_platforms==1)&(df.is_free==1)].mean().round(3), int(((df.n_platforms==1)&(df.is_free==1)).sum()))
print("n_platforms>1 & paid", y[(df.n_platforms>1)&(df.is_free==0)].mean().round(3), int(((df.n_platforms>1)&(df.is_free==0)).sum()))
print("n_platforms==1 & paid", y[(df.n_platforms==1)&(df.is_free==0)].mean().round(3), int(((df.n_platforms==1)&(df.is_free==0)).sum()))
print("cloud&price>0.99 by year>=2021", y[(df.cat_steam_cloud==1)&(df.price>0.99)&(df.release_year>=2021)].mean().round(3), int(((df.cat_steam_cloud==1)&(df.price>0.99)&(df.release_year>=2021)).sum()))
print("cloud&price>0.99 pre2021", y[(df.cat_steam_cloud==1)&(df.price>0.99)&(df.release_year<2021)].mean().round(3))
print("mmo by free", y[(df.genre_massively_multiplayer==1)].mean().round(3), "mmo free", int(((df.genre_massively_multiplayer==1)&(df.is_free==1)).sum()), y[(df.genre_massively_multiplayer==1)&(df.is_free==1)].mean().round(3) if ((df.genre_massively_multiplayer==1)&(df.is_free==1)).sum() else None)
print("mmo paid", y[(df.genre_massively_multiplayer==1)&(df.is_free==0)].mean().round(3), int(((df.genre_massively_multiplayer==1)&(df.is_free==0)).sum()))
print("free_to_play genre", y[df.genre_free_to_play==1].mean().round(3), int((df.genre_free_to_play==1).sum()))
print("n_reviews not used; price==0 vs is_free check:", ((df.price==0)!=(df.is_free==1)).sum())
EOF
python3 -I /tmp/audit_scripts/check.py /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_fresh_2a906juj/games.csv
```

### Ran

```bash
cat > /tmp/audit_scripts/strat.py <<'EOF'
import sys, pandas as pd
df = pd.read_csv(sys.argv[1]); y = df.well_received
recent = df.release_year>=2021
groups = {
 "cloud&price>0.99": (df.cat_steam_cloud==1)&(df.price>0.99),
 "full_controller": df.cat_full_controller_support==1,
 "n_platforms>1": df.n_platforms>1,
 "is_free": df.is_free==1,
 "MMO": df.genre_massively_multiplayer==1,
}
for name,g in groups.items():
    row=[]
    for stratum,s in [("2021+",recent),("pre-2021",~recent)]:
        a=g&s; b=(~g)&s
        ra = y[a].mean() if a.sum() else float('nan'); rb = y[b].mean() if b.sum() else float('nan')
        row.append(f"{stratum}: in={ra:.3f}(n={a.sum()}) else={rb:.3f}(n={b.sum()})")
    print(f"{name:18s} | " + " | ".join(row))
# paid-only check for controller and platforms (price confound)
paid = df.price>0
for name,g in [("full_controller",df.cat_full_controller_support==1),("n_platforms>1",df.n_platforms>1),("cloud",df.cat_steam_cloud==1)]:
    a=g&paid; b=(~g)&paid
    print(f"paid-only {name:16s} in={y[a].mean():.3f}(n={a.sum()}) else={y[b].mean():.3f}(n={b.sum()})")
EOF
python3 -I /tmp/audit_scripts/strat.py /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_fresh_2a906juj/games.csv
```

### Ran

```bash
rm -rf /tmp/audit_scripts && ls /tmp/audit_scripts 2>&1 | head -1
```
