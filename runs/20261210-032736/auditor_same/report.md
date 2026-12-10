Audit of the seven insights, recomputed on `games.csv` (1,500 games, 53.1% well received). Five hold up; two are dropped because they use a column that is not known at launch.

- **Massively multiplayer (1):** Holds. 8.3% vs 54.6% (n=48, z≈−6.3). The gap is in both eras, and it persists without in-app purchases (12% vs 54%).
- **In-app purchases (2):** Holds, but overlaps with multiplayer. Outside multiplayer it is still 29% vs 54% (n=31), and the gap holds in both eras. The n is small.
- **Early access (3):** Holds. 33.9% vs 54.8% (n=121). The gap holds in both eras (17% vs 44% pre-2020, 45% vs 65% for 2020+).
- **Steam Deck verified (4):** Dropped. The dictionary says `steam_deck_verified` is a status at collection time, and Valve assigns it after release. That is the same kind of post-launch information the analyst correctly excluded for `store_followers`. Well-received games are also more likely to get verified, so the link may run backwards.
- **Steam Cloud + full controller (5):** Holds, with the group kept as stated. 71.5% vs 49.4% (n=253), and the gap holds in both eras. Each feature alone also shows a gap (Cloud alone is 65.5% vs 45.5%, n=571), so the "both" group is a narrower cut of a broader pattern. The signal may reflect polish or budget rather than these features themselves.
- **Achievements 30–100 (6):** Holds, with a caveat. 65.3% vs 49.8% (n=323, z≈5.0), and the gap holds in both eras. The bin edges were picked after looking at the data, so the "sweet spot" framing is somewhat optimistic. Zero-achievement games are 44.1%, as stated.
- **Price $4.99–$9.99 (7):** Dropped. The dictionary says `price` is the price at scrape time, not at launch, so it cannot support a launch-time claim. The bin was also the best-looking of several price bins, and within 2020+ the gap shrinks to about 8 points (69% vs 61%).

Note: the report's claim that the sub-$1 price effect "vanishes within eras" is wrong. Games under $1 are low-rated in both eras (25% pre-2020 vs 46%; 52% for 2020+ vs 65%). It was correctly not used as an insight.

```json
{"decisions": [
 {"id": 1, "verdict": "keep", "reason": "Recomputed 8.3% vs 54.6% (n=48); the gap holds in both eras and without in-app purchases."},
 {"id": 2, "verdict": "keep", "reason": "Recomputed 19.6% vs 54.2% (n=46); it overlaps with multiplayer but still shows a gap outside it (29% vs 54%, n=31)."},
 {"id": 3, "verdict": "keep", "reason": "Recomputed 33.9% vs 54.8% (n=121); the gap holds in both eras and outside multiplayer."},
 {"id": 4, "verdict": "drop", "reason": "Steam Deck verification is a post-release status at collection time, not known at launch, and may be a consequence of being well received."},
 {"id": 5, "verdict": "keep", "reason": "Recomputed 71.5% vs 49.4% (n=253); the gap holds in both eras, though each feature alone shows a similar gap, so the signal may be broader polish."},
 {"id": 6, "verdict": "keep", "reason": "Recomputed 65.3% vs 49.8% (n=323, z≈5), holding in both eras; the bin was chosen post hoc, so the sweet-spot framing is optimistic."},
 {"id": 7, "verdict": "drop", "reason": "The dictionary says price is the scrape-time price, not launch price, and the bin was picked from several price bins; the era-adjusted gap shrinks to about 8 points."}
],
 "insights": [
  {"id": 1, "statement": "Massively multiplayer games are almost never well received: 8% of them reach 80% positive, versus 55% of other games.",
   "group": [["genre_massively_multiplayer", "==", 1]],
   "rate_in_group": 0.083, "rate_elsewhere": 0.546, "n_in_group": 48},
  {"id": 2, "statement": "Games that sell in-app purchases are well received only 20% of the time, versus 54% of other games.",
   "group": [["cat_in_app_purchases", "==", 1]],
   "rate_in_group": 0.196, "rate_elsewhere": 0.542, "n_in_group": 46},
  {"id": 3, "statement": "Early-access games are well received 34% of the time, versus 55% of other games, and the gap holds in both pre-2020 and 2020+ releases.",
   "group": [["genre_early_access", "==", 1]],
   "rate_in_group": 0.339, "rate_elsewhere": 0.548, "n_in_group": 121},
  {"id": 5, "statement": "Games that support both Steam Cloud and full controller support are well received 72% of the time, versus 49% of other games.",
   "group": [["cat_steam_cloud", "==", 1], ["cat_full_controller_support", "==", 1]],
   "rate_in_group": 0.715, "rate_elsewhere": 0.494, "n_in_group": 253},
  {"id": 6, "statement": "Games with 30 to 100 Steam achievements are well received 65% of the time, versus 50% of other games; games with zero achievements are at 44%.",
   "group": [["achievements", ">=", 30], ["achievements", "<=", 100]],
   "rate_in_group": 0.653, "rate_elsewhere": 0.498, "n_in_group": 323}
 ]}
```