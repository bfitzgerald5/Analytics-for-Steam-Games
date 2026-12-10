I analyzed 1,500 games (53.9% well-received overall) using only launch-time columns. I excluded `n_reviews`, `positive_ratio`, and `well_received` as predictors. These are associations, not causal effects. Scripts are in `./analysis/`.

1. **Priced between $3.99 and $8.49, games are well-received more often than games priced outside that band.** Well-received rate is 63.8% in this band (298 games) versus 51.4% elsewhere.
2. **Free-to-play-priced games (`is_free == 1`) are well-received less often than paid games.** Rate is 43.4% for free games (203) versus 55.5% for the rest.
3. **Games with Steam Cloud enabled are well-received more often.** Rate is 65.4% with the category (546 games) versus 47.3% without.
4. **Games with no Steam achievements are well-received less often than games with achievements.** Rate is 45.4% with zero achievements (476 games) versus 57.8% for the rest.
5. **Games released in 2021 or later are well-received more often than earlier releases.** Rate is 65.6% (668 games) versus 44.5% for 2007–2020. This may partly reflect how the review data was collected, so treat it as a sample-period effect.
6. **Massively multiplayer games are well-received much less often.** Rate is 20.0% (45 games) versus 54.9% for the rest. The group is small, so the estimate is noisy.

Data notes: `n_movies` is zero for every game and `windows` is 1 for every game, so neither can separate outcomes. The dictionary's title names `explore.csv`, but the file is `games.csv`; I used the file provided.

```json
{"insights": [
  {"statement": "Games priced above $3.99 up to $8.49 are well-received more often than games priced outside that band.",
   "group": [["price", ">", 3.99], ["price", "<=", 8.49]],
   "rate_in_group": 0.6376, "rate_elsewhere": 0.5141, "n_in_group": 298},
  {"statement": "Free-to-play-priced games (is_free = 1) are well-received less often than paid games.",
   "group": [["is_free", "==", 1]],
   "rate_in_group": 0.4335, "rate_elsewhere": 0.5551, "n_in_group": 203},
  {"statement": "Games that list Steam Cloud support are well-received more often than games that do not.",
   "group": [["cat_steam_cloud", "==", 1]],
   "rate_in_group": 0.6538, "rate_elsewhere": 0.4727, "n_in_group": 546},
  {"statement": "Games with zero Steam achievements are well-received less often than games with achievements.",
   "group": [["achievements", "==", 0]],
   "rate_in_group": 0.4538, "rate_elsewhere": 0.5781, "n_in_group": 476},
  {"statement": "Games released in 2021 or later are well-received more often than games released 2007–2020, possibly reflecting sample timing.",
   "group": [["release_year", ">=", 2021]],
   "rate_in_group": 0.6557, "rate_elsewhere": 0.4447, "n_in_group": 668},
  {"statement": "Massively multiplayer games (genre_massively_multiplayer = 1) are well-received far less often than other games.",
   "group": [["genre_massively_multiplayer", "==", 1]],
   "rate_in_group": 0.2000, "rate_elsewhere": 0.5491, "n_in_group": 45}
]}
```