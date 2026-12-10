I explored `games.csv` (1,500 games, no missing values, 53% well received). I excluded `n_reviews`, `positive_ratio`, `well_received`, `app_id` and `name`. I also left out `store_followers` and `steam_deck_verified`: the dictionary says followers were counted at scrape time, not launch, and Deck verification usually comes after release. Both show large gaps (followers in the top quintile: 71%; Deck-verified: 73% vs 50%), so they are worth checking with the studio if they can be sourced at launch. The scripts are saved here as `explore.py`, `explore2.py` and `candidates.py`.

The insights below are associations, not causes, and the dataset only includes games with at least 20 reviews.

1. **Single-player games are far more likely to be well received.** 55% of single-player games are well received, versus 23% of the 86 games that are not single-player.
2. **Massively multiplayer games are rarely well received.** Only 8% are, versus 55% of other games.
3. **Early access launches underperform.** 34% are well received, versus 55% of other games.
4. **Mid-priced games ($4.68 to under $8.99) do best on price.** 65% are well received, versus 50% of other games. Games under $0.74 are the weakest price band at 41%.
5. **Full controller support is associated with higher reception.** 66% of games with it are well received, versus 48% without.
6. **Recent releases do better.** Games released in 2023 or later are 68% well received, versus 48% of earlier releases. This may partly reflect how the dataset was collected.

```json
{"insights": [
  {"statement": "Single-player games are much more likely to be well received than games that are not single-player (55% vs 23%).",
   "group": [["cat_single_player", "==", 1]],
   "rate_in_group": 0.550, "rate_elsewhere": 0.233, "n_in_group": 1414},
  {"statement": "Massively multiplayer genre games are rarely well received, at 8% versus 55% of other games.",
   "group": [["genre_massively_multiplayer", "==", 1]],
   "rate_in_group": 0.083, "rate_elsewhere": 0.546, "n_in_group": 48},
  {"statement": "Early access games are well received 34% of the time, versus 55% of other games.",
   "group": [["genre_early_access", "==", 1]],
   "rate_in_group": 0.339, "rate_elsewhere": 0.548, "n_in_group": 121},
  {"statement": "Games priced from $4.68 up to (not including) $8.99 are well received 65% of the time, versus 50% of other games.",
   "group": [["price", ">=", 4.68], ["price", "<", 8.99]],
   "rate_in_group": 0.647, "rate_elsewhere": 0.503, "n_in_group": 295},
  {"statement": "Games with full controller support are well received 66% of the time, versus 48% of games without it.",
   "group": [["cat_full_controller_support", "==", 1]],
   "rate_in_group": 0.661, "rate_elsewhere": 0.478, "n_in_group": 434},
  {"statement": "Games released in 2023 or later are well received 68% of the time, versus 48% of games released before 2023.",
   "group": [["release_year", ">=", 2023]],
   "rate_in_group": 0.679, "rate_elsewhere": 0.482, "n_in_group": 377}
]}
```