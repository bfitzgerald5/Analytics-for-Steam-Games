Audit of the seven insights on the new 1,500-game sample. Base rate is 54% well-received, with no duplicates or nulls. Every check below is stratified by release era (before vs. 2021+), since release year turned out to be the main confounder.

- **Insight 1 (recent releases):** Holds strongly, 66% vs 44%, with n=689. Caveat: the dataset only includes games with 20+ reviews, and `n_reviews` can't be used to test this.
- **Insight 2 (multi-platform):** Holds within each era (old: 53% vs 38%; recent: 77% vs 63%), so it isn't just a recency effect.
- **Insight 3 (recent multi-platform, "80%"):** Drop. The gap is additive, not an interaction. Multi-platform adds about 14–15 points in both eras, so the "51% for all others" baseline mostly reflects era. The recent-multi-platform rate here is 77%, not 80%.
- **Insight 4 (under $1):** Holds in both eras (old 36% vs 48%; recent 55% vs 69%). Free games alone are weaker (45% vs 55%, p≈0.01), and most sub-$1 paid games are $0.49 or $0.99.
- **Insight 5 (MMOs):** Holds, but the group is small (n=40) and the rate moved from 20% to 25%. It isn't just free-to-play: non-F2P MMOs are at 27% (n=22).
- **Insight 6 (in-app purchases):** Holds, but thin. The gap appears among paid games too (27% vs 55%, n=15), and among F2P games (32% vs 46%, n=22). Treat as a hypothesis.
- **Insight 7 (Steam Cloud):** Holds within each era (old: 51% vs 40%; recent: 77% vs 58%), though it co-occurs with multi-platform and polish. Treat as association.

Notes on the analyst's work: the report says "about 60 splits" were scanned, but the code tested every quantile threshold on every column, which is several hundred. The multiple-comparisons caveat is right, but the count is understated. I also wrote my check scripts to `/tmp/audit_scripts` rather than the working directory.

```json
{"decisions": [
 {"id": 1, "verdict": "keep", "reason": "Recent-release gap holds at 66% vs 44% (n=689), but it may partly reflect the 20-review minimum, which I cannot test without n_reviews."},
 {"id": 2, "verdict": "keep", "reason": "Multi-platform gap holds within both eras (old 53% vs 38%, recent 77% vs 63%), so it is not just a recency artifact."},
 {"id": 3, "verdict": "drop", "reason": "No interaction: the multi-platform gap is about the same in both eras, so the 80% vs 51% headline mostly reflects release year and the group is redundant with insights 1 and 2."},
 {"id": 4, "verdict": "keep", "reason": "Under-$1 games are well-received less often in both eras (42% vs 59%, n=423), though free games alone show a weaker gap and most of the group is $0.49 or $0.99 paid titles."},
 {"id": 5, "verdict": "keep", "reason": "MMOs are well-received 25% of the time (n=40), a gap that holds in both eras and is not explained by free-to-play, but the group is small and the rate moved from the report's 20%."},
 {"id": 6, "verdict": "keep", "reason": "In-app-purchase games are well-received 30% of the time (n=37), and the gap persists among paid games, but the sub-groups are very small (n=15 paid, n=22 F2P)."},
 {"id": 7, "verdict": "keep", "reason": "Steam Cloud games are well-received 65% vs 47% (n=566), with the gap present in both eras and among multi-platform games, but it co-occurs with polish and platform support so it is an association."}
],
 "insights": [
  {"id": 1, "statement": "Games released in 2021 or later are well-received more often than older games (66% vs 44%).",
   "group": [["release_year", ">=", 2021]],
   "rate_in_group": 0.662, "rate_elsewhere": 0.436, "n_in_group": 689},
  {"id": 2, "statement": "Games available on two or three platforms are well-received more often than single-platform games, and the gap holds within both older and recent releases.",
   "group": [["n_platforms", ">=", 2]],
   "rate_in_group": 0.617, "rate_elsewhere": 0.507, "n_in_group": 449},
  {"id": 4, "statement": "Games priced under $1 USD, including free games, are well-received less often than other games (42% vs 59%).",
   "group": [["price", "<", 1]],
   "rate_in_group": 0.423, "rate_elsewhere": 0.586, "n_in_group": 423},
  {"id": 5, "statement": "Massively multiplayer games are rarely well-received, with only 25% of them reaching the threshold; this is a small group (n=40).",
   "group": [["genre_massively_multiplayer", "==", 1]],
   "rate_in_group": 0.250, "rate_elsewhere": 0.548, "n_in_group": 40},
  {"id": 6, "statement": "Games with in-app purchases are well-received less often than games without them (30% vs 55%); this is a small group (n=37) and needs confirmation.",
   "group": [["cat_in_app_purchases", "==", 1]],
   "rate_in_group": 0.297, "rate_elsewhere": 0.546, "n_in_group": 37},
  {"id": 7, "statement": "Games that support Steam Cloud are well-received more often than games that do not (65% vs 47%), an association that holds within each release era.",
   "group": [["cat_steam_cloud", "==", 1]],
   "rate_in_group": 0.650, "rate_elsewhere": 0.473, "n_in_group": 566}
 ]}
```