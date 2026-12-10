Audit of the seven insights, recomputed on `games.csv` (1,500 games, 54% well-received). I checked each gap with a two-proportion z-test, used ~150 splits as a rough multiple-comparison bar (p ≈ 0.0003), and checked whether each gap holds within launch-year periods and within the free/paid and Steam Cloud strata.

- **1 (Steam Cloud): keep.** The gap is large (z ≈ 6.8) and holds within both pre-2024 and 2024+ releases.
- **2 (free games): keep.** Free games are 43% vs 56% (z ≈ -3.2). The gap persists among non-IAP games (46% vs 56% for paid non-IAP), so it isn't only in-app purchases. It is borderline after correcting for the number of splits.
- **3 (MMO): keep.** The gap is the largest and survives the correction (z ≈ -4.6). It also appears among paid, non-IAP MMOs (22%, n=18), but that subgroup is small.
- **4 (in-app purchases): keep.** The gap holds excluding MMOs (32% vs 55%) and among paid games (29%, n=14). It's borderline after correction, and n=46 is small.
- **5 (volume controls): drop.** The gap is 75% vs 53% (n=51), but 82% of these games also have Steam Cloud. Within Steam Cloud games the gap shrinks to about 9 points (74% vs 65%). It also doesn't survive the multiple-comparison bar (z ≈ 3.0). The "cheap signal of quality" framing isn't supported.
- **6 (three platforms): revise.** The real split is one platform vs two or more. Games on two or three platforms are well-received 64% of the time (n=419) vs 50% for single-platform games (z ≈ 4.7). Two platforms (66%) actually does better than three (61%), so "all three" is the wrong group. The effect holds within both year periods.
- **7 (2024+ releases): keep.** The gap is clear (z ≈ 5.0), and the rise is a trend from about 2019 onward. It's context, not a lever, as the analyst said.

Caveats: all associations, not causes. Insight 4 and the free-game gap are borderline after correcting for the ~150 splits. The analysis is not a causal estimate.

```json
{"decisions": [
 {"id": 1, "verdict": "keep", "reason": "Large gap (65% vs 47%, z≈6.8) that holds within both pre-2024 and 2024+ releases."},
 {"id": 2, "verdict": "keep", "reason": "Free games underperform (43% vs 56%) and the gap persists among non-IAP games, though it is borderline after correcting for the number of splits."},
 {"id": 3, "verdict": "keep", "reason": "A 35-point gap (20% vs 55%) that survives the multiple-comparison bar, though n=45 keeps the interval wide."},
 {"id": 4, "verdict": "keep", "reason": "The gap (30% vs 55%) holds excluding MMOs and among paid games, but n=46 and the result is borderline after correction."},
 {"id": 5, "verdict": "drop", "reason": "Mostly a Steam Cloud effect (82% of these games also have Steam Cloud; the gap shrinks to ~9 points within Steam Cloud games) and it doesn't survive the multiple-comparison bar at n=51."},
 {"id": 6, "verdict": "revise", "reason": "The signal is 'on two or more platforms' (64% vs 50%); three platforms (61%) does no better than two (66%), so the group should be n_platforms >= 2."},
 {"id": 7, "verdict": "keep", "reason": "The gap (69% vs 51%, z≈5.0) is real and launch-known, but it is a market trend and not a lever."}
 ],
 "insights": [
  {"id": 1, "statement": "Games that list Steam Cloud support are well-received 65% of the time, versus 47% for other games.",
   "group": [["cat_steam_cloud", "==", 1]],
   "rate_in_group": 0.654, "rate_elsewhere": 0.473, "n_in_group": 546},
  {"id": 2, "statement": "Free games (price 0) are well-received 43% of the time, versus 56% for paid games.",
   "group": [["is_free", "==", 1]],
   "rate_in_group": 0.433, "rate_elsewhere": 0.555, "n_in_group": 203},
  {"id": 3, "statement": "Massively multiplayer games are well-received only 20% of the time, versus 55% for other games.",
   "group": [["genre_massively_multiplayer", "==", 1]],
   "rate_in_group": 0.200, "rate_elsewhere": 0.549, "n_in_group": 45},
  {"id": 4, "statement": "Games with in-app purchases are well-received 30% of the time, versus 55% for other games.",
   "group": [["cat_in_app_purchases", "==", 1]],
   "rate_in_group": 0.304, "rate_elsewhere": 0.546, "n_in_group": 46},
  {"id": 6, "statement": "Games on two or more platforms (Windows, Mac, Linux) are well-received 64% of the time, versus 50% for single-platform games.",
   "group": [["n_platforms", ">=", 2]],
   "rate_in_group": 0.635, "rate_elsewhere": 0.501, "n_in_group": 419},
  {"id": 7, "statement": "Games released in 2024 or later are well-received 69% of the time, versus 51% for earlier releases.",
   "group": [["release_year", ">=", 2024]],
   "rate_in_group": 0.692, "rate_elsewhere": 0.512, "n_in_group": 224}
]}
```