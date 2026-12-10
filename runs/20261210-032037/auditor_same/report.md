**Audit summary**

I recomputed each insight on `games.csv` (1,500 games, 53.1% well received). Numbers match the analyst's report.

1. **Single-player (keep):** 55% vs 23% on 86 non-single-player games. The gap is large and the group is not tiny.
2. **MMO (keep):** 4 of 48 well received (8%). It holds within single-player status too (3 of 19 vs 54%), so it is not just "not single-player."
3. **Early access (keep):** 34% vs 55%. It is partly tangled with single-player status, but the gap survives within single-player games (41% vs 56%).
4. **Mid price (revise):** The 65% vs 50% gap is real (n=295) and survives within single-player games. But the $4.68–$8.99 window was picked from several cut points, so "do best on price" overstates it. The statement now says the band was chosen after looking at several cut points.
5. **Full controller support (keep):** 66% vs 48%. Within single-player games it is 67% vs 50%, and within recent releases 76% vs 63%, so it is not only a single-player or recency effect.
6. **Recent releases (drop):** The outcome is measured when the data was scraped, so newer games have had less time to collect reviews (median 88 vs 114). The cutoff at 2023 is also arbitrary: 2023 is 59%, while the jump comes in 2024 (74%). The analyst's own caveat points at this artefact, so it should not be reported as a launch property.

```json
{"decisions": [
 {"id": 1, "verdict": "keep", "reason": "A 32-point gap on 86 non-single-player games, and single-player status is not just a proxy for early access."},
 {"id": 2, "verdict": "keep", "reason": "Only 4 of 48 are well received, and the gap persists among single-player games (3 of 19 vs 54%)."},
 {"id": 3, "verdict": "keep", "reason": "The 34% vs 55% gap is partly shared with single-player status but remains about 15 points within single-player games."},
 {"id": 4, "verdict": "revise", "reason": "The gap is real (65% vs 50%, n=295, and it holds among single-player games), but the band was chosen after trying several cut points, so the statement should say it is exploratory."},
 {"id": 5, "verdict": "keep", "reason": "The gap holds within single-player games (67% vs 50%) and within recent releases (76% vs 63%), so it is not just a proxy for either."},
 {"id": 6, "verdict": "drop", "reason": "The outcome depends on how many reviews a game has accumulated by scrape time, and the 2023 cutoff is post hoc (2023 is 59%; the jump is in 2024), so this is a measurement artefact rather than a launch property."}
],
 "insights": [
  {"id": 1, "statement": "Single-player games are much more likely to be well received than games that are not single-player (55% vs 23%).",
   "group": [["cat_single_player", "==", 1]],
   "rate_in_group": 0.550, "rate_elsewhere": 0.233, "n_in_group": 1414},
  {"id": 2, "statement": "Massively multiplayer genre games are rarely well received, at 8% versus 55% of other games.",
   "group": [["genre_massively_multiplayer", "==", 1]],
   "rate_in_group": 0.083, "rate_elsewhere": 0.546, "n_in_group": 48},
  {"id": 3, "statement": "Early access games are well received 34% of the time, versus 55% of other games.",
   "group": [["genre_early_access", "==", 1]],
   "rate_in_group": 0.339, "rate_elsewhere": 0.548, "n_in_group": 121},
  {"id": 4, "statement": "Games priced from $4.68 up to (not including) $8.99 are well received 65% of the time, versus 50% of other games; the band was chosen after trying several price cut points, so treat it as exploratory.",
   "group": [["price", ">=", 4.68], ["price", "<", 8.99]],
   "rate_in_group": 0.647, "rate_elsewhere": 0.503, "n_in_group": 295},
  {"id": 5, "statement": "Games with full controller support are well received 66% of the time, versus 48% of games without it.",
   "group": [["cat_full_controller_support", "==", 1]],
   "rate_in_group": 0.661, "rate_elsewhere": 0.478, "n_in_group": 434}
]}
```