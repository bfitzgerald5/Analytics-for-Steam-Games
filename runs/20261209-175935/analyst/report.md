The data is clean: 11,055 games, no missing values, and `well_received` matches `positive_ratio >= 0.8` in every row. The base rate is 53.4%. I excluded `n_reviews` and `positive_ratio` as outcome-related, and `n_movies` because it is zero for every game. I screened about 150 single conditions and kept the largest effects that hold up under checks. Everything below is an association, not a causal effect.

1. **Massively multiplayer games are rarely well-received.** Only 20% qualify, against 54% of other games. The gap also holds outside free-to-play titles (25% vs 54%).
2. **Games with in-app purchases are rarely well-received.** Only 25% qualify, against 54% of other games. Within free-to-play games the gap is wider: 22% with purchases vs 53% without.
3. **Custom volume controls go with strong reception.** 74% of games with the feature are well-received, against 53% of others. The result holds in both release-year bands.
4. **Steam Cloud support is common in well-received games.** 64% of games with it qualify, against 47% without. The gap holds in both release-year bands.
5. **Linux availability is associated with better reception.** 63% of Linux games qualify, against 52% of others. Linux support is almost identical to having two or more platforms (1,872 of 1,873 Linux games have 2+ platforms).
6. **A $5–$10 price point is associated with better reception.** 63% of games in this range qualify, against 51% of others. The gap holds in both release-year bands.
7. **Recent releases score much higher, so older benchmarks may mislead.** 62% of games released 2020 or later are well-received, against 43% of earlier games. This is a catalog-wide trend, not something the studio controls.

```json
{"insights": [
  {"statement": "Massively multiplayer games are well-received only 20% of the time, versus 54% of other games.",
   "group": [["genre_massively_multiplayer", "==", 1]],
   "rate_in_group": 0.203, "rate_elsewhere": 0.544, "n_in_group": 316},
  {"statement": "Games that list in-app purchases are well-received only 25% of the time, versus 54% of other games.",
   "group": [["cat_in_app_purchases", "==", 1]],
   "rate_in_group": 0.247, "rate_elsewhere": 0.543, "n_in_group": 361},
  {"statement": "Games with custom volume controls are well-received 74% of the time, versus 53% of other games.",
   "group": [["cat_custom_volume_controls", "==", 1]],
   "rate_in_group": 0.739, "rate_elsewhere": 0.527, "n_in_group": 364},
  {"statement": "Games that support Steam Cloud are well-received 64% of the time, versus 47% of games without it.",
   "group": [["cat_steam_cloud", "==", 1]],
   "rate_in_group": 0.644, "rate_elsewhere": 0.467, "n_in_group": 4171},
  {"statement": "Games available on Linux are well-received 63% of the time, versus 52% of games not on Linux.",
   "group": [["linux", "==", 1]],
   "rate_in_group": 0.628, "rate_elsewhere": 0.515, "n_in_group": 1873},
  {"statement": "Games priced from $5 to $10 inclusive are well-received 63% of the time, versus 51% of games at other prices.",
   "group": [["price", ">=", 5], ["price", "<=", 10]],
   "rate_in_group": 0.630, "rate_elsewhere": 0.512, "n_in_group": 2009},
  {"statement": "Games released in 2020 or later are well-received 62% of the time, versus 43% of games released earlier, so older benchmarks may understate current reception.",
   "group": [["release_year", ">=", 2020]],
   "rate_in_group": 0.624, "rate_elsewhere": 0.430, "n_in_group": 5935}
]}
```