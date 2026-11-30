"""
prep_data.py — Step 1 of the pipeline (run by us, NOT by the agents).

Loads the FronkonGames Steam Games dataset, fixes the shifted-column header bug,
keeps only features known at launch, builds the outcome, and writes:

    data/processed/explore.csv         <- the only data file agents ever see
    data/processed/holdout.csv         <- used only by evaluate.py
    data/processed/data_dictionary.md  <- given to the agents with explore.csv
    data/processed/prep_report.json    <- counts and base rates for the write-up

Usage:
    python prep_data.py --raw data/raw/games.csv
    python prep_data.py --raw data/raw/games.csv --split time --cutoff-year 2023
    python prep_data.py --raw data/raw/games.json      # JSON version also works
"""

from __future__ import annotations

import argparse
import ast
import csv
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

csv.field_size_limit(sys.maxsize)  # "About the game" fields are huge

# ---------------------------------------------------------------------------
# Column handling
# ---------------------------------------------------------------------------

# The CSV header merges two columns into "DiscountDLC count", so every column
# after it is shifted one place. We split it back into two names.
BROKEN_HEADER = "DiscountDLC count"
FIXED_HEADER = ["Discount", "DLC count"]


def to_snake(name: str) -> str:
    return re.sub(r"[^0-9a-z]+", "_", name.strip().lower()).strip("_")


# Columns measured AFTER launch (or that summarize player response). Using any
# of them to "explain" reception is leakage, so they never reach the agents.
POST_LAUNCH = [
    "estimated_owners", "peak_ccu", "positive", "negative", "recommendations",
    "score_rank", "metacritic_score", "metacritic_url", "user_score", "reviews",
    "average_playtime_forever", "average_playtime_two_weeks",
    "median_playtime_forever", "median_playtime_two_weeks",
    "tags",        # user-applied after release
    "dlc_count",   # grows after release
    "discount",    # current sale state at scrape time
    "notes",
]

# Free text / URLs we don't pass through (we derive simple counts instead).
DROP_RAW = [
    "about_the_game", "detailed_description", "short_description",
    "header_image", "website", "support_url", "support_email",
    "screenshots", "movies", "full_audio_languages", "supported_languages",
    "packages", "categories", "genres", "developers", "publishers",
    "release_date",
]


def read_csv_fixed(path: Path) -> pd.DataFrame:
    """Read games.csv, repairing the merged header if the rows have one extra field."""
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)
        first_row = next(reader)

    if BROKEN_HEADER in header and len(first_row) == len(header) + 1:
        i = header.index(BROKEN_HEADER)
        header = header[:i] + FIXED_HEADER + header[i + 1:]
        print(f"[fix] split '{BROKEN_HEADER}' into {FIXED_HEADER}: "
              f"{len(header)} columns now match the data rows")
    elif len(first_row) != len(header):
        raise ValueError(f"Header has {len(header)} fields but rows have {len(first_row)}; "
                         "inspect the file before continuing.")
    else:
        print("[ok] header already matches the data rows")

    df = pd.read_csv(path, names=header, skiprows=1, low_memory=False)
    df.columns = [to_snake(c) for c in df.columns]
    return df


def read_json(path: Path) -> pd.DataFrame:
    """Read games.json ({appid: {...}}). Lists/dicts are turned into CSV-like strings."""
    with open(path, encoding="utf-8") as f:
        raw = json.load(f)
    rows = []
    for app_id, g in raw.items():
        r = {"appid": app_id}
        for k, v in g.items():
            if isinstance(v, list):
                r[k] = repr(v) if k == "supported_languages" else ",".join(map(str, v))
            elif isinstance(v, dict):
                r[k] = ",".join(v.keys())
            else:
                r[k] = v
        rows.append(r)
    df = pd.DataFrame(rows)
    df.columns = [to_snake(c) for c in df.columns]
    return df


def check_alignment(df: pd.DataFrame) -> None:
    """Fail loudly if columns still look shifted (platform flags must be booleans)."""
    for col in ["windows", "mac", "linux"]:
        vals = set(df[col].dropna().astype(str).str.lower().unique()[:50])
        if not vals <= {"true", "false", "1", "0", "1.0", "0.0"}:
            raise ValueError(f"Column '{col}' has non-boolean values {sorted(vals)[:5]} "
                             "- columns are probably still shifted.")
    if pd.to_numeric(df["price"], errors="coerce").isna().mean() > 0.05:
        raise ValueError("'price' is mostly non-numeric - columns are probably shifted.")
    print("[ok] alignment check passed (platform flags are booleans, price is numeric)")


# ---------------------------------------------------------------------------
# Feature building (launch-time information only)
# ---------------------------------------------------------------------------

def split_list(s) -> list[str]:
    if pd.isna(s) or str(s).strip() == "":
        return []
    return [x.strip() for x in str(s).split(",") if x.strip()]


def count_languages(s) -> int:
    if pd.isna(s) or str(s).strip() in ("", "[]"):
        return 0
    try:
        v = ast.literal_eval(str(s))
        return len(v) if isinstance(v, (list, tuple)) else 0
    except (ValueError, SyntaxError):
        return len(re.findall(r"'([^']+)'", str(s)))


def to_bool(s: pd.Series) -> pd.Series:
    return s.astype(str).str.lower().isin(["true", "1", "1.0"]).astype(int)


def multi_hot(series: pd.Series, prefix: str, min_share: float) -> pd.DataFrame:
    lists = series.apply(split_list)
    counts = pd.Series([x for l in lists for x in set(l)]).value_counts()
    keep = counts[counts / len(series) >= min_share].index
    out = {}
    for label in sorted(keep):
        out[f"{prefix}_{to_snake(label)}"] = lists.apply(lambda l, lab=label: int(lab in l))
    return pd.DataFrame(out, index=series.index)


def build_features(df: pd.DataFrame, min_reviews: int, hit_threshold: float,
                   min_year: int, min_share: float) -> tuple[pd.DataFrame, dict]:
    report = {"rows_raw": int(len(df))}

    df = df.drop_duplicates(subset="appid").copy()
    report["rows_after_dedupe"] = int(len(df))

    # Outcome ---------------------------------------------------------------
    pos = pd.to_numeric(df["positive"], errors="coerce").fillna(0)
    neg = pd.to_numeric(df["negative"], errors="coerce").fillna(0)
    df["n_reviews"] = pos + neg
    df = df[df["n_reviews"] >= min_reviews].copy()
    report["rows_after_min_reviews"] = int(len(df))

    out = pd.DataFrame(index=df.index)
    out["app_id"] = df["appid"].astype(str)
    out["name"] = df["name"]

    # Release timing
    rd = pd.to_datetime(df["release_date"], errors="coerce", format="mixed")
    out["release_year"] = rd.dt.year
    out["release_month"] = rd.dt.month
    out["release_dow"] = rd.dt.dayofweek  # 0 = Monday

    # Price and basics
    out["price"] = pd.to_numeric(df["price"], errors="coerce")
    out["is_free"] = (out["price"] == 0).astype(int)
    out["required_age"] = pd.to_numeric(df["required_age"], errors="coerce").fillna(0).astype(int)
    out["achievements"] = pd.to_numeric(df["achievements"], errors="coerce").fillna(0).astype(int)

    # Platforms
    for p in ["windows", "mac", "linux"]:
        out[p] = to_bool(df[p])
    out["n_platforms"] = out[["windows", "mac", "linux"]].sum(axis=1)

    # Store page
    out["n_languages"] = df["supported_languages"].apply(count_languages)
    out["about_word_count"] = df["about_the_game"].fillna("").astype(str).str.split().str.len()
    out["n_screenshots"] = df["screenshots"].apply(lambda s: len(split_list(s)))
    out["n_movies"] = df["movies"].apply(lambda s: len(split_list(s)))
    site = df["website"].fillna("").astype(str).str.strip()
    out["has_website"] = (site != "").astype(int)

    # Developer == publisher (self-published) as a rough indie signal
    dev = df["developers"].fillna("").astype(str).str.lower().str.strip()
    pub = df["publishers"].fillna("").astype(str).str.lower().str.strip()
    out["self_published"] = ((dev == pub) & (dev != "")).astype(int)

    # Genres and categories as 0/1 columns (only labels on >= min_share of games)
    out = out.join(multi_hot(df["genres"], "genre", min_share))
    out = out.join(multi_hot(df["categories"], "cat", min_share))

    # Outcomes (kept at the end of the table)
    out["n_reviews"] = df["n_reviews"].astype(int)
    out["positive_ratio"] = (pos[df.index] / df["n_reviews"]).round(4)
    out["well_received"] = (out["positive_ratio"] >= hit_threshold).astype(int)

    # Filters on time
    before = len(out)
    out = out[out["release_year"].notna() & (out["release_year"] >= min_year)].copy()
    out["release_year"] = out["release_year"].astype(int)
    out["release_month"] = out["release_month"].astype(int)
    out["release_dow"] = out["release_dow"].astype(int)
    report["rows_dropped_bad_or_early_date"] = int(before - len(out))
    report["rows_final"] = int(len(out))

    report["share_well_received"] = round(float(out["well_received"].mean()), 4)
    report["median_positive_ratio"] = round(float(out["positive_ratio"].median()), 4)
    report["n_feature_columns"] = int(out.shape[1] - 5)  # minus id, name, 3 outcomes
    return out, report


# ---------------------------------------------------------------------------
# Split
# ---------------------------------------------------------------------------

def split(df: pd.DataFrame, how: str, seed: int, cutoff_year: int):
    if how == "random":
        rng = np.random.default_rng(seed)
        mask = rng.random(len(df)) < 0.5
        return df[mask], df[~mask]
    if how == "time":
        return df[df["release_year"] < cutoff_year], df[df["release_year"] >= cutoff_year]
    raise ValueError(how)


# ---------------------------------------------------------------------------
# Data dictionary for the agents
# ---------------------------------------------------------------------------

def write_dictionary(df: pd.DataFrame, path: Path, args) -> None:
    desc = {
        "app_id": "Steam app id (identifier, not a feature)",
        "name": "Game title (identifier, not a feature)",
        "release_year": "Year of release on Steam",
        "release_month": "Month of release (1-12)",
        "release_dow": "Day of week of release (0 = Monday)",
        "price": "Price in USD at scrape time (0 = free)",
        "is_free": "1 if price is 0",
        "required_age": "Age gate (0 = none)",
        "achievements": "Number of Steam achievements (0 = none)",
        "windows": "1 if available on Windows", "mac": "1 if available on Mac",
        "linux": "1 if available on Linux",
        "n_platforms": "Number of platforms (1-3)",
        "n_languages": "Number of supported interface languages",
        "about_word_count": "Words in the store-page 'About the game' text",
        "n_screenshots": "Screenshots on the store page",
        "n_movies": "Trailers/videos on the store page",
        "has_website": "1 if a website is listed",
        "self_published": "1 if developer and publisher are the same",
        "n_reviews": "OUTCOME-RELATED: total user reviews (positive + negative). Do not use as a predictor.",
        "positive_ratio": "OUTCOME: share of user reviews that are positive (0-1)",
        "well_received": f"OUTCOME: 1 if positive_ratio >= {args.hit_threshold}",
    }
    lines = [
        "# Data dictionary: Steam games (explore.csv)",
        "",
        f"Each row is one game released {args.min_year} or later with at least "
        f"{args.min_reviews} user reviews. All predictors describe the game at or near launch.",
        "",
        "| column | meaning |", "|---|---|",
    ]
    for c in df.columns:
        if c.startswith("genre_"):
            d = "1 if the game lists this Steam genre"
        elif c.startswith("cat_"):
            d = "1 if the game lists this Steam category (feature)"
        else:
            d = desc.get(c, "")
        lines.append(f"| `{c}` | {d} |")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


# ---------------------------------------------------------------------------

def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raw", default="data/raw/games.csv", help="games.csv or games.json")
    ap.add_argument("--out", default="data/processed")
    ap.add_argument("--min-reviews", type=int, default=20)
    ap.add_argument("--hit-threshold", type=float, default=0.80,
                    help="positive_ratio cutoff for well_received (Steam's 'Very Positive' starts at 80%%)")
    ap.add_argument("--min-year", type=int, default=2006)
    ap.add_argument("--min-share", type=float, default=0.02,
                    help="keep genre/category columns that appear on at least this share of games")
    ap.add_argument("--split", choices=["random", "time"], default="random")
    ap.add_argument("--cutoff-year", type=int, default=2023, help="for --split time")
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()

    raw = Path(args.raw)
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    df = read_json(raw) if raw.suffix.lower() == ".json" else read_csv_fixed(raw)
    print(f"[load] {len(df):,} rows, {df.shape[1]} columns from {raw}")
    check_alignment(df)

    data, report = build_features(df, args.min_reviews, args.hit_threshold,
                                  args.min_year, args.min_share)
    explore, holdout = split(data, args.split, args.seed, args.cutoff_year)

    explore.to_csv(out_dir / "explore.csv", index=False)
    holdout.to_csv(out_dir / "holdout.csv", index=False)
    write_dictionary(data, out_dir / "data_dictionary.md", args)

    report.update({
        "settings": vars(args),
        "explore_rows": int(len(explore)),
        "holdout_rows": int(len(holdout)),
        "explore_share_well_received": round(float(explore["well_received"].mean()), 4),
        "holdout_share_well_received": round(float(holdout["well_received"].mean()), 4),
        "dropped_post_launch_columns": [c for c in POST_LAUNCH if c in df.columns],
        "columns": list(data.columns),
    })
    (out_dir / "prep_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")

    print(f"[done] explore: {len(explore):,} rows | holdout: {len(holdout):,} rows | "
          f"{data.shape[1]} columns | well_received base rate {report['share_well_received']:.1%}")
    print(f"[done] wrote files to {out_dir}/")


if __name__ == "__main__":
    main()
