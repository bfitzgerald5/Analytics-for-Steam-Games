The analyst's arithmetic reproduces on the new sample (11,055 games, no nulls, `well_received` matches `positive_ratio >= 0.8` in every row, base rate 53.3%). None of the group effects was caused by `n_reviews` or `positive_ratio`. All the gaps are far beyond what chance would produce after roughly 150 screened conditions (p < 1e-11), so the question is which groups are described correctly.

**Findings by insight**

- **1 (MMO):** Holds. The gap is large and stable across release-year bands and within both free and paid games.
- **2 (In-app purchases):** Holds, but most of the gap is among free-to-play titles. Among paid games the gap is smaller (38.7% vs 53.5%, n=137), so the write-up should not imply it is a free-to-play effect.
- **3 (Custom volume controls):** Holds, including among single-player games. Only 24 games in the 2006–2015 band have the feature, so the early-year check is thin.
- **4 (Steam Cloud):** Holds in every release-year band (gap about +0.16, +0.19, +0.12). It disappears for free games (55% vs 53%), so this is an association with paid, polished titles rather than a universal effect.
- **5 (Linux):** The group is the wrong one. Every Linux game in this sample has two or more platforms, and within multi-platform games, Linux adds nothing (62.0% vs 61.2%). The real signal is multi-platform availability.
- **6 ($5–$10):** The specific band is not special. Prices of $2–$5 (57.8%) and $10–$20 (58.6%) look the same as $5–$10 (60.4%). Within release-year bands, the gap is about +0.11 before 2020 but only about +0.04 in 2020 and later. "Priced at $2 or more" is the more defensible group.
- **7 (Release year ≥ 2020):** The trend is real, but the claim that "older benchmarks may understate reception" is an inference the data cannot support. Newer games also have fewer reviews (median 86 vs 137), so their `positive_ratio` is less settled at scrape time. The statement should be descriptive and year-matched comparisons recommended.

Note on scope: my checks ran in a temporary directory outside the working folder. I have deleted it, and nothing in the working directory was changed.

```json
{"decisions": [
 {"id": 1, "verdict": "keep", "reason": "MMO games are well-received far less often (19.5% vs 54.2%, n=297), holding in every release-year band and in both free and paid games."},
 {"id": 2, "verdict": "revise", "reason": "The 29% vs 54% gap is real but concentrated in free-to-play titles, so the statement should note that it is weaker among paid games (39% vs 54%)."},
 {"id": 3, "verdict": "keep", "reason": "Custom volume controls go with 73% vs 53% reception (n=378), holding in the 2020+ band (76% vs 61%) and among single-player games, with a very large p-value."},
 {"id": 4, "verdict": "keep", "reason": "Steam Cloud games are well-received 63% vs 47% (n=4205), holding in all three release-year bands, though the gap vanishes for free games."},
 {"id": 5, "verdict": "revise", "reason": "Linux is a proxy for multi-platform availability (all Linux games here have 2+ platforms, and Linux adds nothing within multi-platform games), so the group should be n_platforms >= 2."},
 {"id": 6, "verdict": "revise", "reason": "The $5–$10 band is not distinct from neighbouring prices, and the gap shrinks to about 4 points in 2020+; the defensible group is price of $2 or more."},
 {"id": 7, "verdict": "revise", "reason": "The release-year trend is real, but the claim that older benchmarks mislead is unsupported and the trend may partly reflect review accumulation, so the statement should be descriptive and advise year-matched comparisons."}
],
 "insights": [
  {"id": 1, "statement": "Massively multiplayer games are well-received only 20% of the time, versus 54% of other games.",
   "group": [["genre_massively_multiplayer", "==", 1]],
   "rate_in_group": 0.195, "rate_elsewhere": 0.542, "n_in_group": 297},
  {"id": 2, "statement": "Games that list in-app purchases are well-received only 29% of the time, versus 54% of other games; the gap is much larger among free-to-play titles (22% vs 54%) than among paid ones (39% vs 54%).",
   "group": [["cat_in_app_purchases", "==", 1]],
   "rate_in_group": 0.290, "rate_elsewhere": 0.541, "n_in_group": 334},
  {"id": 3, "statement": "Games with custom volume controls are well-received 73% of the time, versus 53% of other games.",
   "group": [["cat_custom_volume_controls", "==", 1]],
   "rate_in_group": 0.728, "rate_elsewhere": 0.526, "n_in_group": 378},
  {"id": 4, "statement": "Games that support Steam Cloud are well-received 63% of the time, versus 47% of games without it; the gap disappears for free games.",
   "group": [["cat_steam_cloud", "==", 1]],
   "rate_in_group": 0.630, "rate_elsewhere": 0.474, "n_in_group": 4205},
  {"id": 5, "statement": "Games available on two or more platforms are well-received 62% of the time, versus 50% of single-platform games.",
   "group": [["n_platforms", ">=", 2]],
   "rate_in_group": 0.617, "rate_elsewhere": 0.499, "n_in_group": 3179},
  {"id": 6, "statement": "Games priced at $2 or more are well-received 59% of the time, versus 46% of cheaper or free games; the gap is smaller in 2020 and later releases.",
   "group": [["price", ">=", 2]],
   "rate_in_group": 0.585, "rate_elsewhere": 0.460, "n_in_group": 6456},
  {"id": 7, "statement": "Games released in 2020 or later are well-received 62% of the time, versus 44% of earlier games; compare new games with release-year-matched benchmarks, since review accumulation may also contribute.",
   "group": [["release_year", ">=", 2020]],
   "rate_in_group": 0.615, "rate_elsewhere": 0.438, "n_in_group": 5950}
]}
```