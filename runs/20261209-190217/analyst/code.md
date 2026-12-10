### Ran

```bash
cat data_dictionary.md; echo ---; wc -l games.csv; head -3 games.csv; python3 -c "import pandas, numpy; print(pandas.__version__)"
```

### Ran

```bash
mkdir -p ./analysis && cat > ./analysis/explore.py <<'EOF'
import pandas as pd, numpy as np
df = pd.read_csv("games.csv")
print(df.shape, "base rate", df.well_received.mean().round(3))
print(df.describe().T[["mean","min","max"]].round(2).to_string())
pred = [c for c in df.columns if c not in ("app_id","name","n_reviews","positive_ratio","well_received")]
base = df.well_received.mean()
rows=[]
for c in pred:
    if df[c].nunique()<=2:
        for v in [0,1]:
            m = df[c]==v
            if 20<=m.sum()<=len(df)-20:
                rows.append((c,"==",v,m.sum(),df.loc[m,"well_received"].mean(),df.loc[~m,"well_received"].mean()))
    else:
        for q in [0.25,0.5,0.75]:
            t=df[c].quantile(q)
            for op in ["<=",">"]:
                m = df[c]<=t if op=="<=" else df[c]>t
                if 20<=m.sum()<=len(df)-20:
                    rows.append((c,op,t,m.sum(),df.loc[m,"well_received"].mean(),df.loc[~m,"well_received"].mean()))
r=pd.DataFrame(rows,columns=["col","op","val","n","rate_in","rate_out"])
r["lift"]=r.rate_in-r.rate_out
print(r.reindex(r.lift.abs().sort_values(ascending=False).index).head(40).round(3).to_string())
EOF
python3 -I ./analysis/explore.py
```

### Ran

```bash
cat > ./analysis/probe.py <<'EOF'
import pandas as pd
df = pd.read_csv("games.csv")
y="well_received"
def show(name,m):
    print(f"{name:60s} n={m.sum():5d} in={df.loc[m,y].mean():.3f} out={df.loc[~m,y].mean():.3f}")
show("is_free==1", df.is_free==1)
show("price==0 non-free?", (df.price==0)&(df.is_free==0))
show("price in (0,5]", (df.price>0)&(df.price<=5))
show("price>20", df.price>20)
show("price>20 & genre_indie", (df.price>20)&(df.genre_indie==1))
show("genre_indie==1", df.genre_indie==1)
show("genre_indie==0", df.genre_indie==0)
show("self_published==1", df.self_published==1)
show("self_published==0", df.self_published==0)
show("cat_steam_achievements==1", df.cat_steam_achievements==1)
show("cat_steam_achievements==0", df.cat_steam_achievements==0)
show("cat_single_player==0", df.cat_single_player==0)
show("n_screenshots>=8", df.n_screenshots>=8)
show("n_screenshots<4", df.n_screenshots<4)
show("about_word_count>=300", df.about_word_count>=300)
show("about_word_count<100", df.about_word_count<100)
show("n_languages>=5", df.n_languages>=5)
show("n_languages<=1", df.n_languages<=1)
show("achievements==0", df.achievements==0)
show("achievements>=20", df.achievements>=20)
show("has_website==1", df.has_website==1)
show("has_website==0", df.has_website==0)
show("release_year>=2021", df.release_year>=2021)
show("release_year<=2016", df.release_year<=2016)
show("mac==1", df.mac==1)
show("linux==1", df.linux==1)
show("n_platforms==3", df.n_platforms==3)
show("required_age>0", df.required_age>0)
show("genre_early_access==1", df.genre_early_access==1)
show("genre_free_to_play==1", df.genre_free_to_play==1)
show("genre_mmo==1", df.genre_massively_multiplayer==1)
show("cat_multi_player==1", df.cat_multi_player==1)
show("cat_online_pvp==1", df.cat_online_pvp==1)
show("cat_steam_trading_cards==1", df.cat_steam_trading_cards==1)
show("cat_steam_cloud==1", df.cat_steam_cloud==1)
show("cat_full_controller_support==1", df.cat_full_controller_support==1)
show("release_month in 11,12", df.release_month.isin([11,12]))
show("release_dow==5 (Sat)", df.release_dow==5)
show("release_dow in 0-4", df.release_dow.isin([0,1,2,3,4]))
print(df.groupby("release_month")[y].agg(["mean","size"]).round(3).T.to_string())
print(df.groupby("release_dow")[y].agg(["mean","size"]).round(3).T.to_string())
print(df.groupby(pd.qcut(df.about_word_count,5,duplicates="drop"))[y].agg(["mean","size"]).round(3).to_string())
print(df.groupby(pd.qcut(df.n_screenshots,5,duplicates="drop"))[y].agg(["mean","size"]).round(3).to_string())
print(df.groupby(pd.qcut(df.price,5,duplicates="drop"))[y].agg(["mean","size"]).round(3).to_string())
print(df.groupby("release_year")[y].agg(["mean","size"]).round(3).T.to_string())
EOF
python3 -I ./analysis/probe.py
```

### Ran

```bash
cat > ./analysis/final_check.py <<'EOF'
import pandas as pd
df = pd.read_csv("games.csv")
ops={"==":lambda s,v:s==v,">":lambda s,v:s>v,"<=":lambda s,v:s<=v,">=":lambda s,v:s>=v}
G={
 "price_band":[["price",">",3.99],["price","<=",8.49]],
 "is_free":[["is_free","==",1]],
 "steam_cloud":[["cat_steam_cloud","==",1]],
 "no_achievements":[["achievements","==",0]],
 "release_2021plus":[["release_year",">=",2021]],
 "mmo":[["genre_massively_multiplayer","==",1]],
 "three_platforms":[["n_platforms","==",3]],
}
y="well_received"
for k,conds in G.items():
    m=pd.Series(True,index=df.index)
    for c,o,v in conds: m&=ops[o](df[c],v)
    print(k, int(m.sum()), round(df.loc[m,y].mean(),4), round(df.loc[~m,y].mean(),4))
EOF
python3 -I ./analysis/final_check.py
```
