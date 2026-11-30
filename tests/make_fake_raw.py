"""Write a small fake games.csv with the same merged-header bug as the real file.

Used only to test prep_data.py without the real download:
    python tests/make_fake_raw.py && python prep_data.py --raw tests/fake_games.csv --out tests/out
"""
import csv
import random
from pathlib import Path

HEADER = ["AppID", "Name", "Release date", "Estimated owners", "Peak CCU", "Required age",
          "Price", "DiscountDLC count", "About the game", "Supported languages",
          "Full audio languages", "Reviews", "Header image", "Website", "Support url",
          "Support email", "Windows", "Mac", "Linux", "Metacritic score", "Metacritic url",
          "User score", "Positive", "Negative", "Score rank", "Achievements", "Recommendations",
          "Notes", "Average playtime forever", "Average playtime two weeks",
          "Median playtime forever", "Median playtime two weeks", "Developers", "Publishers",
          "Categories", "Genres", "Tags", "Screenshots", "Movies"]

GENRES = ["Action", "Adventure", "Indie", "RPG", "Strategy", "Simulation", "Casual", "Sports"]
CATS = ["Single-player", "Multi-player", "Steam Achievements", "Steam Cloud", "Full controller support"]
LANGS = ["English", "French", "German", "Spanish - Spain", "Japanese", "Simplified Chinese"]


def main(n=3000, path="tests/fake_games.csv", seed=0):
    rnd = random.Random(seed)
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(HEADER)
        for i in range(n):
            price = rnd.choice([0, 4.99, 9.99, 19.99, 29.99, 59.99])
            pos, neg = rnd.randint(0, 3000), rnd.randint(0, 800)
            dev = rnd.choice(["Studio A", "Studio B", "Solo Dev"])
            row = [
                10000 + i, f"Game {i}",
                rnd.choice(["Oct 21, 2008", "Mar 3, 2015", "Jan 9, 2020", "Jul 14, 2023", "Feb 2, 2024", "bad"]),
                "0 - 20000", rnd.randint(0, 500), rnd.choice([0, 0, 17]),
                price, rnd.choice([0, 50]), rnd.randint(0, 3),  # Discount, DLC count (two fields!)
                "A fun game " * rnd.randint(1, 40),
                repr(rnd.sample(LANGS, rnd.randint(1, 6))), "[]", "",
                "http://img", rnd.choice(["", "http://site"]), "", "",
                rnd.choice(["True", "True", "False"]), rnd.choice(["True", "False"]), rnd.choice(["True", "False"]),
                0, "", 0, pos, neg, "", rnd.randint(0, 50), rnd.randint(0, 900), "",
                0, 0, 0, 0, dev, rnd.choice([dev, "Big Publisher"]),
                ",".join(rnd.sample(CATS, rnd.randint(1, 4))),
                ",".join(rnd.sample(GENRES, rnd.randint(1, 3))),
                "Indie,Action", ",".join(["http://s"] * rnd.randint(0, 10)),
                ",".join(["http://m"] * rnd.randint(0, 3)),
            ]
            w.writerow(row)
    print(f"wrote {n} fake rows to {path}")


if __name__ == "__main__":
    main()
