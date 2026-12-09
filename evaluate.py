"""
Check every insight on holdout.csv, which no agent ever saw.

    python evaluate.py              # every run in runs/, plus a pooled summary
    python evaluate.py runs/2026... # one or more runs

For each insight the analyst reported, the table shows the group's well-received
rate vs. everyone else's on:
  part A    the analyst's data
  part B    the fresh auditor's data (games the analyst never saw)
  holdout   games NO agent saw: the final judge

  holds up  yes if, on the holdout, the gap points the way the insight claims, is at
            least MIN_GAP (3 percentage points), and is unlikely to be chance
            (one-sided two-proportion z-test, p < 0.05, at least 30 games in the group).
            The size rule matters: with ~22,000 holdout games, tiny gaps pass the test.
  fresh     the fresh-data auditor's verdict (keep / revise / drop)   <- our change
  same      the same-data auditor's verdict, like the demo's reviewer <- control

A revised insight gets its own row (`3r-fresh`, `3r-same`), checked as revised.
A `!` after the insight means its group uses a column agents were told not to use
(an outcome or identifier). Those count as "no (leak)": they may be true on the
holdout, but a studio can't know them at launch.

The question: do the insights an auditor keeps hold up on the holdout more often
than the analyst's full list, and does the fresh-data auditor do better than the
same-data one? Each run's rows are also saved to runs/<timestamp>/evaluation.csv.
"""

import json
import math
import re
import sys
from pathlib import Path

import pandas as pd

from run_agents import PROCESSED, explore_parts

HERE = Path(__file__).parent
OUTCOME = "well_received"
MIN_GAP = 0.03
MIN_N = 30
FORBIDDEN = {"well_received", "positive_ratio", "n_reviews", "app_id", "name"}
CONDITIONS = ["fresh", "same"]
OPS = {"==": lambda s, v: s == v, "!=": lambda s, v: s != v, "<": lambda s, v: s < v,
       "<=": lambda s, v: s <= v, ">": lambda s, v: s > v, ">=": lambda s, v: s >= v,
       "in": lambda s, v: s.isin(v if isinstance(v, list) else [v])}


def last_json(path):
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    blocks = re.findall(r"```json\s*(\{.*?\})\s*```", text, re.S)
    try:
        return json.loads(blocks[-1]) if blocks else {}
    except json.JSONDecodeError:
        return {}


def in_group(df, group):
    """True for games that meet every condition. None if the group can't be checked."""
    mask = pd.Series(True, index=df.index)
    try:
        for col, op, val in group:
            mask &= OPS[op](df[col], val)
    except (KeyError, TypeError, ValueError):
        return None
    return mask


def rates(df, mask):
    inside, outside = df.loc[mask, OUTCOME], df.loc[~mask, OUTCOME]
    return (len(inside), inside.mean() if len(inside) else float("nan"),
            len(outside), outside.mean() if len(outside) else float("nan"))


def holds_up(n1, p1, n2, p2, sign):
    if n1 < MIN_N or n2 < MIN_N or sign * (p1 - p2) < MIN_GAP:
        return False
    pooled = (n1 * p1 + n2 * p2) / (n1 + n2)
    se = math.sqrt(pooled * (1 - pooled) * (1 / n1 + 1 / n2)) or float("inf")
    z = sign * (p1 - p2) / se
    return 0.5 * math.erfc(z / math.sqrt(2)) < 0.05


def check(insight, data):
    """data: {'part A': df, 'part B': df, 'holdout': df}."""
    group = insight.get("group") or []
    cols = {c[0] for c in group if isinstance(c, (list, tuple)) and c}
    row = {"insight": (insight.get("statement") or "")[:46] + (" !" if cols & FORBIDDEN else "")}
    masks = {k: in_group(d, group) for k, d in data.items()}
    if not group or any(m is None for m in masks.values()):
        return {**row, "n (A)": "", "part A": "can't check", "part B": "", "holdout": "",
                "gap (holdout)": "", "holds up": "no"}
    r = {k: rates(data[k], m) for k, m in masks.items()}
    na, pa, _, qa = r["part A"]
    claimed = (insight.get("rate_in_group") or 0) - (insight.get("rate_elsewhere") or 0)
    sign = 1 if (claimed or pa - qa) >= 0 else -1
    fmt = lambda k: f"{r[k][1]:.0%} vs {r[k][3]:.0%}" if r[k][0] else "no games"
    nh, ph, mh, qh = r["holdout"]
    return {**row, "n (A)": na, "part A": fmt("part A"), "part B": fmt("part B"),
            "holdout": fmt("holdout"),
            "gap (holdout)": f"{ph - qh:+.1%}" if nh else "",
            "holds up": "no (leak)" if cols & FORBIDDEN
                        else "yes" if holds_up(nh, ph, mh, qh, sign) else "no"}


def score_run(folder, data):
    analyst = last_json(folder / "analyst" / "report.md").get("insights", [])
    print(f"=== {folder.name}")
    if not analyst:
        print("No insights found in analyst/report.md.\n")
        return []

    audits = {}
    for cond in CONDITIONS:
        if (folder / f"auditor_{cond}" / "report.md").exists():
            rep = last_json(folder / f"auditor_{cond}" / "report.md")
            audits[cond] = ({d.get("id"): d.get("verdict", "?") for d in rep.get("decisions", [])},
                            {i.get("id"): i for i in rep.get("insights", [])})

    rows = []
    for k, ins in enumerate(analyst, 1):
        row = {"run": folder.name, "#": str(k), **check(ins, data)}
        for cond in CONDITIONS:
            row[cond] = audits[cond][0].get(k, "-") if cond in audits else "-"
        rows.append(row)
    for cond in audits:
        verdicts, revised = audits[cond]
        for k in range(1, len(analyst) + 1):
            if verdicts.get(k) == "revise" and k in revised:
                rows.append({"run": folder.name, "#": f"{k}r-{cond}", **check(revised[k], data),
                             **{c: ("(revised)" if c == cond else "") for c in CONDITIONS}})

    table = pd.DataFrame(rows).drop(columns="run").astype(object).fillna("")
    print(table.to_string(index=False))
    pd.DataFrame(rows).to_csv(folder / "evaluation.csv", index=False)
    print()
    summarize(rows, list(audits))
    print()
    return rows


def final_list(rows, cond):
    """What an auditor passes on: kept originals plus its revised versions."""
    return [r for r in rows if r.get(cond) in ("keep", "(revised)")]


def summarize(rows, conds):
    original = [r for r in rows if "r" not in r["#"]]
    good = sum(r["holds up"] == "yes" for r in original)

    def line(label, rs, extra=""):
        n, h = len(rs), sum(r["holds up"] == "yes" for r in rs)
        share = f"{h / n:.0%}" if n else "-"
        print(f"  {label:<28} {n:>3} insights, {h:>3} hold up on holdout ({share}){extra}")

    line("Analyst (no audit)", original)
    for cond in conds:
        dropped_good = sum(r["holds up"] == "yes" and r[cond] == "drop" for r in original)
        kept_bad = sum(r["holds up"] != "yes" and r[cond] == "keep" for r in original)
        name = "fresh data (ours)" if cond == "fresh" else "same data (demo)"
        line(f"Auditor, {name}", final_list(rows, cond),
             f"; dropped {dropped_good}/{good} good, kept {kept_bad} bad")


def main():
    a, b = explore_parts()
    holdout = pd.read_csv(PROCESSED / "holdout.csv")
    data = {"part A": a, "part B": b, "holdout": holdout}
    folders = [Path(p) for p in sys.argv[1:]] or sorted(
        p.parent.parent for p in (HERE / "runs").glob("*/analyst/report.md"))
    if not folders:
        print("No runs yet. Try: python run_agents.py")
        return
    pd.set_option("display.width", 250)
    pd.set_option("display.max_colwidth", 50)
    all_rows = []
    for f in folders:
        all_rows += score_run(f, data)
    if len(folders) > 1 and all_rows:
        print(f"=== All {len(folders)} runs pooled")
        conds = [c for c in CONDITIONS if any(r[c] not in ("-", "") for r in all_rows)]
        summarize(all_rows, conds)


if __name__ == "__main__":
    main()
