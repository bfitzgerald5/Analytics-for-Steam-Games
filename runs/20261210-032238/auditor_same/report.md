## Audit summary

I recomputed all six insights on `games.csv` (N=1,500, base rate 53.1%). Four hold up as written. Two need revision: the price band and the single-player comparison.

- **MMO and early access** hold up. The gaps are far beyond chance, and early access stays low within paid and free games alike.
- **Price** is revised. The $20 ceiling isn't supported. Price ≥ $5 gives 62% vs 49% (n=495), and games at $20+ are also high (65%, n=31). The band was picked from a search over many cutoffs.
- **Single-player** is revised. The 23% comparison is 86 games, and most of them are MMOs. Excluding MMOs from the comparison, the rate is 33% (n=57). The gap is smaller but still present.
- **Steam Cloud and full controller support** hold up after controlling for single-player. Cloud is 66% vs 48% within single-player games, and controller is 67% vs 50%. Both gaps are large enough to survive the many-groups search.

The report's `store_followers` and `steam_deck_verified` exclusions are correct. `n_reviews` is outcome-related and wasn't used.

```json
{"decisions": [
 {"id": 1, "verdict": "keep", "reason": "Only 4 of 48 MMOs (8%) reach 80% positive vs 55% elsewhere, far beyond chance, and the gap holds among both free (4%) and paid (15%) MMOs; the group is small but the effect is large."},
 {"id": 2, "verdict": "keep", "reason": "Early access is 34% vs 55% (n=121) and the gap persists among paid games (40% vs 55%) and free games (11% vs 51%), so price doesn't explain it."},
 {"id": 3, "verdict": "revise", "reason": "The $20 ceiling is unsupported: price >= $5 gives 62% vs 49% (n=495), and $20+ is also high (65%, n=31), so the band was an arbitrary cut from a many-cutoff search."},
 {"id": 4, "verdict": "revise", "reason": "The comparison group is only 86 games, mostly MMOs; excluding MMOs from it, the gap narrows to 55% vs 33% (n=57), so the size is overstated."},
 {"id": 5, "verdict": "keep", "reason": "Cloud is 66% vs 46% (n=571) and still 66% vs 48% within single-player games, so it isn't only the single-player effect."},
 {"id": 6, "verdict": "keep", "reason": "Full controller is 66% vs 48% (n=434) and still 67% vs 50% within single-player games; it is post-launch-independent, unlike Steam Deck verification, which was correctly excluded."}
],
 "insights": [
  {"id": 1, "statement": "Massively multiplayer games are rarely well-received: about 8% reach 80% positive reviews, versus about 55% of other games.",
   "group": [["genre_massively_multiplayer", "==", 1]],
   "rate_in_group": 0.0833, "rate_elsewhere": 0.5461, "n_in_group": 48},
  {"id": 2, "statement": "Early-access games are well-received less often (about 34%) than other games (about 55%), and the gap holds among paid games.",
   "group": [["genre_early_access", "==", 1]],
   "rate_in_group": 0.3388, "rate_elsewhere": 0.5482, "n_in_group": 121},
  {"id": 3, "statement": "Paid games priced at $5 or more are well-received about 62% of the time, versus about 49% of games under $5 (including free games).",
   "group": [["price", ">=", 5]],
   "rate_in_group": 0.6222, "rate_elsewhere": 0.4866, "n_in_group": 495},
  {"id": 4, "statement": "Single-player-tagged games are well-received about 55% of the time, versus about 23% of games without that tag; that comparison group is small (86 games) and mostly MMOs, and against non-MMO games the gap is smaller (about 33%).",
   "group": [["cat_single_player", "==", 1]],
   "rate_in_group": 0.5495, "rate_elsewhere": 0.2326, "n_in_group": 1414},
  {"id": 5, "statement": "Games listing Steam Cloud are well-received about 66% of the time, versus about 46% without it, and the gap holds within single-player games.",
   "group": [["cat_steam_cloud", "==", 1]],
   "rate_in_group": 0.655, "rate_elsewhere": 0.4553, "n_in_group": 571},
  {"id": 6, "statement": "Games with full controller support are well-received about 66% of the time, versus about 48% without it, and the gap holds within single-player games.",
   "group": [["cat_full_controller_support", "==", 1]],
   "rate_in_group": 0.6613, "rate_elsewhere": 0.4784, "n_in_group": 434}
]}
```