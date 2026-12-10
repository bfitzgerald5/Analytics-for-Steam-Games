**Audit summary**

I recomputed all six insights on the new 1,500-game sample (base rate 51.4%). Four hold in direction; two don't, and most numbers moved. Several group-level tests use Fisher exact p-values; I didn't run a formal multiple-comparison correction, but the analyst's search covered dozens of groups, so I treated p > 0.01 as not convincing.

- **MMO (1):** The gap survives (18% vs 52%, n=44, p≈5e-6), but the rate is about 18%, not 8%. Its single-player overlap is small (26 games), so this isn't a single-player artifact.
- **Early access (2):** Drop. 47% vs 52%, p=0.35. The only sub-signal is free early-access games (24%, n=29), which I found by searching subgroups and would not trust at this size.
- **Price $5–$20 (3):** Revise. The band weakens to 56% vs 49% (n=436, p=0.014), which wouldn't survive a search over many bands. "Paid at $5 or more" is more robust (58% vs 48%, n=487), though I chose that cutoff after seeing the data.
- **Single-player (4):** Drop. The 55% vs 23% gap is mostly the MMO effect. Among non-MMO games it is 53% vs 47% (n=53), not significant.
- **Steam Cloud (5):** Keep, with updated numbers (64% vs 44%, n=591, p≈2e-14). It holds within every release-year band and when controller support is held fixed.
- **Full controller support (6):** Keep, with updated numbers (59% vs 48%, n=450, p≈1e-4). It partly overlaps with Steam Cloud; among games without Steam Cloud the gap shrinks to about 5 points (47% vs 42%).

I kept my check scripts outside the data folder and didn't write any files there.

```json
{"decisions": [
  {"id": 1, "verdict": "revise", "reason": "The direction holds with a large gap, but the well-received rate for MMOs is about 18%, not 8%."},
  {"id": 2, "verdict": "drop", "reason": "The gap is 4.5 points (47% vs 52%) with p=0.35, so it is indistinguishable from chance."},
  {"id": 3, "verdict": "revise", "reason": "The $5–$20 band is weaker than reported (56% vs 49%, p=0.014); using price at or above $5 is more robust, though that cutoff was chosen after seeing the data."},
  {"id": 4, "verdict": "drop", "reason": "The single-player gap is almost entirely the MMO effect; among non-MMO games the difference is about 5 points and not significant."},
  {"id": 5, "verdict": "revise", "reason": "Steam Cloud holds strongly (64% vs 44%) and within every release-year band, but the rates are different from the analyst's."},
  {"id": 6, "verdict": "keep", "reason": "Controller support is associated with a higher rate (59% vs 48%, p≈1e-4), though the gap shrinks to about 5 points once Steam Cloud is held fixed."}
 ],
 "insights": [
  {"id": 1, "statement": "Massively multiplayer games are rarely well-received: about 18% reach 80% positive reviews, versus about 52% of other games.",
   "group": [["genre_massively_multiplayer", "==", 1]],
   "rate_in_group": 0.182, "rate_elsewhere": 0.524, "n_in_group": 44},
  {"id": 3, "statement": "Paid games priced at $5 or more are well-received about 58% of the time, versus about 48% of other games.",
   "group": [["price", ">=", 5]],
   "rate_in_group": 0.577, "rate_elsewhere": 0.484, "n_in_group": 487},
  {"id": 5, "statement": "Games listing Steam Cloud are well-received about 64% of the time, versus about 44% without it.",
   "group": [["cat_steam_cloud", "==", 1]],
   "rate_in_group": 0.636, "rate_elsewhere": 0.435, "n_in_group": 591},
  {"id": 6, "statement": "Games with full controller support are well-received about 59% of the time, versus about 48% without it.",
   "group": [["cat_full_controller_support", "==", 1]],
   "rate_in_group": 0.591, "rate_elsewhere": 0.481, "n_in_group": 450}
 ]}
```