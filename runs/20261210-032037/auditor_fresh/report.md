**Audit summary.** I recomputed each insight on the new 1,500-game sample (base rate 51%). Four of the six did not carry over as stated.

- **Insight 1 (single-player): drop.** The gap is 52% vs 41% (71 non-single-player games, p≈0.08). Most of the signal is the MMO effect that insight 2 already covers.
- **Insight 2 (MMO): keep.** It holds with a large gap, though the group is small (44 games).
- **Insight 3 (early access): drop.** It reverses here (47% vs 52%, p≈0.4). The only pocket that looks weak is free early-access games (24%, n=29), which is too small and was found by searching.
- **Insight 4 (mid price band): revise.** The $4.68–8.99 band shows 54% vs 51% (p≈0.3), so it does not hold. The stable pattern is the cheap end: games under $0.74, including free games, are 42% vs 54%. The analyst's band was chosen from the data, so it was not a fair test.
- **Insight 5 (full controller support): keep.** It is 59% vs 48%. It holds inside single-player games and inside non-early-access games, so it is not just a single-player effect. It may be a marker of polished releases rather than a cause.
- **Insight 6 (released 2023 or later): keep.** It is 63% vs 47%, and it holds for both single-player and other games. The outcome is a scrape-time review ratio, so recent games have had less time to accumulate reviews. That caveat is worth keeping in the write-up.

The `price` column is described as the price at scrape time, not at launch, so the price insight carries that caveat. I used only the launch-time predictors from the data dictionary, not `n_reviews`, `positive_ratio` or `store_followers`. My check scripts are in `audit_scripts_x7/` outside the data folder.

```json
{"decisions": [
  {"id": 1, "verdict": "drop", "reason": "The single-player gap (52% vs 41%, n=71 non-single-player games, p≈0.08) is weak and mostly the MMO effect already covered by insight 2."},
  {"id": 2, "verdict": "keep", "reason": "Massively multiplayer games are well received 18% of the time vs 52% elsewhere (n=44), a large gap, though the group is small."},
  {"id": 3, "verdict": "drop", "reason": "Early access reverses in the new sample (47% vs 52%, p≈0.4); the only weak pocket is free early-access games (n=29), found by searching."},
  {"id": 4, "verdict": "revise", "reason": "The $4.68–8.99 band does not replicate (54% vs 51%); the stable pattern is games under $0.74, including free games, at 42% vs 54%."},
  {"id": 5, "verdict": "keep", "reason": "Full controller support is 59% vs 48% and holds within single-player and non-early-access games, though it may proxy for polished releases."},
  {"id": 6, "verdict": "keep", "reason": "Games from 2023 or later are 63% vs 47% and hold in both single-player and other games; the outcome is a scrape-time ratio, so recent games have had less time to accumulate reviews."}
 ],
 "insights": [
  {"id": 2, "statement": "Massively multiplayer genre games are rarely well received, at 18% versus 52% of other games.",
   "group": [["genre_massively_multiplayer", "==", 1]],
   "rate_in_group": 0.182, "rate_elsewhere": 0.524, "n_in_group": 44},
  {"id": 4, "statement": "Games priced under $0.74, including free games, are well received 42% of the time, versus 54% of other games.",
   "group": [["price", "<", 0.74]],
   "rate_in_group": 0.417, "rate_elsewhere": 0.537, "n_in_group": 283},
  {"id": 5, "statement": "Games with full controller support are well received 59% of the time, versus 48% of games without it.",
   "group": [["cat_full_controller_support", "==", 1]],
   "rate_in_group": 0.591, "rate_elsewhere": 0.481, "n_in_group": 450},
  {"id": 6, "statement": "Games released in 2023 or later are well received 63% of the time, versus 47% of earlier releases.",
   "group": [["release_year", ">=", 2023]],
   "rate_in_group": 0.632, "rate_elsewhere": 0.471, "n_in_group": 402}
 ]}
```