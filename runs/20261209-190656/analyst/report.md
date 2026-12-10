Across 1,500 Steam games, 54% are well-received. The strongest launch-time signals are release year, platform count, price, and a few feature flags. Several groups are small (MMO and in-app purchases have about 45 games each), and these are associations, not causes. I scanned about 60 single-condition splits and kept the largest, most consistent effects. Excluding `n_reviews` and `positive_ratio` as the data dictionary requires, and not using `app_id` or `name`.

1. **Recent releases do better.** Games released in 2021 or later are well-received 66% of the time, versus 45% for older games.
2. **Multi-platform launches do better.** Games on two or three platforms are well-received 64% of the time, versus 50% for single-platform games.
3. **Recent multi-platform launches do best.** Games released in 2021+ on two or more platforms are well-received 80% of the time (149 games), versus 51% for all others.
4. **Pricing under $1 (including free) underperforms.** Games priced below $1 are well-received 41% of the time, versus 60% for the rest.
5. **MMOs underperform.** Only 20% of the 45 massively multiplayer games are well-received.
6. **In-app purchases underperform.** Only 30% of the 46 games with in-app purchases are well-received.
7. **Steam Cloud support goes with better reception.** Games with Steam Cloud are well-received 65% of the time, versus 47% without.

Caveats: the dataset only includes games with at least 20 reviews, so the recent-release effect may partly reflect how review counts build over time. I did not test for interactions beyond insight 3, and I did not correct for the number of comparisons scanned, so treat the smaller groups (5 and 6) as hypotheses to check.

```json
{"insights": [
  {"statement": "Games released in 2021 or later are well-received more often than older games.",
   "group": [["release_year", ">=", 2021]],
   "rate_in_group": 0.656, "rate_elsewhere": 0.445, "n_in_group": 668},
  {"statement": "Games available on two or three platforms are well-received more often than single-platform games.",
   "group": [["n_platforms", ">=", 2]],
   "rate_in_group": 0.635, "rate_elsewhere": 0.501, "n_in_group": 419},
  {"statement": "Games released in 2021 or later on two or more platforms are well-received 80% of the time, far above the 51% rate for all other games.",
   "group": [["release_year", ">=", 2021], ["n_platforms", ">=", 2]],
   "rate_in_group": 0.799, "rate_elsewhere": 0.510, "n_in_group": 149},
  {"statement": "Games priced under $1 USD, including free games, are well-received less often than other games.",
   "group": [["price", "<", 1]],
   "rate_in_group": 0.414, "rate_elsewhere": 0.595, "n_in_group": 466},
  {"statement": "Massively multiplayer games are rarely well-received, with only 20% of them reaching the threshold.",
   "group": [["genre_massively_multiplayer", "==", 1]],
   "rate_in_group": 0.200, "rate_elsewhere": 0.549, "n_in_group": 45},
  {"statement": "Games with in-app purchases are well-received less often than games without them.",
   "group": [["cat_in_app_purchases", "==", 1]],
   "rate_in_group": 0.304, "rate_elsewhere": 0.546, "n_in_group": 46},
  {"statement": "Games that support Steam Cloud are well-received more often than games that do not.",
   "group": [["cat_steam_cloud", "==", 1]],
   "rate_in_group": 0.654, "rate_elsewhere": 0.473, "n_in_group": 546}
]}
```