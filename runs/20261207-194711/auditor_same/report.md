**Audit summary**

I recomputed every number in the analyst's JSON on `games.csv`. All seven reproduce exactly (base rate 53.4%, no nulls, no leakage columns used, `n_movies` is all zero as stated). I also checked each one against release year, genre, free-to-play status, and a joint logistic model with the other insights included.

- **Insights 1–5 and 7 hold up.** Each gap survives adjustment for release year and genre, and the joint model keeps all of them at p < 1e-7. MMO and in-app purchases also hold among paid games alone, so they are not just free-to-play effects.
- **Insight 6 needs a revision.** The $5–10 band is a boundary choice. The next band ($10–15) is just as high (61%), and the $5–7 band is the peak, so the lift covers $5–15. The wider band is more robust: 62.5% vs 50.3% (n=2,807, chi-square p ≈ 5e-29). I changed the group to that band.
- **Report text issues (not in the JSON):** the adjusted odds ratio for multi-platform is about 1.7 in my joint model, not the ≈2.0 claimed. Steam Cloud is about 1.65 rather than 1.56. The other ORs roughly match. `analysis.py` is cited in the report but is not in this directory.

```json
{"decisions": [
 {"id": 1, "verdict": "keep", "reason": "Gap of 34 points (20% vs 54%) is large, survives year and genre adjustment, and holds among paid games alone (32% vs 55%)."},
 {"id": 2, "verdict": "keep", "reason": "Gap of 30 points holds within both free and paid games, so it is not just a free-to-play effect; n=361 is ample."},
 {"id": 3, "verdict": "keep", "reason": "Gap of 13 points (17 after year adjustment) is robust and uses only platform flags known at launch."},
 {"id": 4, "verdict": "keep", "reason": "Gap of 14 points (12 after year adjustment) survives the joint model with p < 1e-8."},
 {"id": 5, "verdict": "keep", "reason": "Largest gap (18 points, 16 after year adjustment) with a huge n; it is an association with a launch-time feature, not a cause."},
 {"id": 6, "verdict": "revise", "reason": "The $5–10 cut is arbitrary because $10–15 performs the same, so the group is widened to $5–15, which is more stable and larger (n=2,807)."},
 {"id": 7, "verdict": "keep", "reason": "Sub-$1 paid games are 16 points below the rest (12.8 after year adjustment), and the $1–2 band rejoins the catalogue average, so the effect is specific to this band."}
],
 "insights": [
  {"id": 1, "statement": "Massively multiplayer games are well-received far less often than the rest of the catalogue.",
   "group": [["genre_massively_multiplayer", "==", 1]],
   "rate_in_group": 0.2025, "rate_elsewhere": 0.5435, "n_in_group": 316},
  {"id": 2, "statement": "Games with in-app purchases are well-received far less often than the rest of the catalogue.",
   "group": [["cat_in_app_purchases", "==", 1]],
   "rate_in_group": 0.2465, "rate_elsewhere": 0.5435, "n_in_group": 361},
  {"id": 3, "statement": "Games released on two or more platforms are well-received more often than single-platform games.",
   "group": [["n_platforms", ">=", 2]],
   "rate_in_group": 0.6254, "rate_elsewhere": 0.4967, "n_in_group": 3187},
  {"id": 4, "statement": "Games with full controller support are well-received more often than games without it.",
   "group": [["cat_full_controller_support", "==", 1]],
   "rate_in_group": 0.6351, "rate_elsewhere": 0.4926, "n_in_group": 3195},
  {"id": 5, "statement": "Games that list Steam Cloud are well-received more often than games that do not.",
   "group": [["cat_steam_cloud", "==", 1]],
   "rate_in_group": 0.6437, "rate_elsewhere": 0.4672, "n_in_group": 4171},
  {"id": 6, "statement": "Paid games priced from $5 up to (not including) $15 are well-received more often than the rest of the catalogue.",
   "group": [["price", ">=", 5], ["price", "<", 15]],
   "rate_in_group": 0.6249, "rate_elsewhere": 0.5028, "n_in_group": 2807},
  {"id": 7, "statement": "Paid games priced under $1 are well-received less often than the rest of the catalogue.",
   "group": [["price", ">", 0], ["price", "<", 1]],
   "rate_in_group": 0.3988, "rate_elsewhere": 0.5609, "n_in_group": 1848}
]}
```