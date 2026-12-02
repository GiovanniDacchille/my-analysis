#!/usr/bin/env python
"""Draw the codebook check set from the items used by neither sample.

Run from the repository root with:

    uv run python src/02c_sample_check.py
    uv run python src/02c_sample_check.py --if-missing

--if-missing leaves an existing check sample untouched and exits 0.

Reads
-----
derived/items.csv
derived/dev_items.csv
hand/hand_labels_exam.csv

Writes
------
hand/check_items.csv   the codebook check sample

Purpose: codebook check set.  I label the sample blind with codebook v0, the
model labels the same items, we compare the disagreements, fix the codebook
and freeze v1.

The pool is the items in items.csv that are in neither dev_items.csv nor
hand_labels_exam.csv.  Sampling uses a fixed seed on the sorted item_id list,
so it is reproducible across runs and Python versions.  Output rows keep items.csv
order; the last three columns (type, difficulty, needs_figure) are empty
strings for the hand labels.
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
CHECK_CSV = COURSE_ROOT / "hand" / "check_items.csv"

CONFIG = load_config(COURSE_ROOT)
CHECK_SEED = CONFIG["seeds"]["check"]
CHECK_SIZE = CONFIG["samples"]["check"]
EXPECTED_DEV = CONFIG["samples"]["dev"]
EXPECTED_HAND = CONFIG["samples"]["hand_exam"]

CHECK_FIELDS = [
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


def read_id_set(path: Path) -> set[str]:
    """Return the item_id values of a derived CSV."""
    if not path.is_file():
        raise RuntimeError(f"missing input: {path}")
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return {row["item_id"] for row in csv.DictReader(handle)}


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

    if "--if-missing" in sys.argv[1:] and CHECK_CSV.exists():
        print(f"found {CHECK_CSV.relative_to(ROOT).as_posix()}; not redrawn")
        return 0

    rows, _fields = read_items()
    total = len(rows)
    expected_remaining = total - EXPECTED_DEV - EXPECTED_HAND
    item_ids = {row["item_id"] for row in rows}
    dev_ids = read_id_set(DEV_CSV)
    hand_ids = read_id_set(HAND_CSV)

    # Input integrity: the two earlier samples are disjoint and drawn from
    # items.csv.  Both are asserted before any filtering.
    assert len(dev_ids) == EXPECTED_DEV, f"dev_ids: {len(dev_ids)}"
    assert len(hand_ids) == EXPECTED_HAND, f"hand_ids: {len(hand_ids)}"
    assert dev_ids.isdisjoint(hand_ids), "dev_items and hand_labels overlap"
    assert dev_ids <= item_ids, "dev_items has ids not in items.csv"
    assert hand_ids <= item_ids, "hand_labels has ids not in items.csv"

    excluded = dev_ids | hand_ids
    remaining = [row for row in rows if row["item_id"] not in excluded]

    print("Codebook check sample")
    print(f"  items.csv:              {len(rows):>3} rows")
    print(f"  dev_items.csv:          {len(dev_ids):>3} rows")
    print(f"  hand_labels_exam.csv:   {len(hand_ids):>3} rows")
    print(f"  dropped, in dev:        {len(dev_ids):>3} rows")
    print(f"  dropped, in hand:       {len(hand_ids):>3} rows")
    print(
        f"  remaining:              {len(remaining):>3} rows "
        f"(expected {expected_remaining})"
    )
    print()

    assert len(remaining) == expected_remaining, (
        f"remaining pool: {len(remaining)} rows, expected {expected_remaining}"
    )

    check_ids = set(
        random.Random(CHECK_SEED).sample(
            sorted(row["item_id"] for row in remaining), CHECK_SIZE
        )
    )
    check_rows = [row for row in remaining if row["item_id"] in check_ids]

    # The check file needs three empty columns.
    out_rows = [
        {
            "item_id": row["item_id"],
            "points": row["points"],
            "question_text": row["question_text"],
            "answer_text": row["answer_text"],
            "type": "",
            "difficulty": "",
            "needs_figure": "",
        }
        for row in check_rows
    ]

    # Integrity checks before writing anything.
    assert len(check_rows) == CHECK_SIZE, f"check sample: {len(check_rows)} rows"
    assert len(check_ids) == CHECK_SIZE, "duplicate item_id in check sample"
    assert check_ids.isdisjoint(dev_ids), "check sample overlaps dev_items"
    assert check_ids.isdisjoint(hand_ids), "check sample overlaps hand_labels"

    remaining_counts = Counter(row["exam"] for row in remaining)
    check_counts = Counter(row["exam"] for row in check_rows)
    exam_order = list(dict.fromkeys(row["exam"] for row in rows))

    print(f"{'exam':<6} {'pool':>5} {'check':>6}")
    print("-" * 18)
    for exam in exam_order:
        print(
            f"{exam:<6} {remaining_counts[exam]:>5} {check_counts[exam]:>6}"
        )
    print("-" * 18)
    print(
        f"{'total':<6} {len(remaining):>5} {len(check_rows):>6}"
    )
    print()

    check_points = sum(float(row["points"]) for row in out_rows)
    print(f"  check points: {check_points:g}")
    print(f"  check rows:   {len(out_rows)}")
    print()

    for item_id in sorted(check_ids):
        print(f"  {item_id}")
    print()

    write_csv(CHECK_CSV, CHECK_FIELDS, out_rows)

    print(f"Wrote {CHECK_CSV.relative_to(ROOT).as_posix()} ({len(out_rows)} rows)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
