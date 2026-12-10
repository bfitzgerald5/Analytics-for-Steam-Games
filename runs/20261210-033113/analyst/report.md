I ran six insights through the data (1,500 games, 53% well received). Each group is a set of launch-known columns, and the rates are from `insight_rates.py`, with output in `insight_rates.json`. These are associations, not causal effects.

1. Massively multiplayer games are rarely well received: 8% of them (4 of 48) are, versus 55% of other games.
2. Games not tagged single-player are well received 23% of the time, versus 55% of other games.
3. Games with in-app purchases are well received 20% of the time, versus 54% of other games.
4. Early Access games are well received 34% of the time, versus 55% of other games.
5. Games that offer both Steam Cloud and full controller support are well received 72% of the time, versus 49% of other games, a combination that covers 253 games.
6. Games with 20 or more achievements are well received 61% of the time, versus 48% of other games.

Columns I left out of the groups:
- `n_reviews`, `positive_ratio`, `well_received`, `app_id`, `name`: outcome or identifier columns, per your instructions.
- `store_followers`: the dictionary says it was counted at collection time, not at launch, so it isn't known at launch.
- `steam_deck_verified`: its timing is unclear, since verification can come after launch. It shows the strongest gap (73% vs 50%), so it's worth checking with whoever built the dataset.
- `release_year`: newer games are much better received (65% from 2021 on vs 45% before), but that's confounded with how long a game has had to collect reviews, so I didn't use it as an insight.

The dictionary calls the file `explore.csv`, but the file here is `games.csv`. Every row has at least 20 reviews, so the rates describe games that got enough reviews to be counted.

```json
{"insights": [
  {"statement": "Massively multiplayer games are rarely well received: only 8% of them are, versus 55% of other games.",
   "group": [["genre_massively_multiplayer", "==", 1]],
   "rate_in_group": 0.0833, "rate_elsewhere": 0.5461, "n_in_group": 48},
  {"statement": "Games not tagged single-player are well received only 23% of the time, versus 55% of other games.",
   "group": [["cat_single_player", "==", 0]],
   "rate_in_group": 0.2326, "rate_elsewhere": 0.5495, "n_in_group": 86},
  {"statement": "Games with in-app purchases are well received only 20% of the time, versus 54% of other games.",
   "group": [["cat_in_app_purchases", "==", 1]],
   "rate_in_group": 0.1957, "rate_elsewhere": 0.542, "n_in_group": 46},
  {"statement": "Early Access games are well received 34% of the time, versus 55% of other games.",
   "group": [["genre_early_access", "==", 1]],
   "rate_in_group": 0.3388, "rate_elsewhere": 0.5482, "n_in_group": 121},
  {"statement": "Games that offer both Steam Cloud and full controller support are well received 72% of the time, versus 49% of other games.",
   "group": [["cat_steam_cloud", "==", 1], ["cat_full_controller_support", "==", 1]],
   "rate_in_group": 0.7154, "rate_elsewhere": 0.494, "n_in_group": 253},
  {"statement": "Games with 20 or more achievements are well received 61% of the time, versus 48% of other games.",
   "group": [["achievements", ">=", 20]],
   "rate_in_group": 0.6092, "rate_elsewhere": 0.4845, "n_in_group": 563}
]}
```