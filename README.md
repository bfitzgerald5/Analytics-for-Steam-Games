# Steam Games: Towards Agentic Data Science

Final project, Analytics track. Question: **what makes a Steam game well-received, using only what is known at launch?**
We have AI agents explore the data and fit a model, then check every claim they make on held-out games they never saw.

## Repo layout

```
prep_data.py          Step 1: load, fix columns, build features + outcome, split (run by us, not agents)
run_agents.py         Step 2-3: analyst, then auditor (fresh-data and same-data conditions)
evaluate.py           Step 4: recheck every insight on holdout.csv, compare the two auditors
prompts/              Agent prompts (analyst.md, auditor.md)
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

## Our agents, and our change to the demo

Two agents, like the demo's analyst and reviewer:

- **analyst** explores the data and reports 5-8 insights about which games are well-received, each with an exact group definition.
- **auditor** rechecks each insight and decides keep, revise or drop.

**The change we test:** the demo's reviewer checks the analyst's work on the *same* data. Our auditor checks it on *fresh* data.
`run_agents.py` splits `explore.csv` 50/50 (seed 42) into part A and part B:

| agent | sees |
|---|---|
| analyst | part A |
| auditor_fresh (our change) | part B: games the analyst never saw |
| auditor_same (control, like the demo) | part A |

Both auditors review the same analyst report. `evaluate.py` then checks every insight on `holdout.csv`, which no agent sees. An insight **holds up** if its gap points the claimed way on the holdout, is at least 3 percentage points, and passes a one-sided z-test (p < 0.05). Insights that use outcome columns count as failures. We compare the share of kept insights that hold up for: no audit, the fresh auditor and the same-data auditor.

## Run the agents

From a regular terminal (not inside VS Code), with Claude Code installed and logged in:

```
python run_agents.py          # analyst + both auditors, then evaluate
python evaluate.py            # re-score every run in runs/, plus a pooled summary
```

Defaults: `claude-haiku-5-5`, $0.30 cap per agent. A stronger model: `MODEL=claude-sonnet-5-5 BUDGET=1 python run_agents.py`.
Run it several times (5+): one run gives only 5-8 insights, too few to compare the auditors.

## Data preparation decisions

- **Header bug.** In the raw CSV, `"DiscountDLC count"` is really two columns, so every column after it is shifted by one. `prep_data.py` splits the header and then checks that the platform flags hold booleans and that price is numeric, failing loudly if the columns are still shifted.
- **Sample.** Games released 2006 or later with at least 20 user reviews (positive + negative), one row per app id.
- **Outcome.** `positive_ratio` = positive / (positive + negative); `well_received` = 1 if `positive_ratio` >= 0.80 (where Steam's "Very Positive" label begins).
- **Leakage removed.** Columns measured after launch never reach the agents: estimated owners, peak CCU, review counts, recommendations, playtime, Metacritic and user scores, score rank, user tags, DLC count, current discount. `n_reviews` stays in the file as outcome-related and the dictionary tells agents not to use it as a predictor.
- **Features.** Release year/month/weekday, price, free flag, age gate, achievements, platforms, number of languages, store-page text length, screenshots, trailers, website, self-published, and 0/1 columns for every genre and category on at least 2% of games.

All settings can be changed with flags (`python prep_data.py -h`). Record any change here, since it changes every number downstream.

## Isolation rule

Each agent gets a fresh temporary folder containing only its part of `explore.csv` (as `games.csv`) and `data_dictionary.md`; the auditor also gets the analyst's report and code. No agent sees `holdout.csv`, this repo, or `prep_report.json`. Never run the agents we study from VS Code.

## Test without the real data

```
python tests/make_fake_raw.py
python prep_data.py --raw tests/fake_games.csv --out tests/out
```
