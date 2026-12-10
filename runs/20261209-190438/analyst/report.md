Seven insights from the 1,500 games (54% well-received overall). Every group uses only launch-time columns. Rates are the share with `well_received == 1`, inside the group and among all other games.

1. **Steam Cloud support goes with a higher rate:** games with `cat_steam_cloud == 1` are well-received 65% of the time, versus 47% for the rest (n=546).
2. **Free-to-play or free games underperform:** `is_free == 1` games are well-received 43% of the time, versus 56% for paid games (n=203).
3. **Massively multiplayer games are the weakest genre here:** `genre_massively_multiplayer == 1` games are well-received 20% of the time, versus 55% for the rest (n=45).
4. **In-app purchases are a warning sign:** `cat_in_app_purchases == 1` games are well-received 30% of the time, versus 55% for the rest (n=46).
5. **Custom volume controls are a cheap signal of quality:** `cat_custom_volume_controls == 1` games are well-received 75% of the time, versus 53% for the rest (n=51).
6. **Shipping on all three desktop platforms helps:** `n_platforms == 3` games are well-received 61% of the time, versus 53% for the rest (n=210).
7. **Recent releases do better, but this is a market trend:** games released in 2024 or later are well-received 69% of the time, versus 51% for earlier releases (n=224). The studio can't change the year, so treat this as context for the other insights rather than a lever.

Caveats:
- Insights 3, 4 and 5 rest on 45 to 51 games each, so their 95% intervals are roughly ±12 to 13 points. Treat them as leads to check, not settled facts.
- These are associations. The data cannot say whether Steam Cloud or volume controls cause better reviews, or whether they just reflect more polished studios.
- I screened about 150 single-column splits and kept the largest, most interpretable ones, so some of the apparent effects may be inflated by selection.
- I excluded `n_reviews`, `positive_ratio`, `well_received`, `app_id`, and `name` from the group definitions, as instructed. `n_movies` is zero for every game, so it carries no information.
- I didn't write any files.

```json
{"insights": [
  {"statement": "Games that list Steam Cloud support are well-received 65% of the time, versus 47% for other games.",
   "group": [["cat_steam_cloud", "==", 1]],
   "rate_in_group": 0.654, "rate_elsewhere": 0.473, "n_in_group": 546},
  {"statement": "Free games (price 0) are well-received 43% of the time, versus 56% for paid games.",
   "group": [["is_free", "==", 1]],
   "rate_in_group": 0.433, "rate_elsewhere": 0.555, "n_in_group": 203},
  {"statement": "Massively multiplayer games are well-received only 20% of the time, versus 55% for other games.",
   "group": [["genre_massively_multiplayer", "==", 1]],
   "rate_in_group": 0.2, "rate_elsewhere": 0.549, "n_in_group": 45},
  {"statement": "Games with in-app purchases are well-received 30% of the time, versus 55% for other games.",
   "group": [["cat_in_app_purchases", "==", 1]],
   "rate_in_group": 0.304, "rate_elsewhere": 0.546, "n_in_group": 46},
  {"statement": "Games with custom volume controls are well-received 75% of the time, versus 53% for other games.",
   "group": [["cat_custom_volume_controls", "==", 1]],
   "rate_in_group": 0.745, "rate_elsewhere": 0.531, "n_in_group": 51},
  {"statement": "Games available on all three platforms (Windows, Mac, Linux) are well-received 61% of the time, versus 53% for other games.",
   "group": [["n_platforms", "==", 3]],
   "rate_in_group": 0.614, "rate_elsewhere": 0.526, "n_in_group": 210},
  {"statement": "Games released in 2024 or later are well-received 69% of the time, versus 51% for earlier releases.",
   "group": [["release_year", ">=", 2024]],
   "rate_in_group": 0.692, "rate_elsewhere": 0.512, "n_in_group": 224}
]}
```