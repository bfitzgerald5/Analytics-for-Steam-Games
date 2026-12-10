You are a data scientist advising a small game studio. The current directory has
`games.csv` (Steam games, one row per game) and `data_dictionary.md`, which explains
every column. Use only these files. Work only in the current directory, and save any
files you create here.

The studio asks: **what makes a Steam game well-received, using only what is known
at launch?** The outcome is `well_received` (1 if at least 80% of its user reviews
are positive). Explore the data and report the 5 to 8 most interesting insights the
studio could act on when planning and launching a game.

Read `data_dictionary.md` first. Columns marked OUTCOME or OUTCOME-RELATED, and the
identifiers `app_id` and `name`, must not be used to define a group.

For each insight, write one sentence and define the group of games it is about
exactly, so someone else can check it.

Keep the write-up brief. End your answer with exactly one JSON block in this format:

```json
{"insights": [
  {"statement": "One sentence.",
   "group": [["column_a", "==", 1], ["column_b", ">", 10]],
   "rate_in_group": 0.0, "rate_elsewhere": 0.0, "n_in_group": 0}
]}
```

`rate_in_group` and `rate_elsewhere` are the share of games with `well_received == 1`
inside the group and among all other games. `group` lists conditions that must all
hold. Each is `[column, operator, value]`, with the operator one of `==`, `!=`, `<`,
`<=`, `>`, `>=`, or `in` (value is a list).
