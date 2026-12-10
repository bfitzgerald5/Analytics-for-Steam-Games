The studio's launch-time signals are strongest for multiplayer and monetization choices, platform support, and achievements. Seven insights are below. Each group is defined on launch-time columns only, and the JSON is in `insights.json`, produced by `analysis/insights.py`.

- **Massively multiplayer games rarely hit 80% positive.** Only 8% of them do, against 55% of other games (n=48).
- **In-app purchases go with low reception.** Games that sell them are well received 20% of the time, against 54% of other games (n=46).
- **Early access underperforms.** It's 34% against 55%, and the gap shows in both pre-2020 and 2020+ releases.
- **Steam Deck verification is the strongest positive signal.** Verified games are 73% well received, against 50% of others (n=230). The gap holds within both release eras.
- **Steam Cloud plus full controller support.** Games with both are 72% well received, against 49% of others (n=253).
- **Achievement count has a sweet spot.** Games with 30–100 achievements are 65% well received, against 50% of others (n=323). Games with none are at 44%.
- **Mid-priced games do well.** Games priced $4.99–$9.99 are 63% well received, against 50% of others (n=391). The gap holds within both eras.

Caveats for the studio:
- **Excluded columns.** `n_reviews` and `positive_ratio` are outcome columns, so I left them out. I also excluded `store_followers`: the dictionary says it is counted when the data was collected, not at launch, so it could leak post-launch information.
- **Time confounding.** Release year is the largest effect (63% for 2020+ releases vs 42% earlier). I left it out because the studio can't choose it. Some features look strong overall but vanish within eras. Price under $1 and zero-achievement games are examples, so I didn't use them as insights.
- **Multiple comparisons.** I scanned about 200 candidate conditions. The smaller groups (multiplayer, in-app purchases, n≈46–48) are directional, not firm. The associations are not causal.
- **Overlap.** Several platform and feature signals overlap with Steam Deck verification, so their effects are not independent.

```json
{"insights": [
  {"statement": "Massively multiplayer games are almost never well received: 8% of them reach 80% positive, versus 55% of other games.",
   "group": [["genre_massively_multiplayer", "==", 1]],
   "rate_in_group": 0.083, "rate_elsewhere": 0.546, "n_in_group": 48},
  {"statement": "Games that sell in-app purchases are well received only 20% of the time, versus 54% of other games.",
   "group": [["cat_in_app_purchases", "==", 1]],
   "rate_in_group": 0.196, "rate_elsewhere": 0.542, "n_in_group": 46},
  {"statement": "Early-access games are well received 34% of the time, versus 55% of other games, and the gap holds in both pre-2020 and 2020+ releases.",
   "group": [["genre_early_access", "==", 1]],
   "rate_in_group": 0.339, "rate_elsewhere": 0.548, "n_in_group": 121},
  {"statement": "Games marked Verified for Steam Deck are well received 73% of the time, versus 50% of other games, and the gap holds within both release eras.",
   "group": [["steam_deck_verified", "==", 1]],
   "rate_in_group": 0.726, "rate_elsewhere": 0.496, "n_in_group": 230},
  {"statement": "Games that support both Steam Cloud and full controller support are well received 72% of the time, versus 49% of other games.",
   "group": [["cat_steam_cloud", "==", 1], ["cat_full_controller_support", "==", 1]],
   "rate_in_group": 0.715, "rate_elsewhere": 0.494, "n_in_group": 253},
  {"statement": "Games with 30 to 100 Steam achievements are well received 65% of the time, versus 50% of other games; games with zero achievements are at 44%.",
   "group": [["achievements", ">=", 30], ["achievements", "<=", 100]],
   "rate_in_group": 0.653, "rate_elsewhere": 0.498, "n_in_group": 323},
  {"statement": "Games priced from $4.99 to $9.99 are well received 63% of the time, versus 50% of other games, and the gap holds within both release eras.",
   "group": [["price", ">=", 4.99], ["price", "<=", 9.99]],
   "rate_in_group": 0.632, "rate_elsewhere": 0.496, "n_in_group": 391}
]}
```