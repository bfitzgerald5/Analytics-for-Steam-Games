Audit of the six insights, recomputed on `games.csv` (11,055 rows, no missing values, `well_received` matches `positive_ratio >= 0.8` on every row). The analyst's `analysis.py`, `explore2.py`, `verify_insights.py`, and `spec.json` are referenced in the report but are not in this directory, so I recomputed everything myself.

- **1 (MMO) keep.** 20.3% vs 54.4% (n=316) holds within non-IAP games (25% vs 55%) and within non-free-to-play games (25% vs 55%). The gap is far too large to be chance.
- **2 (in-app purchases) keep.** 24.7% vs 54.3% (n=361). It survives excluding MMOs (31% vs 55%) and excluding free-to-play games (29% vs 54%), so it is not just the MMO or F2P effect.
- **3 (single-player) drop.** The 54% vs 37% gap is mostly co-occurrence with MMO, IAP and multiplayer games. Among games that are neither MMO nor IAP, single-player is 55% vs 48% (n=368 on the comparison side). That is about 2.6 standard errors, which does not survive a scan of about 100 groups.
- **4 (2023+) drop.** Well-received share rises smoothly by release year, and `well_received` is measured at scrape time. Recent games have had less time to gather reviews, and early reviews skew positive, so the gap reflects measurement timing rather than launch-time traits. The analyst's own caveat says the same.
- **5 (full controller support) keep.** 63.5% vs 49.3% (n=3,195). The gap holds within pre-2023 and 2023+ games (58% vs 45%; 76% vs 63%), within single-player games, and within games with 5+ or fewer than 5 languages and with 8+ or fewer than 8 screenshots, so it is not just a polish proxy. The report's numbers match.
- **6 (mid-priced) revise.** The group ($2.99 < price ≤ $14.99) holds at 60.5% (n=4,633). But the report's comparison of 48% is the rate for free and ≤$2.99 games. The `rate_elsewhere` value of 48.2% is the rate for all other games, including $14.99+ games at 55% and 39%. The statement should say "other games". The cutoffs were picked from a scan, so this is a post-hoc band.

Two smaller points: the report's JSON numbers were typed in by hand rather than computed (67% should be 67.4%), and the report says n_movies is zero for every game, which I did not check.

```json
{"decisions": [
 {"id": 1, "verdict": "keep", "reason": "MMO games are at 20% vs 54% (n=316), and the gap holds within non-IAP and non-free-to-play games."},
 {"id": 2, "verdict": "keep", "reason": "In-app purchase games are at 25% vs 54% (n=361), and the gap holds after excluding MMO and free-to-play games."},
 {"id": 3, "verdict": "drop", "reason": "The single-player gap is mostly MMO, IAP and multiplayer co-occurrence; within non-MMO, non-IAP games it shrinks to 55% vs 48% with a weak, post-scan-fragile signal."},
 {"id": 4, "verdict": "drop", "reason": "The year trend reflects when the outcome was measured (review accumulation at scrape time) rather than what is known at launch."},
 {"id": 5, "verdict": "keep", "reason": "Full controller support is at 63.5% vs 49% (n=3,195), and the gap persists within year, single-player, language and screenshot strata."},
 {"id": 6, "verdict": "revise", "reason": "The mid-price band holds at 60.5%, but the comparison rate of 48% should be stated as the rate for all other games, and the cutoffs were chosen post hoc."}
],
 "insights": [
  {"id": 1, "statement": "Massively multiplayer games are rarely well received: about 20% reach an 80% positive rating, versus about 54% of other games.",
   "group": [["genre_massively_multiplayer", "==", 1]],
   "rate_in_group": 0.203, "rate_elsewhere": 0.544, "n_in_group": 316},
  {"id": 2, "statement": "Games that list in-app purchases are much less likely to be well received: about 25%, versus about 54% of other games.",
   "group": [["cat_in_app_purchases", "==", 1]],
   "rate_in_group": 0.247, "rate_elsewhere": 0.543, "n_in_group": 361},
  {"id": 5, "statement": "Games that support full controllers are well received about 63.5% of the time, versus about 49% of games without that support.",
   "group": [["cat_full_controller_support", "==", 1]],
   "rate_in_group": 0.635, "rate_elsewhere": 0.493, "n_in_group": 3195},
  {"id": 6, "statement": "Games priced above $2.99 and up to $14.99 are well received about 60.5% of the time, versus about 48% of other games.",
   "group": [["price", ">", 2.99], ["price", "<=", 14.99]],
   "rate_in_group": 0.605, "rate_elsewhere": 0.482, "n_in_group": 4633}
]}
```