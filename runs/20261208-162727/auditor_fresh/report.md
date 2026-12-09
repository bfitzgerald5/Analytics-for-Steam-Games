## Audit

The data is clean: no nulls, labels match `positive_ratio >= 0.8`, `n_movies` is zero everywhere, and every game has at least 20 reviews. Base rate is 53.3%. I tested each group with a Fisher exact test. Most effects are far too large to be chance from roughly 100 groups scanned, so the real problems are confounding and arbitrary cut points.

1. **MMO:** Holds. 19.5% vs 54.2% (n=297, p≈1e-33). MMO is not just multiplayer: `cat_multi_player` alone is a much smaller gap.
2. **In-app purchases:** Revise. Paid games with IAP show no clear gap (49% vs 53%, n=83, p=0.5). The effect is in free games with IAP: 22.7% vs 54.0% (n=229), and it persists outside MMOs (27%, n=134). The group should be free + IAP, and the claim is about free-to-play monetization, not IAP in general.
3. **Single-player:** Holds, not driven by MMO (only 139 MMOs are single-player). Number corrected: 54.3% vs 36.4%, n=10,473. The comparison group is small (582 games), so the contrast rests on the multiplayer minority.
4. **2023+ releases:** Drop. This is the timing artifact the analyst flagged. Recent games have fewer reviews (median 85 vs 118) and early reviews skew positive. The cutoff is also arbitrary: 2021–2022 sit at about 57%, and 2014–2018 are near 40%. It is not a feature a studio can act on.
5. **Full controller support:** Holds. 62.9% vs 49.4% (n=3,197), and it survives within single-player games (63% vs 50%) and within 2023+ releases (74% vs 51%). Partial controller support shows no effect, so the group must be full support specifically. The report's "three or more accessibility flags" claim is not in the JSON. It holds directionally (71%, n=335), but I did not add it as an insight.
6. **Mid-price:** Revise. The upper $14.99 cut is not supported: games above $14.99 sit at 55%, close to the $2.99–$14.99 band, so the band is not a sweet spot. The real contrast is above $2.99 vs at or below: 58.5% vs 48.6% (n=5,267).

Process note: the analyst's code shows the statement numbers were edited by hand between two spec runs (for example 68%→67%, 45%→48%), so the text was not generated from the computed output. The scripts the report cites (`analysis.py`, `explore2.py`, `verify_insights.py`, `spec.json`, `insights.json`) are not in this directory, so I could not check them directly.

```json
{"decisions": [
 {"id": 1, "verdict": "keep", "reason": "Large, robust gap (19.5% vs 54.2%, n=297) that is not explained by other flags, and the numbers match the write-up at rounding."},
 {"id": 2, "verdict": "revise", "reason": "The effect is in free-to-play games with IAP (22.7% vs 54.0%, n=229), not in paid games with IAP, which show no clear gap; the group is restricted to free + IAP."},
 {"id": 3, "verdict": "revise", "reason": "Single-player games hold up strongly (54.3% vs 36.4%, n=10,473) and are not driven by MMOs; only the comparison rate changes from 37% to 36%."},
 {"id": 4, "verdict": "drop", "reason": "The gap is a measurement-timing artifact (recent games have fewer reviews and early reviews skew positive), and the 2023 cutoff is arbitrary since 2021–2022 sit near 57%."},
 {"id": 5, "verdict": "revise", "reason": "Full controller support holds (62.9% vs 49.4%, n=3,197) and survives within single-player and recent games, but the statement should say about 63% and partial support does not count."},
 {"id": 6, "verdict": "revise", "reason": "The price effect is real but the upper $14.99 cut is unsupported; the robust contrast is above $2.99 vs at or below (58.5% vs 48.6%, n=5,267)."}
],
 "insights": [
  {"id": 1, "statement": "Massively multiplayer games are rarely well received: about 20% reach an 80% positive rating, versus about 54% of other games.",
   "group": [["genre_massively_multiplayer", "==", 1]],
   "rate_in_group": 0.195, "rate_elsewhere": 0.542, "n_in_group": 297},
  {"id": 2, "statement": "Free games with in-app purchases are rarely well received: about 23%, versus about 54% of other games.",
   "group": [["cat_in_app_purchases", "==", 1], ["is_free", "==", 1]],
   "rate_in_group": 0.227, "rate_elsewhere": 0.540, "n_in_group": 229},
  {"id": 3, "statement": "Single-player games are well received more often (about 54%, versus about 36% for games without the single-player category).",
   "group": [["cat_single_player", "==", 1]],
   "rate_in_group": 0.543, "rate_elsewhere": 0.364, "n_in_group": 10473},
  {"id": 5, "statement": "Games that support full controllers are well received about 63% of the time, versus about 49% of games without that support.",
   "group": [["cat_full_controller_support", "==", 1]],
   "rate_in_group": 0.629, "rate_elsewhere": 0.494, "n_in_group": 3197},
  {"id": 6, "statement": "Games priced above $2.99 are well received about 58.5% of the time, versus about 48.6% for games at or below $2.99 (including free games).",
   "group": [["price", ">", 2.99]],
   "rate_in_group": 0.585, "rate_elsewhere": 0.486, "n_in_group": 5267}
 ]}
```