### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_tijseylo" && ls -la && wc -l games.csv && head -c 1500 games.csv
```

### Ran

```bash
python -c "import pandas, sys; print(pandas.__version__, sys.version)" 2>&1; python -c "import sklearn" 2>&1 | tail -1
```

### Ran

```bash
mkdir -p "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_scripts" && cat > "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_scripts/explore.py" <<'EOF'
import sys, pandas as pd, numpy as np
df = pd.read_csv(sys.argv[1])
print("rows", len(df), "base rate", round(df.well_received.mean(),4))
print(df.describe().T[["mean","50%","max"]].round(2).to_string())
EXCL = {"app_id","name","n_reviews","positive_ratio","well_received","store_followers"}
feats = [c for c in df.columns if c not in EXCL]
base = df.well_received.mean()
rows=[]
for c in feats:
    s = df[c]
    if s.nunique() <= 2:
        for v in sorted(s.unique()):
            m = s==v
            n=m.sum()
            if 30<=n<=len(df)-30:
                rows.append((c,"==",v,n,df.well_received[m].mean(),df.well_received[~m].mean()))
    else:
        for q in [0.25,0.5,0.75]:
            t = s.quantile(q)
            for op in ["<=",">"]:
                m = (s<=t) if op=="<=" else (s>t)
                n=m.sum()
                if 30<=n<=len(df)-30 and s[m].nunique()>1:
                    rows.append((c,op,t,n,df.well_received[m].mean(),df.well_received[~m].mean()))
r = pd.DataFrame(rows, columns=["col","op","val","n","rate_in","rate_out"])
r["diff"]=r.rate_in-r.rate_out
pd.set_option("display.width",200)
print(r.reindex(r["diff"].abs().sort_values(ascending=False).index).head(45).round(3).to_string())
EOF
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_tijseylo" && python -I "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_scripts/explore.py" games.csv
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_tijseylo" && python "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_scripts/explore.py" games.csv
```

### Ran

```bash
cat > "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_scripts/check.py" <<'EOF'
import sys, pandas as pd
df = pd.read_csv(sys.argv[1])
y = df.well_received
def show(name, m):
    print(f"{name:70s} n={m.sum():5d} in={y[m].mean():.3f} out={y[~m].mean():.3f}")
show("single_player==0", df.cat_single_player==0)
show("in_app_purchases==1", df.cat_in_app_purchases==1)
show("massively_multiplayer==1", df.genre_massively_multiplayer==1)
show("early_access==1", df.genre_early_access==1)
show("full_controller_support==1", df.cat_full_controller_support==1)
show("steam_cloud==1", df.cat_steam_cloud==1)
show("achievements==0", df.achievements==0)
show("achievements>=20", df.achievements>=20)
show("achievements>0 & <=20", (df.achievements>0)&(df.achievements<=20))
show("price in (0,2.99]", (df.price>0)&(df.price<=2.99))
show("price>=5", df.price>=5)
show("price==0 (is_free)", df.is_free==1)
show("release_year>=2021", df.release_year>=2021)
show("release_year<=2017", df.release_year<=2017)
show("n_platforms==1", df.n_platforms==1)
show("n_platforms==3", df.n_platforms==3)
show("windows-only(n_platforms==1)", df.n_platforms==1)
show("indie==1", df.genre_indie==1)
show("steam_deck_verified==1", df.steam_deck_verified==1)
show("strategy==1", df.genre_strategy==1)
show("simulation==1", df.genre_simulation==1)
show("n_screenshots>=8", df.n_screenshots>=8)
show("n_movies>=1", df.n_movies>=1)
show("n_languages>=5", df.n_languages>=5)
show("about_word_count>=198", df.about_word_count>=198)
show("has_website==0", df.has_website==0)
show("self_published==0", df.self_published==0)
print()
print(df.groupby("release_year").well_received.agg(["mean","size"]).round(3).T.to_string())
print()
# combos
show("single_player & steam_cloud", (df.cat_single_player==1)&(df.cat_steam_cloud==1))
show("single_player & full_ctrl", (df.cat_single_player==1)&(df.cat_full_controller_support==1))
show("not MMO & not IAP & single_player", (df.genre_massively_multiplayer==0)&(df.cat_in_app_purchases==0)&(df.cat_single_player==1))
show("steam_cloud & full_ctrl", (df.cat_steam_cloud==1)&(df.cat_full_controller_support==1))
show("steam_cloud & full_ctrl & single", (df.cat_steam_cloud==1)&(df.cat_full_controller_support==1)&(df.cat_single_player==1))
show("no cloud & no ctrl", (df.cat_steam_cloud==0)&(df.cat_full_controller_support==0))
show("early_access & price<=2.99", (df.genre_early_access==1)&(df.price<=2.99))
show("steam_cloud & ach>0", (df.cat_steam_cloud==1)&(df.achievements>0))
show("ach>0 & single", (df.achievements>0)&(df.cat_single_player==1))
show("price>2.99 & single", (df.price>2.99)&(df.cat_single_player==1))
EOF
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_tijseylo" && python "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_scripts/check.py" games.csv
```

### Ran

```bash
cat > "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_scripts/final.py" <<'EOF'
import sys, json, pandas as pd
df = pd.read_csv(sys.argv[1])
OPS = {"==":lambda s,v:s==v, "!=":lambda s,v:s!=v, "<":lambda s,v:s<v, "<=":lambda s,v:s<=v, ">":lambda s,v:s>v, ">=":lambda s,v:s>=v}
groups = {
 "massively_multiplayer": [["genre_massively_multiplayer","==",1]],
 "not_single_player": [["cat_single_player","==",0]],
 "in_app_purchases": [["cat_in_app_purchases","==",1]],
 "early_access": [["genre_early_access","==",1]],
 "cloud_and_controller": [["cat_steam_cloud","==",1],["cat_full_controller_support","==",1]],
 "achievements_20plus": [["achievements",">=",20]],
}
out=[]
y=df.well_received
for k,g in groups.items():
    m = pd.Series(True,index=df.index)
    for c,op,v in g: m &= OPS[op](df[c],v)
    out.append({"key":k,"group":g,"rate_in_group":round(float(y[m].mean()),4),"rate_elsewhere":round(float(y[~m].mean()),4),"n_in_group":int(m.sum())})
print(json.dumps(out,indent=1))
EOF
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_tijseylo" && python "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_scripts/final.py" games.csv
```

### Ran

```bash
cd "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_tijseylo" && cp "C:/Users/SUNNYC~1/AppData/Local/Temp/analyst_scripts/final.py" ./insight_rates.py && python insight_rates.py games.csv > insight_rates.json && python -c "import json;print(len(json.load(open('insight_rates.json'))))"
```
