#!/usr/bin/env python
"""Check the hand-label files without showing their contents.

Run from the repository root with:

    uv run python src/00_check_hand.py --course <name> --summary
    uv run python src/00_check_hand.py --course <name> --stage exam
    uv run python src/00_check_hand.py --course <name> --stage cards
    uv run python src/00_check_hand.py --course <name> --stage coverage

The coordinator may not read hand-label files.  This script may: it opens them,
checks that the label cells are filled and use the allowed values, and prints
only row counts, empty-cell counts and the number of ids that do not match the
sample.  It never prints item text, labels or evidence.

Stages
------
summary   one line per hand file: rows, filled rows, missing file.
exam      hand/hand_labels_exam.csv and hand/check_items_me.csv; the labels
          type, difficulty and needs_figure, row counts, and the check sample's ids
          and order.  The hand exam ids are checked against labels.csv later by 07.
cards     hand/hand_labels_cards_me.csv; its ids and order must match
          hand/hand_labels_cards.csv.
coverage  hand/hand_coverage_items_me.csv; its ids and order must match
          hand/hand_coverage_items.csv; coverage is full, partial or none.

Exit 0 when every checked file is complete, 1 otherwise.  --summary always
exits 0; it says "complete" or "incomplete" per file.
"""
from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

from course_paths import course_root, load_config

ALLOWED = {
    "type": {"recall", "compute", "code", "other/unclear"},
    "difficulty": {"basic", "advanced"},
    "needs_figure": {"yes", "no"},
}
COVERAGE = {"full", "partial", "none"}
LABELS = ("type", "difficulty", "needs_figure")


class Problems:
    def __init__(self) -> None:
        self.items: list[str] = []

    def add(self, message: str) -> None:
        self.items.append(message)

    def __bool__(self) -> bool:
        return bool(self.items)

    def __len__(self) -> int:
        return len(self.items)


def read_rows(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    """Read one CSV with a BOM-tolerant header and return fields and rows."""
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fields = list(reader.fieldnames or [])
        rows = list(reader)
    return fields, rows


def filled(rows: list[dict[str, str]], columns: tuple[str, ...]) -> tuple[int, int]:
    """(rows with every column non-empty, rows with at least one empty)."""
    good = 0
    for row in rows:
        if all((row.get(column) or "").strip() for column in columns):
            good += 1
    return good, len(rows) - good


def illegal(rows: list[dict[str, str]], columns: tuple[str, ...]) -> int:
    count = 0
    for row in rows:
        for column in columns:
            value = (row.get(column) or "").strip()
            if value and value not in ALLOWED.get(column, COVERAGE if column == "coverage" else set()):
                count += 1
    return count


def duplicate_ids(rows: list[dict[str, str]], column: str) -> int:
    ids = [(row.get(column) or "").strip() for row in rows]
    return len(ids) - len(set(ids))


def missing_columns(fields: list[str], needed: tuple[str, ...]) -> list[str]:
    return [column for column in needed if column not in fields]


def describe(path: Path, rows: list[dict[str, str]], columns: tuple[str, ...]) -> str:
    good, empty = filled(rows, columns)
    return (
        f"{path.name}: {len(rows)} rows, {good} filled, {empty} with an empty label cell"
    )


def check_label_file(
    path: Path,
    columns: tuple[str, ...],
    problems: Problems,
    required: tuple[str, ...],
    expected_rows: int | None = None,
    id_column: str = "item_id",
    sample: Path | None = None,
) -> None:
    """Check one hand-label file and append counted problems."""
    if not path.is_file():
        problems.add(f"{path.name}: missing")
        return
    try:
        fields, rows = read_rows(path)
    except OSError as exc:
        problems.add(f"{path.name}: unreadable ({exc})")
        return
    missing = missing_columns(fields, required)
    if missing:
        problems.add(f"{path.name}: missing column(s) {', '.join(missing)}")
        return
    if expected_rows is not None and len(rows) != expected_rows:
        problems.add(f"{path.name}: {len(rows)} rows, expected {expected_rows}")
    good, empty = filled(rows, columns)
    if empty:
        problems.add(f"{path.name}: {empty} row(s) still have an empty label cell")
    bad = illegal(rows, columns)
    if bad:
        problems.add(f"{path.name}: {bad} label value(s) outside the allowed set")
    duplicate = duplicate_ids(rows, id_column)
    if duplicate:
        problems.add(f"{path.name}: {duplicate} duplicate id(s)")
    if sample is not None:
        if not sample.is_file():
            problems.add(f"{path.name}: sample {sample.name} is missing")
        else:
            _, sample_rows = read_rows(sample)
            got = [(row.get(id_column) or "").strip() for row in rows]
            want = [(row.get(id_column) or "").strip() for row in sample_rows]
            if got != want:
                problems.add(
                    f"{path.name}: ids/order differ from {sample.name} "
                    f"({sum(1 for a, b in zip(got, want) if a != b)} first differences)"
                )
    print(describe(path, rows, columns))


def summary(course: Path, config: dict) -> int:
    """One line per hand file; never fails the command."""
    exam = course / "hand" / "hand_labels_exam.csv"
    check = course / "hand" / "check_items_me.csv"
    cards = course / "hand" / "hand_labels_cards_me.csv"
    coverage = course / "hand" / "hand_coverage_items_me.csv"
    for path, columns in (
        (exam, LABELS),
        (check, LABELS),
        (cards, LABELS),
        (coverage, ("coverage",)),
    ):
        if not path.is_file():
            print(f"{path.name}: missing")
            continue
        try:
            _, rows = read_rows(path)
        except OSError as exc:
            print(f"{path.name}: unreadable ({exc})")
            continue
        good, empty = filled(rows, columns)
        state = "complete" if rows and empty == 0 else "incomplete"
        print(f"{path.name}: {len(rows)} rows, {good} filled, {empty} empty; {state}")
    return 0


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Check the hand-label files without showing them.")
    ap.add_argument("--course", metavar="NAME")
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--summary", action="store_true")
    mode.add_argument("--stage", choices=("exam", "cards", "coverage"))
    args = ap.parse_args()

    _, course = course_root(args.course)
    config = load_config(course)
    samples = config["samples"]

    if args.summary:
        return summary(course, config)

    problems = Problems()
    if args.stage == "exam":
        check_label_file(
            course / "hand" / "hand_labels_exam.csv",
            LABELS,
            problems,
            required=("item_id", "type", "difficulty", "needs_figure"),
            expected_rows=int(samples["hand_exam"]),
        )
        check_label_file(
            course / "hand" / "check_items_me.csv",
            LABELS,
            problems,
            required=("item_id", "type", "difficulty", "needs_figure"),
            expected_rows=int(samples["check"]),
            sample=course / "hand" / "check_items.csv",
        )
    elif args.stage == "cards":
        check_label_file(
            course / "hand" / "hand_labels_cards_me.csv",
            LABELS,
            problems,
            required=("card_id", "type", "difficulty", "needs_figure"),
            expected_rows=int(samples["hand_cards"]),
            id_column="card_id",
            sample=course / "hand" / "hand_labels_cards.csv",
        )
    else:
        check_label_file(
            course / "hand" / "hand_coverage_items_me.csv",
            ("coverage",),
            problems,
            required=("item_id", "coverage"),
            expected_rows=int(samples["coverage"]),
            sample=course / "hand" / "hand_coverage_items.csv",
        )

    if problems:
        print(f"FAIL: {len(problems)} problem(s)")
        for problem in problems.items:
            print(f"  - {problem}")
        return 1
    print(f"PASS: {args.stage} hand files are complete")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
