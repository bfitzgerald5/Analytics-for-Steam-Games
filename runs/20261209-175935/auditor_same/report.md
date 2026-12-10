Audit of `analyst_report.md` against `games.csv` (11,055 rows; the outcome matches `positive_ratio >= 0.8` in every row). Most of the claims hold up on the raw numbers. Several fail once release year or platform count is taken into account.

- **Kept:** the multiplayer and in-app-purchase gaps. Both survive within free-to-play and non-free-to-play games, and in a logistic model with release year, platform count and price.
- **Revised:** Steam Cloud, custom volume controls and the $5–$10 price band all come from the 2020+ catalog. Before 2020 the gaps are small or absent (volume controls: 58% vs 53%, n=88, p=0.39; price band: 53% vs 53%). The "holds in both bands" claim is wrong, so I restricted those groups to 2020+. That restriction was chosen after seeing the era split, so treat those figures as post hoc.
- **Revised:** Linux is almost entirely multi-platform games. Its coefficient is about zero once platform count is controlled, so I moved the insight to `n_platforms >= 2`.
- **Revised:** the release-year insight is descriptive only. Older games have accumulated more reviews at scrape time, so the "older benchmarks may mislead" conclusion is speculation.

Caveats:
- `price` is the price at scrape time, not at launch, so the price insight carries some risk.
- The 2020+ rates are compared with other 2020+ games, not with all games; that is why `rate_elsewhere` differs from the all-games figure for those insights.

```json
{"decisions": [
 {"id": 1, "verdict": "keep", "reason": "Gap is large (20% vs 54%, p<1e-30) and persists among non-free-to-play games (25% vs 55%)."},
 {"id": 2, "verdict": "keep", "reason": "Gap is large (25% vs 54%, p<1e-28) and holds within free-to-play (22% vs 53%) and non-free-to-play games (29% vs 54%)."},
 {"id": 3, "verdict": "revise", "reason": "The gap is confined to 2020+ games (79% vs 61%); the 2006–2019 gap is 5 points on n=88 and not significant, so the claim that it holds in both bands is false."},
 {"id": 4, "verdict": "revise", "reason": "Steam Cloud's gap is concentrated in 2020+ games (71% vs 57%), while 2006–2019 shows only a 3-point difference, so the group is restricted to 2020+."},
 {"id": 5, "verdict": "revise", "reason": "Linux availability is almost entirely multi-platform games, and its effect drops to zero once platform count is controlled, so the group becomes two or more platforms."},
 {"id": 6, "verdict": "revise", "reason": "The $5–$10 gap is real only for 2020+ games (69% vs 61%) and absent earlier (53% vs 53%), and the band was picked from many price cut-points, so it is restricted to 2020+."},
 {"id": 7, "verdict": "revise", "reason": "The 62% vs 43% gap is real and descriptive, but it is a catalog-wide trend and a confounder for other insights, so the speculative 'older benchmarks' conclusion is removed."}
 ],
 "insights": [
  {"id": 1, "statement": "Massively multiplayer games are well-received 20% of the time, versus 54% of other games.",
   "group": [["genre_massively_multiplayer", "==", 1]],
   "rate_in_group": 0.203, "rate_elsewhere": 0.544, "n_in_group": 316},
  {"id": 2, "statement": "Games that list in-app purchases are well-received 25% of the time, versus 54% of other games.",
   "group": [["cat_in_app_purchases", "==", 1]],
   "rate_in_group": 0.247, "rate_elsewhere": 0.543, "n_in_group": 361},
  {"id": 3, "statement": "Among games released in 2020 or later, those with custom volume controls are well-received 79% of the time, versus 61% of other 2020+ games.",
   "group": [["cat_custom_volume_controls", "==", 1], ["release_year", ">=", 2020]],
   "rate_in_group": 0.790, "rate_elsewhere": 0.615, "n_in_group": 276},
  {"id": 4, "statement": "Among games released in 2020 or later, those that support Steam Cloud are well-received 71% of the time, versus 57% of other 2020+ games.",
   "group": [["cat_steam_cloud", "==", 1], ["release_year", ">=", 2020]],
   "rate_in_group": 0.706, "rate_elsewhere": 0.567, "n_in_group": 2421},
  {"id": 5, "statement": "Games on two or more platforms are well-received 63% of the time, versus 50% of single-platform games; Linux adds nothing once platform count is controlled.",
   "group": [["n_platforms", ">=", 2]],
   "rate_in_group": 0.625, "rate_elsewhere": 0.497, "n_in_group": 3187},
  {"id": 6, "statement": "Among games released in 2020 or later, games priced from $5 to $10 are well-received 69% of the time, versus 61% of other 2020+ games.",
   "group": [["price", ">=", 5], ["price", "<=", 10], ["release_year", ">=", 2020]],
   "rate_in_group": 0.686, "rate_elsewhere": 0.606, "n_in_group": 1285},
  {"id": 7, "statement": "Games released in 2020 or later are well-received 62% of the time, versus 43% of earlier games; this is a catalog-wide trend and a confounder for other insights, not a launch lever.",
   "group": [["release_year", ">=", 2020]],
   "rate_in_group": 0.624, "rate_elsewhere": 0.430, "n_in_group": 5935}
]}
```