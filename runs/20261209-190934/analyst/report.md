Six insights, from 1,500 games with a 54% well-received base rate. All rates come from `games.csv` and use only launch-time columns. I excluded `n_reviews`, `positive_ratio`, `well_received`, `app_id`, and `name` from the groups. These are associations, not causes.

1. **Steam Cloud games priced above $0.99 are well received much more often (69.5%) than other games (47.2%).** Group: 446 games.
2. **Full controller support goes with a higher well-received rate (62.5% vs 50.4%).** Group: 429 games.
3. **Games on two or more platforms are well received more often (63.5% vs 50.1%) than single-platform games.** Group: 419 games.
4. **Free games are well received less often (43.3%) than paid games (55.5%).** Group: 203 games.
5. **Massively multiplayer games are well received much less often (20%) than other games (54.9%).** Group: only 45 games, so the estimate is noisy.
6. **Games released in 2021 or later are well received more often (65.6%) than earlier games (44.5%).** Group: 668 games. This looks like a time trend, and it may partly reflect how the data was collected, so treat it as context rather than a planning lever.

Other notes:
- Some tempting patterns rest on very few games. For example, camera-comfort features show 85% well received, but only 34 games have them.
- `n_movies` is 0 for every game, and `windows` is 1 for all but one game, so neither can say anything.
- The name "one duplicate" is a single repeated title under different `app_id`s. It does not affect these results.

I created no files. The analysis ran inline, and the JSON below was produced by the checking script.

```json
{"insights": [{"statement": "Games with Steam Cloud that cost more than $0.99 are well received far more often than other games.", "group": [["cat_steam_cloud", "==", 1], ["price", ">", 0.99]], "rate_in_group": 0.695, "rate_elsewhere": 0.472, "n_in_group": 446}, {"statement": "Games with full controller support are well received more often than other games.", "group": [["cat_full_controller_support", "==", 1]], "rate_in_group": 0.625, "rate_elsewhere": 0.504, "n_in_group": 429}, {"statement": "Games on two or more platforms are well received more often than single-platform games.", "group": [["n_platforms", ">", 1]], "rate_in_group": 0.635, "rate_elsewhere": 0.501, "n_in_group": 419}, {"statement": "Free games are well received less often than paid games.", "group": [["is_free", "==", 1]], "rate_in_group": 0.433, "rate_elsewhere": 0.555, "n_in_group": 203}, {"statement": "Massively multiplayer games are rarely well received, far less often than other games.", "group": [["genre_massively_multiplayer", "==", 1]], "rate_in_group": 0.2, "rate_elsewhere": 0.549, "n_in_group": 45}, {"statement": "Games released in 2021 or later are well received more often than earlier releases, a time trend that may partly reflect how the data was collected.", "group": [["release_year", ">=", 2021]], "rate_in_group": 0.656, "rate_elsewhere": 0.445, "n_in_group": 668}]}
```