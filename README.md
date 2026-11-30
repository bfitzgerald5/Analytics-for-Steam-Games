# Steam Games: Towards Agentic Data Science

Final project, Analytics track. Question: **what makes a Steam game well-received, using only what is known at launch?**
We have AI agents explore the data and fit a model, then check every claim they make on held-out games they never saw.

## Repo layout

```
prep_data.py          Step 1: load, fix columns, build features + outcome, split (run by us, not agents)
run_agents.py         Step 2-4: analyst / reviewer / auditor runs (coming next)
evaluate.py           Step 5: recheck every insight on holdout.csv, model test metrics (coming next)
prompts/              Agent prompts
runs/                 Every saved agent run
data/raw/             Raw download (not committed)
data/processed/       explore.csv, holdout.csv, data_dictionary.md, prep_report.json (not committed; recreate with prep_data.py)
developer_logs/       Exported Claude Code sessions (/export). Scrub keys and personal info first.
tests/                Fake raw file to test prep_data.py without the download
```

## Reproduce

1. Install: `pip install -r requirements.txt` (Python 3.10+)
2. Download the [Steam Games Dataset](https://www.kaggle.com/datasets/fronkongames/steam-games-dataset) from Kaggle and put `games.csv` in `data/raw/`.
3. Run: `python prep_data.py --raw data/raw/games.csv`

This writes `data/processed/explore.csv` and `holdout.csv` (a random 50/50 split, seed 42), plus a data dictionary and `prep_report.json`.
For a time-based holdout instead (train on games released before 2023, test on 2023 and later): `python prep_data.py --split time --cutoff-year 2023`.

## Data preparation decisions

- **Header bug.** In the raw CSV, `"DiscountDLC count"` is really two columns, so every column after it is shifted by one. `prep_data.py` splits the header and then checks that the platform flags hold booleans and that price is numeric, failing loudly if the columns are still shifted.
- **Sample.** Games released 2006 or later with at least 20 user reviews (positive + negative), one row per app id.
- **Outcome.** `positive_ratio` = positive / (positive + negative); `well_received` = 1 if `positive_ratio` >= 0.80 (where Steam's "Very Positive" label begins).
- **Leakage removed.** Columns measured after launch never reach the agents: estimated owners, peak CCU, review counts, recommendations, playtime, Metacritic and user scores, score rank, user tags, DLC count, current discount. `n_reviews` stays in the file as outcome-related and the dictionary tells agents not to use it as a predictor.
- **Features.** Release year/month/weekday, price, free flag, age gate, achievements, platforms, number of languages, store-page text length, screenshots, trailers, website, self-published, and 0/1 columns for every genre and category on at least 2% of games.

All settings can be changed with flags (`python prep_data.py -h`). Record any change here, since it changes every number downstream.

## Isolation rule

Agents get a folder containing only `explore.csv` and `data_dictionary.md`. They never see `holdout.csv`, this repo, or `prep_report.json`. Never run the agents we study from VS Code.

## Test without the real data

```
python tests/make_fake_raw.py
python prep_data.py --raw tests/fake_games.csv --out tests/out
```
