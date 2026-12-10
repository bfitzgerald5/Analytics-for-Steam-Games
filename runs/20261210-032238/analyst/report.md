I found six launch-time patterns. All are associations in 1,500 games (53% well-received overall), not causal effects. The strongest signals in the data came from columns I left out: `store_followers` (about 55% vs 17%) and `steam_deck_verified` (about 73% vs 50%). `store_followers` is a count taken at scrape time, after reviews have accumulated, so it isn't known at launch. Deck verification is awarded after release. `release_year` ≥ 2024 (72% vs 49%) is also left out because it may partly reflect when the data was collected.

1. **Massively multiplayer games rarely reach 80% positive** (8% vs 55%, n=48). This is the sharpest gap, but the group is small.
2. **Early access hurts** (34% vs 55%, n=121).
3. **Mid-priced paid games do best**: $5 to under $20 gives 62% vs 49% for everything else (n=464).
4. **Single-player-tagged games do better** (55% vs 23%, n=1,414). Excluding MMOs barely changes this (55.5%), so it is not just the MMO effect.
5. **Steam Cloud support goes with higher ratings** (66% vs 46%, n=571).
6. **Full controller support goes with higher ratings** (66% vs 48%, n=434).

Pandas isn't installed, so I used the standard library only. The group rates are in `insights.json`, which I saved in the working directory.

```json
{"insights": [
  {"statement": "Massively multiplayer games are rarely well-received: about 8% reach 80% positive reviews, versus about 55% of other games.", "group": [["genre_massively_multiplayer", "==", 1]], "rate_in_group": 0.0833, "rate_elsewhere": 0.5461, "n_in_group": 48},
  {"statement": "Early-access games are well-received less often (about 34%) than other games (about 55%).", "group": [["genre_early_access", "==", 1]], "rate_in_group": 0.3388, "rate_elsewhere": 0.5482, "n_in_group": 121},
  {"statement": "Paid games priced from $5 up to (but not including) $20 are well-received about 62% of the time, versus about 49% of other games.", "group": [["price", ">=", 5], ["price", "<", 20]], "rate_in_group": 0.6207, "rate_elsewhere": 0.4913, "n_in_group": 464},
  {"statement": "Single-player-tagged games are well-received about 55% of the time, versus about 23% of games without that tag.", "group": [["cat_single_player", "==", 1]], "rate_in_group": 0.5495, "rate_elsewhere": 0.2326, "n_in_group": 1414},
  {"statement": "Games listing Steam Cloud are well-received about 66% of the time, versus about 46% without it.", "group": [["cat_steam_cloud", "==", 1]], "rate_in_group": 0.655, "rate_elsewhere": 0.4553, "n_in_group": 571},
  {"statement": "Games with full controller support are well-received about 66% of the time, versus about 48% without it.", "group": [["cat_full_controller_support", "==", 1]], "rate_in_group": 0.6613, "rate_elsewhere": 0.4784, "n_in_group": 434}
]}
```