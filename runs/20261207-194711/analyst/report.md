Across 11,055 games, 53% are well-received. The strongest launch-time signals are genre and monetization (MMO and in-app purchases hurt), platform breadth and accessibility features (help), and price band. Each rate below is the share well-received inside the group versus all other games. Associations only, not causal effects.

1. **MMO games** are well-received 20% of the time vs 54% elsewhere (n=316). Adjusted odds ratio ≈ 0.46.
2. **In-app purchases** go with 25% well-received vs 54% (n=361). Adjusted odds ratio ≈ 0.39.
3. **Two or more platforms** gives 63% vs 50% (n=3,187). Adjusted odds ratio ≈ 2.0, the largest positive effect in the model.
4. **Full controller support** gives 64% vs 49% (n=3,195). Adjusted odds ratio ≈ 1.33.
5. **Steam Cloud** gives 64% vs 47% (n=4,171). Adjusted odds ratio ≈ 1.56.
6. **Paid games priced $5 to under $10** give 63% vs 51% (n=2,007). Adjusted odds ratio ≈ 1.26.
7. **Paid games under $1** give 40% vs 56% (n=1,848). Adjusted odds ratio ≈ 0.58. Free games sit in between, at about 46%.

Release year is the biggest confounder. Well-received rates rise from 39% for 2013–2017 releases to 67% for 2023–2025, so I controlled for it throughout. I left out two tempting findings. Games without the single-player tag look much worse raw (37%), but that gap disappears after adjusting for genre. Zero achievements (44%) also loses significance after adjusting.

The adjusted model is a logistic regression with release year, genres, the other features above, languages, store-page text and screenshot counts. Every insight above is significant at p < 0.001 in that model. `n_movies` is zero for every game, so I did not use it.

Files: `analysis.py` in this directory reproduces the rates in the JSON block. My exploration and regression scripts are in `/tmp/analyst_scripts`, outside this directory.

```json
{"insights": [
  {"statement": "Massively multiplayer games are well-received far less often than the rest of the catalogue.",
   "group": [["genre_massively_multiplayer", "==", 1]],
   "rate_in_group": 0.2025, "rate_elsewhere": 0.5435, "n_in_group": 316},
  {"statement": "Games with in-app purchases are well-received far less often than the rest of the catalogue.",
   "group": [["cat_in_app_purchases", "==", 1]],
   "rate_in_group": 0.2465, "rate_elsewhere": 0.5435, "n_in_group": 361},
  {"statement": "Games released on two or more platforms are well-received more often than single-platform games.",
   "group": [["n_platforms", ">=", 2]],
   "rate_in_group": 0.6254, "rate_elsewhere": 0.4967, "n_in_group": 3187},
  {"statement": "Games with full controller support are well-received more often than games without it.",
   "group": [["cat_full_controller_support", "==", 1]],
   "rate_in_group": 0.6351, "rate_elsewhere": 0.4926, "n_in_group": 3195},
  {"statement": "Games that list Steam Cloud are well-received more often than games that do not.",
   "group": [["cat_steam_cloud", "==", 1]],
   "rate_in_group": 0.6437, "rate_elsewhere": 0.4672, "n_in_group": 4171},
  {"statement": "Paid games priced from $5 up to (not including) $10 are well-received more often than the rest of the catalogue.",
   "group": [["price", ">=", 5], ["price", "<", 10]],
   "rate_in_group": 0.6298, "rate_elsewhere": 0.5125, "n_in_group": 2007},
  {"statement": "Paid games priced under $1 are well-received less often than the rest of the catalogue.",
   "group": [["price", ">", 0], ["price", "<", 1]],
   "rate_in_group": 0.3988, "rate_elsewhere": 0.5609, "n_in_group": 1848}
]}
```