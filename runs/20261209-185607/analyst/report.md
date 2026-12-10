Across 1,500 games the base rate of `well_received` is 53.9%. Five of the seven insights below hold within both launch eras (2020 and earlier, and 2021 and later), so they are not just a timing effect. The exception is Steam Cloud, which I checked separately: it helps in both eras but more so recently. The two genre and monetization insights rest on small groups (45 and 46 games), so treat them as signals to check, not firm rules.

1. **Steam Cloud** helps: 65% well received vs 47%. Within eras, it is 53% vs 41% (2020 and earlier) and 77% vs 57% (2021 and later).
2. **Single-platform launches** do worse: 50% vs 64% for multi-platform games. This holds in both eras.
3. **Pricing above $0.99** does better: 60% vs 41% for cheaper or free games. This holds in both eras.
4. **Full controller support** is linked to a higher rate: 63% vs 50%. This holds in both eras.
5. **Release in 2021 or later** is linked to a higher rate: 66% vs 45%. This is mostly market timing, not something the studio controls, but it matters for benchmarking. Releases from 2013 to 2017 were the weakest years.
6. **Massively multiplayer games** are rarely well received: 20% vs 55%, the lowest of the genre flags. Only 45 games, so this is a weak estimate.
7. **In-app purchases** are linked to a much lower rate: 30% vs 55%. Only 46 games.

Method and caveats:
- I excluded `n_reviews`, `positive_ratio`, `well_received`, `app_id`, and `name` from defining groups. `n_movies` is zero for every game, so I did not use it.
- I scanned about 100 single-feature conditions and checked the top candidates within eras. With that many tests, the small-group results could be chance.
- The "elsewhere" rates compare against all other games, not just the same era.
- Scripts and the insight output are in `analysis/` (`scan.py`, `check.py`, `final.py`, `insights.json`).

```json
{"insights": [
  {"statement": "Steam Cloud support is linked to a higher well-received rate, and the gap is larger for 2021+ releases.",
   "group": [["cat_steam_cloud", "==", 1]],
   "rate_in_group": 0.654, "rate_elsewhere": 0.473, "n_in_group": 546},
  {"statement": "Single-platform games are less often well received than games on two or more platforms.",
   "group": [["n_platforms", "==", 1]],
   "rate_in_group": 0.501, "rate_elsewhere": 0.635, "n_in_group": 1081},
  {"statement": "Games priced above $0.99 are well received more often than cheaper or free games.",
   "group": [["price", ">", 0.99]],
   "rate_in_group": 0.595, "rate_elsewhere": 0.414, "n_in_group": 1034},
  {"statement": "Games that support full controller input are well received more often.",
   "group": [["cat_full_controller_support", "==", 1]],
   "rate_in_group": 0.625, "rate_elsewhere": 0.504, "n_in_group": 429},
  {"statement": "Games released in 2021 or later are well received far more often than older releases.",
   "group": [["release_year", ">", 2020]],
   "rate_in_group": 0.656, "rate_elsewhere": 0.445, "n_in_group": 668},
  {"statement": "Massively multiplayer games are rarely well received, the lowest rate of any genre flag.",
   "group": [["genre_massively_multiplayer", "==", 1]],
   "rate_in_group": 0.2, "rate_elsewhere": 0.549, "n_in_group": 45},
  {"statement": "Games with in-app purchases are well received much less often.",
   "group": [["cat_in_app_purchases", "==", 1]],
   "rate_in_group": 0.304, "rate_elsewhere": 0.546, "n_in_group": 46}
]}
```