Seven insights below, all from `games.csv` (1,500 games, 53.1% well-received). Each is an association, not a causal effect.

1. **Steam Deck verification** goes with a higher rate: 73% of verified games are well-received vs 50% of others (n=230). It holds within both older and recent releases. Verification may come after launch, so treat it as a signal rather than a launch decision.
2. **Steam Cloud support** goes with a higher rate: 66% vs 46% (n=571). It also holds within both release eras.
3. **Not single-player** games do much worse: 23% well-received vs 55% for single-player games (n=86).
4. **Early Access** games do worse: 34% vs 55% (n=121).
5. **In-app purchases** go with the lowest rate of any group here: 20% vs 54% (n=46).
6. **No achievements** goes with a lower rate: 44% vs 57% (n=485). The gap is smaller in recent releases (52% vs 69%).
7. **Release in 2023 or later** goes with a higher rate: 68% vs 48% (n=377). This is a market-timing trend, not something the studio controls.

Choices I made:
- I excluded `store_followers`. The dictionary says it was counted at collection time, so it reflects post-launch popularity and would leak the outcome.
- I did not use `n_reviews` or `positive_ratio`, per the dictionary.
- Massively multiplayer games had the lowest rate (8%, n=48) but overlap heavily with the non-single-player group, so I left them out of the list.

Files saved in the working directory: `explore.py`, `explore2.py`, `explore3.py`, `explore4.py` (exploration), and `insights.py`, which computes the rates from the group definitions.

```json
{"insights": [
  {"statement": "Steam Deck verified games are well-received far more often (about 73%) than other games (about 50%).", "group": [["steam_deck_verified", "==", 1]], "rate_in_group": 0.726, "rate_elsewhere": 0.496, "n_in_group": 230},
  {"statement": "Games that support Steam Cloud are well-received more often (about 66%) than those without it (about 46%).", "group": [["cat_steam_cloud", "==", 1]], "rate_in_group": 0.655, "rate_elsewhere": 0.455, "n_in_group": 571},
  {"statement": "Games without the single-player category are well-received far less often (about 23%) than single-player games (about 55%).", "group": [["cat_single_player", "==", 0]], "rate_in_group": 0.233, "rate_elsewhere": 0.55, "n_in_group": 86},
  {"statement": "Early Access games are well-received much less often (about 34%) than other games (about 55%).", "group": [["genre_early_access", "==", 1]], "rate_in_group": 0.339, "rate_elsewhere": 0.548, "n_in_group": 121},
  {"statement": "Games with in-app purchases are well-received much less often (about 20%) than other games (about 54%).", "group": [["cat_in_app_purchases", "==", 1]], "rate_in_group": 0.196, "rate_elsewhere": 0.542, "n_in_group": 46},
  {"statement": "Games with no Steam achievements are well-received less often (about 44%) than games with achievements (about 57%).", "group": [["achievements", "==", 0]], "rate_in_group": 0.441, "rate_elsewhere": 0.574, "n_in_group": 485},
  {"statement": "Games released in 2023 or later are well-received more often (about 68%) than earlier releases (about 48%), a market-timing trend rather than a design lever.", "group": [["release_year", ">=", 2023]], "rate_in_group": 0.679, "rate_elsewhere": 0.482, "n_in_group": 377}
]}
```