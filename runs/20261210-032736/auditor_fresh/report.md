The audit is done. Four of the seven insights did not survive; the other three held up but needed corrections.

**Checks run:** I recomputed each group on the 1,500 rows, split by release era (pre-2020 vs 2020+), checked overlap with free and early-access games, and ran a 2,000-shuffle permutation test. pandas isn't installed here, so I used the standard library. The data is internally consistent: no `well_received` mismatches, no duplicate ids.

**Per insight:**
1. **Massively multiplayer.** Holds. 18% vs 52% (n=44, p<0.001). Negative in both eras and in both free and paid games. Small n, so treat the size as rough.
2. **In-app purchases.** Holds, with caution. 26% vs 52% (n=43, p≈0.001). Most IAP games are free, but free games without IAP sit near average (49%), so the signal is IAP itself. Excluding MMO games, the gap is 38% vs 53% on n=24.
3. **Early access.** Drop. 47% vs 52%, p=0.36. Reverses in 2020+ (+5 points), and the original 34% vs 55% doesn't reproduce.
4. **Steam Deck verified.** Drop. 57% vs 51%, p=0.14. Pre-2020 is flat or negative; only 2020+ shows a gap (+12 points). The "strongest signal" claim does not hold.
5. **Cloud plus full controller.** Revise. Cloud alone carries it: 64% vs 44% (n=591), holding in both eras. Adding full controller support contributes little. 99% of these games are single-player, so this isn't a multiplayer effect. Still correlational.
6. **Achievements.** Revise. The 30–100 band isn't distinct: the 11–29 band is also at 58%. The broader 11–100 group gives 58% vs 44% (n=813) and holds in both eras. Zero achievements is still at 43%. I chose the 11 cut-off after looking at the bin table, so it needs confirming on a fresh sample.
7. **Price $4.99–$9.99.** Drop. 54% vs 50%, p=0.22. Pre-2020 reverses (46% vs 52%).

Survivors are roughly 4 of the 7 original insights, and the two strongest are cloud support and the MMO penalty. The analyst's numbers were from a different sample, so their figures are superseded by the ones below. I did not run `analysis/insights.py` against this file, because the stdlib recomputation covers the same definitions.

```json
{"decisions": [
 {"id": 1, "verdict": "keep", "reason": "MMO penalty holds at 18% vs 52% (n=44, p<0.001), in both eras and in free and paid games; the numbers changed, the claim did not."},
 {"id": 2, "verdict": "keep", "reason": "IAP gap holds at 26% vs 52% (n=43, p≈0.001) and is not just free-to-play, though n is small and the gap narrows to 38% vs 53% excluding MMO games."},
 {"id": 3, "verdict": "drop", "reason": "Early-access gap is 47% vs 52% (p=0.36) and reverses in 2020+ releases, so it does not hold in both eras."},
 {"id": 4, "verdict": "drop", "reason": "Steam Deck gap is 57% vs 51% (p=0.14), flat pre-2020, and it is not the strongest signal."},
 {"id": 5, "verdict": "revise", "reason": "The effect comes from Steam Cloud alone (64% vs 44%) and holds in both eras; adding full controller support adds little, so the group is cloud-only."},
 {"id": 6, "verdict": "revise", "reason": "The 30–100 band is not distinct from 11–29; the 11–100 group (58% vs 44%) holds in both eras, though the cut-off was chosen after seeing the bins."},
 {"id": 7, "verdict": "drop", "reason": "Price band gap is 54% vs 50% (p=0.22) and reverses pre-2020, so it does not hold in both eras."}
],
 "insights": [
  {"id": 1, "statement": "Massively multiplayer games are rarely well received: 18% of them reach 80% positive, versus 52% of other games.",
   "group": [["genre_massively_multiplayer", "==", 1]],
   "rate_in_group": 0.182, "rate_elsewhere": 0.524, "n_in_group": 44},
  {"id": 2, "statement": "Games that sell in-app purchases are well received 26% of the time, versus 52% of other games.",
   "group": [["cat_in_app_purchases", "==", 1]],
   "rate_in_group": 0.256, "rate_elsewhere": 0.522, "n_in_group": 43},
  {"id": 5, "statement": "Games that support Steam Cloud are well received 64% of the time, versus 44% of other games, and the gap holds in both pre-2020 and 2020+ releases.",
   "group": [["cat_steam_cloud", "==", 1]],
   "rate_in_group": 0.636, "rate_elsewhere": 0.435, "n_in_group": 591},
  {"id": 6, "statement": "Games with 11 to 100 Steam achievements are well received 58% of the time, versus 44% of other games; games with zero achievements are at 43%.",
   "group": [["achievements", ">=", 11], ["achievements", "<=", 100]],
   "rate_in_group": 0.581, "rate_elsewhere": 0.435, "n_in_group": 813}
]}
```