#!/usr/bin/env python
"""Draw the development and hand-labelling samples from items.csv.

Run from the repository root with:

    uv run python src/02b_sample.py
    uv run python src/02b_sample.py --if-missing

--if-missing leaves an existing pair of outputs untouched and exits 0.

Reads
-----
derived/items.csv

Writes
------
derived/dev_items.csv         the development sample
hand/hand_labels_exam.csv the hand-label sample from the remaining items

The hand-label file has three empty columns (type, difficulty, needs_figure)
for the human to fill in.  Sampling uses random.Random(seed).sample on the
sorted item_id list, so it is reproducible across runs and Python versions.
"""

from __future__ import annotations

import csv
import json
import random
import sys
from collections import Counter
from pathlib import Path

from course_paths import ROOT, course_root, load_config
COURSE_NAME, COURSE_ROOT = course_root()
ITEMS_CSV = COURSE_ROOT / "derived" / "items.csv"
DEV_CSV = COURSE_ROOT / "derived" / "dev_items.csv"
HAND_CSV = COURSE_ROOT / "hand" / "hand_labels_exam.csv"

CONFIG = load_config(COURSE_ROOT)
DEV_SEED = CONFIG["seeds"]["dev"]
DEV_SIZE = CONFIG["samples"]["dev"]
HAND_SEED = CONFIG["seeds"]["hand_exam"]
HAND_SIZE = CONFIG["samples"]["hand_exam"]

HAND_FIELDS = [
    "item_id",
    "points",
    "question_text",
    "answer_text",
    "type",
    "difficulty",
    "needs_figure",
]


def read_items() -> tuple[list[dict], list[str]]:
    """Read items.csv and return its rows and field names."""
    if not ITEMS_CSV.is_file():
        raise RuntimeError(f"missing input: {ITEMS_CSV}")
    with ITEMS_CSV.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
        fields = list(reader.fieldnames or [])
    if not rows:
        raise RuntimeError(f"{ITEMS_CSV.name}: no rows")
    ids = [row["item_id"] for row in rows]
    if len(set(ids)) != len(ids):
        raise RuntimeError(f"{ITEMS_CSV.name}: duplicate item_id values")
    return rows, fields


def write_csv(path: Path, fields: list[str], rows: list[dict]) -> None:
    """Write a CSV with a UTF-8 BOM and Unix newlines."""
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=fields, lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)


def per_exam(rows: list[dict]) -> Counter:
    """Count rows per exam code."""
    return Counter(row["exam"] for row in rows)


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    if "--if-missing" in sys.argv[1:]:
        existing = [path for path in (DEV_CSV, HAND_CSV) if path.exists()]
        if len(existing) == 2:
            print(
                f"found {HAND_CSV.relative_to(ROOT).as_posix()} and "
                f"{DEV_CSV.relative_to(ROOT).as_posix()}; not redrawn"
            )
            return 0
        if existing:
            print(
                "ERROR: one output exists without the other; refusing to "
                "overwrite a partial sample"
            )
            return 1

    rows, fields = read_items()
    total = len(rows)
    by_id = {row["item_id"]: row for row in rows}

    dev_ids = set(
        random.Random(DEV_SEED).sample(sorted(by_id), DEV_SIZE)
    )
    dev_rows = [row for row in rows if row["item_id"] in dev_ids]
    remaining = [row for row in rows if row["item_id"] not in dev_ids]

    hand_ids = set(
        random.Random(HAND_SEED).sample(
            sorted(row["item_id"] for row in remaining), HAND_SIZE
        )
    )
    hand_sample = [
        row for row in remaining if row["item_id"] in hand_ids
    ]
    unused_rows = [
        row for row in remaining if row["item_id"] not in hand_ids
    ]

    # The hand-label file needs three empty columns.
    hand_rows = [
        {
            "item_id": row["item_id"],
            "points": row["points"],
            "question_text": row["question_text"],
            "answer_text": row["answer_text"],
            "type": "",
            "difficulty": "",
            "needs_figure": "",
        }
        for row in hand_sample
    ]

    # Integrity checks before writing anything.
    problems = []
    if len(dev_rows) != DEV_SIZE:
        problems.append(f"dev sample has {len(dev_rows)} rows")
    if len(remaining) != total - DEV_SIZE:
        problems.append(f"remaining has {len(remaining)} rows")
    if len(hand_rows) != HAND_SIZE:
        problems.append(f"hand sample has {len(hand_rows)} rows")
    if dev_ids & hand_ids:
        problems.append("dev and hand samples overlap")
    if len({row["item_id"] for row in dev_rows}) != len(dev_rows):
        problems.append("duplicate item_id in dev sample")
    if len({row["item_id"] for row in hand_rows}) != len(hand_rows):
        problems.append("duplicate item_id in hand sample")
    if len(dev_rows) + len(hand_rows) + len(unused_rows) != total:
        problems.append("dev + hand + unused does not equal the total")

    print("Item samples")
    print(f"  items.csv:              {len(rows):>3} rows")
    print(f"  dev_items.csv:          {len(dev_rows):>3} rows (seed {DEV_SEED})")
    print(f"  remaining:              {len(remaining):>3} rows")
    print(
        f"  hand_labels_exam.csv:   {len(hand_rows):>3} rows (seed {HAND_SEED})"
    )
    print(f"  unused:                 {len(unused_rows):>3} rows")
    print()

    dev_counts = per_exam(dev_rows)
    hand_counts = per_exam(hand_sample)
    unused_counts = per_exam(unused_rows)
    exams = [row["exam"] for row in rows]
    exam_order = list(dict.fromkeys(exams))

    print(
        f"{'exam':<6} {'items':>5} {'dev':>4} {'hand':>5} {'unused':>6}"
    )
    print("-" * 30)
    for exam in exam_order:
        print(
            f"{exam:<6} {per_exam(rows)[exam]:>5} {dev_counts[exam]:>4} "
            f"{hand_counts[exam]:>5} {unused_counts[exam]:>6}"
        )
    print("-" * 30)
    print(
        f"{'total':<6} {len(rows):>5} {len(dev_rows):>4} "
        f"{len(hand_rows):>5} {len(unused_rows):>6}"
    )

    dev_points = sum(float(row["points"]) for row in dev_rows)
    hand_points = sum(float(row["points"]) for row in hand_rows)
    print()
    print(f"  dev points:  {dev_points:g}")
    print(f"  hand points: {hand_points:g}")

    if problems:
        print()
        print(f"ERROR: {len(problems)} problem(s); no files written")
        for problem in problems:
            print(f"  - {problem}")
        return 1

    write_csv(DEV_CSV, fields, dev_rows)
    write_csv(HAND_CSV, HAND_FIELDS, hand_rows)

    print()
    print(f"Wrote {DEV_CSV.relative_to(ROOT).as_posix()} ({len(dev_rows)} rows)")
    print(f"Wrote {HAND_CSV.relative_to(ROOT).as_posix()} ({len(hand_rows)} rows)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
