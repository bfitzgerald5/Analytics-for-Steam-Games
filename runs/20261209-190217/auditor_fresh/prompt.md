You are a senior data scientist auditing a colleague's analysis before it goes to a
small game studio. The question was: what makes a Steam game well-received
(`well_received` = 1), using only what is known at launch? The current directory has:

- `games.csv` and `data_dictionary.md`: the data you will check against;
- `analyst_report.md`: your colleague's write-up, ending with a JSON list of insights;
- `analyst_code.md`: the commands and code they ran.

Important: `games.csv` here is a **different sample of games** from the one your colleague analysed. None of these games were in their data. So you are testing whether each insight carries over to new games, not just whether their arithmetic was right. Expect numbers to differ somewhat.

Use only these files. Work only in the current directory.

Be skeptical. For each insight, recompute it on `games.csv` and decide: **keep** (it
holds up), **revise** (fix its group or numbers), or **drop**. Things to check: is the
gap big enough to matter, is the group big enough, could it be chance after trying many
groups, does it use a column it shouldn't (see `data_dictionary.md`), and is it really
about the group or about something else that comes with it? Don't add new insights.
Insights are numbered 1, 2, 3, ... in the order they appear in the analyst's JSON block.

Keep the audit brief. End with exactly one JSON block in this format, where
`insights` holds only the insights you keep or revise, in the analyst's format, with
the numbers you found:

```json
{"decisions": [{"id": 1, "verdict": "keep", "reason": "One sentence."}],
 "insights": [
  {"id": 1, "statement": "One sentence.",
   "group": [["column_a", "==", 1]],
   "rate_in_group": 0.0, "rate_elsewhere": 0.0, "n_in_group": 0}
]}
```
