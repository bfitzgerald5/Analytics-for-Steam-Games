**Audit summary.** I recomputed all seven insights on `games.csv`. Every rate and n matches the analyst's JSON. I also checked each one against era, free-to-play status, platform count, and Steam Cloud. The base rate is 53.9% (1,500 games, no nulls, and `well_received` matches `positive_ratio >= 0.8`). No insight uses an outcome column. `n_reviews` was excluded, and `n_movies` is 0 for every game.

- **Steam Cloud (keep):** within-era gaps are 12 points (2020 and earlier) and 20 points (2021+). The overall z is about 6.8, which clears a multiple-comparison bar.
- **Single-platform (keep):** the gap is about 15 points among paid games and about 15 points among free games, and it holds in both eras.
- **Price above $0.99 (keep):** among paid games it is 59.5% vs 39.9% for paid games at $0.99 or less. Free games (43%) also sit below the rest. The gap holds in both eras. `price` is documented as "at scrape time," not launch price, so treat the exact price point as approximate.
- **Full controller support (keep):** it holds within each era, within each platform-count stratum, and within the Steam Cloud strata. The gap is smaller among free games (n=30), and the z is about 4.2.
- **Released 2021+ (keep):** this is market timing, not a studio lever. It is a real and large difference, but it is not a design recommendation.
- **Massively multiplayer (keep, weak estimate):** it is the lowest genre flag (20%; racing is next at 33%). It stays low within free games (16% vs about 47%) and within paid games (25% vs about 56%), and in both eras. The z is about -4.6, but n=45 (14 games in 2021+), so the interval is wide.
- **In-app purchases (drop):** the gap is real within free and paid strata, but z is about 3.2 on n=46 and only about 30 of those games are free. That does not survive a scan of roughly 100 conditions with no correction.

Other notes on the report:
- Its "five of seven hold in both eras" undercounts. MMO and IAP also point the same way in both eras, so the finding is stronger than stated, not weaker.
- The "elsewhere" rates compare against all other games, not the same era. That is fine for the overall rates, and the era-specific numbers above are the ones to quote.
- The `analysis/` scripts it cites are not in this directory, so I could not inspect them. I recomputed from `games.csv` instead.

```json
{"decisions": [
 {"id": 1, "verdict": "keep", "reason": "Within-era gaps of 12 and 20 points hold in both launch eras, and the z-score clears a multiple-comparison bar."},
 {"id": 2, "verdict": "keep", "reason": "Single-platform games trail multi-platform games within both paid and free games and in both eras."},
 {"id": 3, "verdict": "keep", "reason": "Among paid games, the above-$0.99 group beats cheaper paid games in both eras; price is scrape-time, so treat the cutoff as approximate."},
 {"id": 4, "verdict": "keep", "reason": "Full controller support holds within each era and each platform-count and Steam Cloud stratum, though the gap is smaller among free games."},
 {"id": 5, "verdict": "keep", "reason": "The 2021+ gap is large and real but reflects market timing, so it is for benchmarking rather than a design lever."},
 {"id": 6, "verdict": "keep", "reason": "The low rate holds within free and paid games and in both eras and is the lowest genre flag, but n=45 makes the estimate wide."},
 {"id": 7, "verdict": "drop", "reason": "With n=46, mostly free-to-play games, and z of about 3.2 across roughly 100 tested conditions, it does not survive multiple-comparison scrutiny."}
 ],
 "insights": [
  {"id": 1, "statement": "Games with Steam Cloud support are well received more often than games without it, and the gap is larger for 2021+ releases.",
   "group": [["cat_steam_cloud", "==", 1]],
   "rate_in_group": 0.654, "rate_elsewhere": 0.473, "n_in_group": 546},
  {"id": 2, "statement": "Single-platform games are less often well received than games on two or more platforms.",
   "group": [["n_platforms", "==", 1]],
   "rate_in_group": 0.501, "rate_elsewhere": 0.635, "n_in_group": 1081},
  {"id": 3, "statement": "Games priced above $0.99 are well received more often than cheaper or free games.",
   "group": [["price", ">", 0.99]],
   "rate_in_group": 0.595, "rate_elsewhere": 0.414, "n_in_group": 1034},
  {"id": 4, "statement": "Games that support full controller input are well received more often.",
   "group": [["cat_full_controller_support", "==", 1]],
   "rate_in_group": 0.625, "rate_elsewhere": 0.504, "n_in_group": 429},
  {"id": 5, "statement": "Games released in 2021 or later are well received far more often than older releases, which mostly reflects market timing.",
   "group": [["release_year", ">", 2020]],
   "rate_in_group": 0.656, "rate_elsewhere": 0.445, "n_in_group": 668},
  {"id": 6, "statement": "Massively multiplayer games are rarely well received, the lowest rate of any genre flag, though the group is small.",
   "group": [["genre_massively_multiplayer", "==", 1]],
   "rate_in_group": 0.2, "rate_elsewhere": 0.549, "n_in_group": 45}
]}
```