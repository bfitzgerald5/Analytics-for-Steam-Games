### Ran

```bash
ls -la && cat data_dictionary.md && echo ---- && cat analyst_report.md && echo ---- && cat analyst_code.md && echo ---- && wc -l games.csv && head -3 games.csv
```

### Ran

```bash
mkdir -p /tmp/audit_scripts_x && cat > /tmp/audit_scripts_x/check.py <<'EOF'
import sys, pandas as pd, numpy as np
df = pd.read_csv(sys.argv[1]); y = df.well_received
print("N", len(df), "overall", round(y.mean(),3), "nulls", int(df.isna().sum().sum()))
def ev(name, m):
    n=int(m.sum()); r=y[m].mean(); re=y[~m].mean()
    se=np.sqrt(r*(1-r)/n)
    print(f"{name:45s} n={n:4d} in={r:.3f} ±{1.96*se:.3f} else={re:.3f} diff={r-re:+.3f}")
ev("steam_cloud", df.cat_steam_cloud==1)
ev("is_free", df.is_free==1)
ev("price>0", df.price>0)
ev("f2p genre", df.genre_free_to_play==1)
ev("mmo", df.genre_massively_multiplayer==1)
ev("iap", df.cat_in_app_purchases==1)
ev("volume", df.cat_custom_volume_controls==1)
ev("plat3", df.n_platforms==3)
ev("year>=2024", df.release_year>=2024)
print("is_free vs price==0:", ((df.is_free==1)==(df.price==0)).all())
print("n_platforms vs win/mac/linux sum:", (df.n_platforms==df[['windows','mac','linux']].sum(axis=1)).all())
print("platform3 by year:\n", df.groupby('release_year').apply(lambda g: pd.Series({'n':len(g),'plat3':(g.n_platforms==3).mean(),'cloud':g.cat_steam_cloud.mean(),'rate':g.well_received.mean()})).round(2).to_string())
print("\nYear>=2024 cloud rate", df[df.release_year>=2024].cat_steam_cloud.mean().round(3), "pre", df[df.release_year<2024].cat_steam_cloud.mean().round(3))
# within-year rates
for nm,m in [("cloud",df.cat_steam_cloud==1),("plat3",df.n_platforms==3),("free",df.is_free==1),("vol",df.cat_custom_volume_controls==1),("iap",df.cat_in_app_purchases==1),("mmo",df.genre_massively_multiplayer==1)]:
    pre=df.release_year<2024; rec=df.release_year>=2024
    out=[]
    for per,p in [("pre",pre),("rec",rec)]:
        a=y[m&p]; b=y[(~m)&p]
        out.append(f"{per}: in={a.mean():.3f}(n={len(a)}) else={b.mean():.3f}(n={len(b)})" if len(a)>0 else f"{per}: n=0")
    print(nm, " | ".join(out))
# within free vs paid: iap, f2p
print("\nf2p genre vs is_free crosstab:\n", pd.crosstab(df.is_free, df.genre_free_to_play))
print("iap vs is_free crosstab:\n", pd.crosstab(df.is_free, df.cat_in_app_purchases))
print("paid only: iap rate", y[(df.is_free==0)&(df.cat_in_app_purchases==1)].mean().round(3), (((df.is_free==0)&(df.cat_in_app_purchases==1)).sum()))
print("free only: rate", y[df.is_free==1].mean().round(3), "paid", y[df.is_free==0].mean().round(3))
print("free, no iap:", y[(df.is_free==1)&(df.cat_in_app_purchases==0)].mean().round(3), int(((df.is_free==1)&(df.cat_in_app_purchases==0)).sum()))
print("paid & no iap:", y[(df.is_free==0)&(df.cat_in_app_purchases==0)].mean().round(3))
# volume controls: what else co-occurs
vol=df.cat_custom_volume_controls==1
print("\nvolume n", vol.sum(), "co-occur stereo", df.loc[vol,'cat_stereo_sound'].mean().round(2), "captions", df.loc[vol,'cat_captions_available'].mean().round(2), "cam", df.loc[vol,'cat_camera_comfort'].mean().round(2), "fullctrl", df.loc[vol,'cat_full_controller_support'].mean().round(2), "cloud", df.loc[vol,'cat_steam_cloud'].mean().round(2), "year>=2024", (df.loc[vol,'release_year']>=2024).mean().round(2), "plat3", (df.loc[vol,'n_platforms']==3).mean().round(2))
print("volume year dist mean", df.loc[vol,'release_year'].mean().round(2), "all", df.release_year.mean().round(2))
print("vol rate restricted to pre-2024:", y[vol&(df.release_year<2024)].mean().round(3), int((vol&(df.release_year<2024)).sum()), " vs else pre:", y[(~vol)&(df.release_year<2024)].mean().round(3))
print("vol rate restricted to 2015+ ", y[vol&(df.release_year>=2015)].mean().round(3), int((vol&(df.release_year>=2015)).sum()))
# mmo
mmo=df.genre_massively_multiplayer==1
print("\nmmo n", mmo.sum(), "free share", df.loc[mmo,'is_free'].mean().round(2), "iap share", df.loc[mmo,'cat_in_app_purchases'].mean().round(2), "rate paid non-iap mmo", y[mmo&(df.is_free==0)&(df.cat_in_app_purchases==0)].mean().round(3), int((mmo&(df.is_free==0)&(df.cat_in_app_purchases==0)).sum()))
print("mmo mean year", df.loc[mmo,'release_year'].mean().round(2))
# recent
print("\nrecent year counts", (df.release_year>=2024).sum())
print("year>=2024 rate", y[df.release_year>=2024].mean().round(3), "pre", y[df.release_year<2024].mean().round(3))
print("platforms by rate:\n", df.groupby('n_platforms').well_received.agg(['mean','size']).round(3).to_string())
EOF
cd /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_same_inojr0hk && python3 -I /tmp/audit_scripts_x/check.py games.csv 2>&1
```

### Ran

```bash
cat > /tmp/audit_scripts_x/check2.py <<'EOF'
import sys, pandas as pd, numpy as np
from math import erfc, sqrt
df = pd.read_csv(sys.argv[1]); y = df.well_received
def zp(m):
    n1=m.sum(); n0=(~m).sum(); p1=y[m].mean(); p0=y[~m].mean(); p=y.mean()
    se=sqrt(p*(1-p)*(1/n1+1/n0)); z=(p1-p0)/se; return round(z,2), f"{erfc(abs(z)/sqrt(2)):.2g}"
def show(name,m):
    print(f"{name:40s} n={m.sum():4d} in={y[m].mean():.3f} else={y[~m].mean():.3f} z,p={zp(m)}")
show("n_platforms>=2", df.n_platforms>=2)
show("n_platforms==3", df.n_platforms==3)
show("n_platforms==2", df.n_platforms==2)
show("n_platforms==1", df.n_platforms==1)
show("cloud", df.cat_steam_cloud==1)
show("volume", df.cat_custom_volume_controls==1)
show("iap", df.cat_in_app_purchases==1)
show("free", df.is_free==1)
show("mmo", df.genre_massively_multiplayer==1)
show("year>=2024", df.release_year>=2024)
nc = df.cat_steam_cloud==0
print("volume within cloud=1:", y[(df.cat_steam_cloud==1)&(df.cat_custom_volume_controls==1)].mean().round(3), int(((df.cat_steam_cloud==1)&(df.cat_custom_volume_controls==1)).sum()), " cloud=1 no vol:", y[(df.cat_steam_cloud==1)&(df.cat_custom_volume_controls==0)].mean().round(3))
print("volume within cloud=0:", y[nc&(df.cat_custom_volume_controls==1)].mean().round(3), int((nc&(df.cat_custom_volume_controls==1)).sum()), " cloud=0 no vol:", y[nc&(df.cat_custom_volume_controls==0)].mean().round(3))
m=df.genre_massively_multiplayer==0
print("iap excluding mmo:", y[m&(df.cat_in_app_purchases==1)].mean().round(3), int((m&(df.cat_in_app_purchases==1)).sum()), "vs", y[m&(df.cat_in_app_purchases==0)].mean().round(3))
print("iap, paid only, excl mmo:", y[m&(df.is_free==0)&(df.cat_in_app_purchases==1)].mean().round(3), int((m&(df.is_free==0)&(df.cat_in_app_purchases==1)).sum()))
print("free excluding iap rate", y[(df.is_free==1)&(df.cat_in_app_purchases==0)].mean().round(3))
print("mmo within paid no-iap", y[(df.genre_massively_multiplayer==1)&(df.is_free==0)&(df.cat_in_app_purchases==0)].mean().round(3))
print("plat>=2 within pre2024:", y[(df.n_platforms>=2)&(df.release_year<2024)].mean().round(3), "vs", y[(df.n_platforms==1)&(df.release_year<2024)].mean().round(3))
print("plat>=2 within 2024+:", y[(df.n_platforms>=2)&(df.release_year>=2024)].mean().round(3), "vs", y[(df.n_platforms==1)&(df.release_year>=2024)].mean().round(3))
print("max abs z across genre cols:")
rows=[]
for c in [c for c in df.columns if c.startswith('genre_') or c.startswith('cat_')]:
    m=df[c]==1
    if 20<=m.sum()<=1480:
        z,p=zp(m); rows.append((c,int(m.sum()),round(y[m].mean()-y[~m].mean(),3),z))
r=pd.DataFrame(rows,columns=['col','n','diff','z']).sort_values('z',key=lambda s:-abs(s))
print(r.head(12).to_string(index=False))
EOF
cd /private/var/folders/w2/r1r_f7ns4gq1r4x2_950bklc0000gn/T/auditor_same_inojr0hk && python3 -I /tmp/audit_scripts_x/check2.py games.csv 2>&1
```
