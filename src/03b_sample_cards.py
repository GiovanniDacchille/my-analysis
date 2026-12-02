#!/usr/bin/env python
"""Draw the card hand-labelling sample from cards.csv.

Run from the repository root with:

    uv run python src/03b_sample_cards.py

Reads
-----
data/derived/cards.csv

Writes
------
data/derived/hand_labels_cards.csv   the card hand-label sample

Purpose: the card half of the hand-label set (T3).  I label these cards blind
with codebook v1, the model labels the same cards, and src/07_agreement.py
compares the two.

Sampling is a flat draw with a fixed seed on the sorted card_id list, so it is
reproducible across runs and Python versions and has no per-lecture quota.
Output rows keep cards.csv order;
the last three columns (type, difficulty, needs_figure) are empty strings for
the hand labels.
"""

from __future__ import annotations

import csv
import json
import random
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CARDS_CSV = ROOT / "data" / "derived" / "cards.csv"
HAND_CARDS_CSV = ROOT / "data" / "derived" / "hand_labels_cards.csv"

CONFIG = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
SAMPLE_SEED = CONFIG["seeds"]["hand_cards"]
SAMPLE_SIZE = CONFIG["samples"]["hand_cards"]

HAND_FIELDS = [
    "card_id",
    "front",
    "back",
    "type",
    "difficulty",
    "needs_figure",
]


def read_cards() -> list[dict]:
    """Read cards.csv, checking the row count and that card_id is unique."""
    if not CARDS_CSV.is_file():
        raise RuntimeError(f"missing input: {CARDS_CSV}")
    with CARDS_CSV.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
        fields = set(reader.fieldnames or [])
    missing = {"card_id", "lecture", "front", "back"} - fields
    if missing:
        raise RuntimeError(
            f"{CARDS_CSV.name}: missing column(s): {', '.join(sorted(missing))}"
        )
    if not rows:
        raise RuntimeError(f"{CARDS_CSV.name}: no rows")
    ids = [row["card_id"] for row in rows]
    if len(set(ids)) != len(ids):
        raise RuntimeError(f"{CARDS_CSV.name}: duplicate card_id values")
    return rows


def write_csv(path: Path, fields: list[str], rows: list[dict]) -> None:
    """Write a CSV with a UTF-8 BOM and Unix newlines."""
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=fields, lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    rows = read_cards()
    card_ids = [row["card_id"] for row in rows]

    sample_ids = set(
        random.Random(SAMPLE_SEED).sample(sorted(card_ids), SAMPLE_SIZE)
    )
    sample_rows = [row for row in rows if row["card_id"] in sample_ids]
    unused = len(rows) - len(sample_rows)

    out_rows = [
        {
            "card_id": row["card_id"],
            "front": row["front"],
            "back": row["back"],
            "type": "",
            "difficulty": "",
            "needs_figure": "",
        }
        for row in sample_rows
    ]

    # Integrity checks before writing anything.
    problems = []
    if len(sample_rows) != SAMPLE_SIZE:
        problems.append(f"sample has {len(sample_rows)} rows, expected {SAMPLE_SIZE}")
    if len(sample_ids) != SAMPLE_SIZE:
        problems.append("duplicate card_id in sample")
    if not sample_ids <= set(card_ids):
        problems.append("sample has ids not in cards.csv")
    if len({row["card_id"] for row in out_rows}) != len(out_rows):
        problems.append("duplicate card_id in output")
    if any(not row["front"].strip() or not row["back"].strip() for row in sample_rows):
        problems.append("empty front or back in sample")

    print("Card hand-label sample")
    print(f"  cards.csv:               {len(rows):>3} rows")
    print(
        f"  dropped, not drawn:      {unused:>3} rows "
        f"(not selected by seed {SAMPLE_SEED})"
    )
    print(
        f"  hand_labels_cards.csv:   {len(sample_rows):>3} rows "
        f"(seed {SAMPLE_SEED}, flat draw)"
    )
    print()

    pool_counts = Counter(row["lecture"] for row in rows)
    sample_counts = Counter(row["lecture"] for row in sample_rows)
    lectures = sorted(pool_counts, key=lambda name: int(name[1:]))

    print(f"{'lecture':<8} {'pool':>5} {'drawn':>6}")
    print("-" * 21)
    for lecture in lectures:
        print(
            f"{lecture:<8} {pool_counts[lecture]:>5} "
            f"{sample_counts[lecture]:>6}"
        )
    print("-" * 21)
    print(f"{'total':<8} {len(rows):>5} {len(sample_rows):>6}")
    print()

    if problems:
        print(f"ERROR: {len(problems)} problem(s); no file written")
        for problem in problems:
            print(f"  - {problem}")
        return 1

    write_csv(HAND_CARDS_CSV, HAND_FIELDS, out_rows)

    print(
        f"Wrote {HAND_CARDS_CSV.relative_to(ROOT).as_posix()} "
        f"({len(out_rows)} rows)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
