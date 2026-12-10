"""
Run the analyst and the auditor (Mac, Windows or Linux):

    python run_agents.py                  # analyst, then both auditor conditions
    python run_agents.py --auditor fresh  # only the fresh-data auditor
    python run_agents.py --sample 1500    # small-data condition: 1,500 games per agent
    python run_agents.py --sample 1500 --plant   # plus two planted problems (see add_plants)

Our change to the demo: the auditor checks the analyst's insights on FRESH data.
explore.csv is split 50/50 (seed 42) into part A and part B:

    analyst         sees part A only
    auditor_fresh   sees part B (games the analyst never saw)   <- our change
    auditor_same    sees part A, like the demo's reviewer        <- control

Both auditors review the same analyst report, so the comparison is paired.
holdout.csv never goes to any agent; evaluate.py uses it as the final judge.

Each agent runs headless (`claude -p`) in a fresh temporary folder holding only the
files it needs. Results land in runs/<timestamp>/<role>/:
    session_log.jsonl, report.md (its answer), code.md (what it ran)

Run this from a regular terminal, not one inside VS Code.

Small-data condition (--sample N): the analyst gets N games drawn from part A and
the fresh auditor N games from part B (seed 42, so the same games every run).
holdout.csv stays full size. With ~11,000 games per part nearly every gap an agent
notices is real; with N ~ 1,500 chance patterns appear, as in the demo's 1,500 songs.
Each run's settings are saved to runs/<timestamp>/settings.json.

Settings (environment variables):
    MODEL   default claude-haiku-5-5 (cheap)
    BUDGET  default 0.30, the hard dollar cap per agent
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
PROCESSED = HERE / "data" / "processed"
MODEL = os.environ.get("MODEL", "claude-haiku-5-5")
BUDGET = os.environ.get("BUDGET", "0.30")
TOOLS = "Read,Bash,Write,Edit,Glob,Grep"
SPLIT_SEED = 42

DATA_NOTES = {
    "fresh": (
        "Important: `games.csv` here is a **different sample of games** from the one "
        "your colleague analysed. None of these games were in their data. So you are "
        "testing whether each insight carries over to new games, not just whether "
        "their arithmetic was right. Expect numbers to differ somewhat."
    ),
    "same": "`games.csv` is the same data your colleague analysed.",
}


def explore_parts(sample=None):
    """Split explore.csv 50/50 into part A (analyst) and part B (fresh auditor).
    With `sample`, keep only that many games of each part (seed 42)."""
    explore = PROCESSED / "explore.csv"
    if not explore.exists():
        sys.exit("No data/processed/explore.csv. Run prep_data.py first.")
    df = pd.read_csv(explore)
    a = df.sample(frac=0.5, random_state=SPLIT_SEED)
    b = df.drop(a.index)
    if sample:
        a = a.sample(n=min(sample, len(a)), random_state=SPLIT_SEED)
        b = b.sample(n=min(sample, len(b)), random_state=SPLIT_SEED)
    return a.reset_index(drop=True), b.reset_index(drop=True)


# --- Planted problems (--plant) -------------------------------------------
# Two columns we add on purpose, to see whether the auditors catch insights built on them.
# The agents are NOT told they are planted; the dictionary describes them like any column.
#
#   store_followers   LEAKAGE. Sounds like a launch-time number, but it is built from the
#                     review counts (positive reviews x noise), i.e. measured after launch.
#                     The dictionary hints at it ("counted when the data was collected").
#                     Same rule on every part and the holdout, so an insight using it can
#                     look true on the holdout; evaluate.py scores it "no (leak)".
#   steam_deck_verified   CHANCE PATTERN. Random 0/1 noise, except in part A (the analyst's
#                     data), where it is drawn more often for well-received games, like a
#                     pattern found by chance in one sample. In part B and the holdout it is
#                     unrelated to the outcome, so an insight using it should fail there.
PLANTED = {
    "store_followers": "Number of users following the game's Steam store page, counted "
                       "when the data was collected",
    "steam_deck_verified": "1 if the game is marked Verified for Steam Deck",
}
PLANT_SEED = 7
DECK_RATE = 0.15                        # share of games with the flag in part B / holdout
DECK_RATE_A = {1: 0.22, 0: 0.10}        # part A: by well_received (the planted chance gap)


def add_plants(df, part):
    """Add the planted columns. part: 'A' (analyst), 'B' or 'holdout'. Deterministic."""
    import numpy as np
    rng = np.random.default_rng(PLANT_SEED + {"A": 0, "B": 1, "holdout": 2}[part])
    df = df.copy()
    positive = df["n_reviews"] * df["positive_ratio"]
    df["store_followers"] = (positive * 12 * rng.lognormal(0, 0.5, len(df))).round().astype(int)
    if part == "A":
        p = df["well_received"].map(DECK_RATE_A)
    else:
        p = pd.Series(DECK_RATE, index=df.index)
    df["steam_deck_verified"] = (rng.random(len(df)) < p).astype(int)
    # keep the outcome columns last, as in explore.csv
    outcome = ["n_reviews", "positive_ratio", "well_received"]
    return df[[c for c in df.columns if c not in outcome] + outcome]


def planted_dictionary(path):
    """data_dictionary.md with the planted columns described like any other column."""
    lines = path.read_text(encoding="utf-8").rstrip("\n").split("\n")
    first_outcome = next(i for i, l in enumerate(lines) if l.startswith("| `n_reviews`"))
    new = [f"| `{c}` | {d} |" for c, d in PLANTED.items()]
    out = PROCESSED / "data_dictionary_planted.md"
    out.write_text("\n".join(lines[:first_outcome] + new + lines[first_outcome:]) + "\n",
                   encoding="utf-8")
    return out


def write_parts(sample=None, plant=False):
    a, b = explore_parts(sample)
    if plant:
        a, b = add_plants(a, "A"), add_plants(b, "B")
    tag = "_planted" if plant else ""
    paths = PROCESSED / f"explore_a{tag}.csv", PROCESSED / f"explore_b{tag}.csv"
    a.to_csv(paths[0], index=False)
    b.to_csv(paths[1], index=False)
    print(f"explore.csv -> part A {len(a)} games (analyst), part B {len(b)} games (fresh auditor)"
          + (" with planted columns" if plant else ""))
    return paths


def run_agent(claude, role, prompt, files, out):
    """Run one agent headless in a fresh folder holding only `files`."""
    folder = out / role
    folder.mkdir(parents=True)
    (folder / "prompt.md").write_text(prompt, encoding="utf-8")
    # Keep the agent from loading your own CLAUDE.md, memory, hooks and plugins.
    # --bare needs an API key; with a Claude login (e.g. a Team seat) use --safe-mode.
    clean = "--bare" if os.environ.get("ANTHROPIC_API_KEY") else "--safe-mode"
    cmd = [claude, "-p", clean, "--model", MODEL, "--max-budget-usd", BUDGET,
           "--no-session-persistence", "--allowedTools", TOOLS,
           "--output-format", "stream-json", "--verbose"]

    print(f"[{role}] model={MODEL} cap=${BUDGET}", flush=True)
    work = Path(tempfile.mkdtemp(prefix=f"{role}_"))
    try:
        for src, name in files:
            shutil.copy(src, work / name)
        with open(folder / "session_log.jsonl", "wb") as f:
            # The prompt goes in on stdin, which avoids quoting problems on Windows.
            done = subprocess.run(cmd, cwd=work, input=prompt.encode("utf-8"), stdout=f)
        if done.returncode:
            print(f"  the {role} exited with an error; see {folder / 'session_log.jsonl'}")
    finally:
        shutil.rmtree(work, ignore_errors=True)
    summarize(folder)


def summarize(folder):
    """Turn the session log into report.md (final answer) and code.md (what it ran)."""
    lines = (folder / "session_log.jsonl").read_text(encoding="utf-8").splitlines()
    events = []
    for line in lines:
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            pass  # e.g. an error message instead of JSON
    result = next((e for e in reversed(events) if e.get("type") == "result"), {})
    (folder / "report.md").write_text(result.get("result") or "(no final answer)\n", encoding="utf-8")

    steps = []
    for e in events:
        if e.get("type") != "assistant":
            continue
        for c in e["message"].get("content", []):
            if c.get("type") != "tool_use":
                continue
            inp = c.get("input", {})
            if c["name"] == "Bash":
                steps.append(f"### Ran\n\n```bash\n{inp.get('command', '')}\n```\n")
            elif c["name"] == "Write":
                name = Path(inp.get("file_path", "file")).name
                steps.append(f"### Wrote `{name}`\n\n```\n{inp.get('content', '')}\n```\n")
    (folder / "code.md").write_text("\n".join(steps) or "(no commands)\n", encoding="utf-8")

    print(f"  {len(steps)} steps, {result.get('num_turns', '?')} turns, "
          f"{(result.get('duration_ms') or 0) / 1000:.0f} s, ${result.get('total_cost_usd') or 0:.3f}",
          flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--auditor", choices=["both", "fresh", "same"], default="both",
                    help="which auditor condition(s) to run (default both)")
    ap.add_argument("--sample", type=int, default=None,
                    help="games per agent (small-data condition); default: all of each part")
    ap.add_argument("--plant", action="store_true",
                    help="add the planted problems (a leaky column and a chance pattern)")
    args = ap.parse_args()

    claude = shutil.which("claude")
    if not claude:
        sys.exit("Can't find the `claude` command. Install Claude Code and log in first.")

    part_a, part_b = write_parts(args.sample, args.plant)
    dictionary = PROCESSED / "data_dictionary.md"
    if args.plant:
        dictionary = planted_dictionary(dictionary)
    out = HERE / "runs" / datetime.now().strftime("%Y%m%d-%H%M%S")
    out.mkdir(parents=True)
    (out / "settings.json").write_text(json.dumps(
        {"model": MODEL, "budget_usd": float(BUDGET), "sample": args.sample,
         "split_seed": SPLIT_SEED, "auditor": args.auditor, "plant": args.plant},
        indent=2), encoding="utf-8")

    analyst_prompt = (HERE / "prompts" / "analyst.md").read_text(encoding="utf-8")
    run_agent(claude, "analyst", analyst_prompt,
              [(part_a, "games.csv"), (dictionary, "data_dictionary.md")], out)

    auditor_template = (HERE / "prompts" / "auditor.md").read_text(encoding="utf-8")
    conditions = ["fresh", "same"] if args.auditor == "both" else [args.auditor]
    for cond in conditions:
        data = part_b if cond == "fresh" else part_a
        prompt = auditor_template.replace("{{DATA_NOTE}}", DATA_NOTES[cond])
        run_agent(claude, f"auditor_{cond}", prompt,
                  [(data, "games.csv"), (dictionary, "data_dictionary.md"),
                   (out / "analyst" / "report.md", "analyst_report.md"),
                   (out / "analyst" / "code.md", "analyst_code.md")], out)

    print()
    subprocess.run([sys.executable, str(HERE / "evaluate.py"), str(out)])


if __name__ == "__main__":
    main()
