I recomputed all seven insights on the new `games.csv` (1,500 games, base rate 54.0%). Six hold up. The IAP insight does not.

The main check was within-era: each group is compared with same-era games, because most cloud, controller and price-tier games come from 2021 and later. Five of the six kept insights hold in both eras. Steam Cloud is the only one whose early-era gap is modest (+11 points), but it is still positive. Your colleague's numbers are close to mine, with small differences. The genre and IAP groups are small, so they carry the most uncertainty.

- **Steam Cloud:** holds. 65% vs 47%. Within era it is 51% vs 40% before 2021 and 77% vs 58% after. The gap is larger recently, though I did not test whether that difference is significant.
- **Single-platform:** holds. 51% vs 62%. Single-platform games trail multi-platform games in both eras (38% vs 53% before 2021, 63% vs 77% after).
- **Price above $0.99:** holds. 59% vs 42%. The gap is about +12 points before 2021 and +14 after.
- **Full controller support:** holds, but the early-era gap is small (49% vs 42%, n=189). The 2021+ gap is clear (77% vs 61%).
- **Release 2021 or later:** holds, but it is a market-timing trend and not a lever the studio controls.
- **Massively multiplayer:** holds. 25% vs 55%, n=40. It is the lowest of the 12 genre flags, and within era it is 27% vs 44% before 2021 and 22% vs 67% after. The Fisher p-value is about 0.0003, which survives a correction for roughly 100 tests. The group is still small.
- **In-app purchases:** dropped. The group is 37 games, the raw p-value is about 0.004, and after correcting for roughly 100 tests it is not significant. It also overlaps heavily with free-to-play games: IAP games are at 32% and free-to-play games without IAP are at 46%, so the signal may be about the business model rather than IAP itself.

Scratch scripts were written to a temporary directory outside the working directory and have been removed. Nothing was added to the current directory.

```json
{"decisions": [
 {"id": 1, "verdict": "keep", "reason": "Holds within each era (+11 points before 2021, +20 after), so it is not only a timing effect."},
 {"id": 2, "verdict": "keep", "reason": "Single-platform games trail multi-platform games in both eras by about 12 to 14 points."},
 {"id": 3, "verdict": "keep", "reason": "Pricing above $0.99 beats cheaper or free games by about 12 to 14 points within each era."},
 {"id": 4, "verdict": "keep", "reason": "Full controller support is ahead in both eras, though the pre-2021 gap is small (about 7 points, n=189)."},
 {"id": 5, "verdict": "keep", "reason": "The release-year gap is large and stable, but it reflects market timing, so it is for benchmarking only."},
 {"id": 6, "verdict": "keep", "reason": "The gap is large and holds in both eras, and it survives a multiple-testing correction, though the group has only 40 games."},
 {"id": 7, "verdict": "drop", "reason": "Only 37 games, not significant after correcting for about 100 tests, and largely confounded with free-to-play."}
],
"insights": [
 {"id": 1, "statement": "Steam Cloud support is linked to a higher well-received rate in both eras, with a larger gap for 2021+ releases.",
  "group": [["cat_steam_cloud", "==", 1]],
  "rate_in_group": 0.65, "rate_elsewhere": 0.473, "n_in_group": 566},
 {"id": 2, "statement": "Single-platform games are less often well received than games on two or more platforms, in both eras.",
  "group": [["n_platforms", "==", 1]],
  "rate_in_group": 0.507, "rate_elsewhere": 0.617, "n_in_group": 1051},
 {"id": 3, "statement": "Games priced above $0.99 are well received more often than cheaper or free games, in both eras.",
  "group": [["price", ">", 0.99]],
  "rate_in_group": 0.586, "rate_elsewhere": 0.423, "n_in_group": 1077},
 {"id": 4, "statement": "Games with full controller support are well received more often, clearly for 2021+ releases and only slightly before 2021.",
  "group": [["cat_full_controller_support", "==", 1]],
  "rate_in_group": 0.645, "rate_elsewhere": 0.499, "n_in_group": 425},
 {"id": 5, "statement": "Games released in 2021 or later are well received more often than older releases; this reflects market timing, not a studio lever.",
  "group": [["release_year", ">", 2020]],
  "rate_in_group": 0.662, "rate_elsewhere": 0.436, "n_in_group": 689},
 {"id": 6, "statement": "Massively multiplayer games are rarely well received, the lowest rate of any genre flag, but the group is small (40 games).",
  "group": [["genre_massively_multiplayer", "==", 1]],
  "rate_in_group": 0.25, "rate_elsewhere": 0.548, "n_in_group": 40}
]}
```