#!/usr/bin/env python
"""Build the labelling batches from cards.csv and items.csv.

Run from the repository root with:

    uv run python src/03c_make_batches.py

Reads
-----
data/derived/cards.csv
    Columns card_id, lecture, slides, front, back, pass, rule_version.
    question = front, answer = back.
data/derived/items.csv
    Columns item_id, exam, question, part, points, question_text, answer_text,
    answer_source, page, shared_block.
    question = question_text, answer = answer_text.

Writes
------
data/derived/label_batches/batch_001.csv ... batch_055.csv
    One table with columns id, kind, question, answer; kind is "card" or
    "exam_item".  20 rows per batch, last batch short.

The two inputs are concatenated (no rows dropped), sorted by id, then shuffled
with random.Random(46) so every batch mixes cards and exam items.  The seed is
fixed, so the batches are reproducible.

This script never reads any file whose name contains "hand_labels", "check_"
or "_me": it opens the two input paths above and its own output files, and
every open goes through _assert_allowed().  There is no directory scan of
data/derived/.

Hard checks run before anything is written; a failure prints and exits 1.
"""

from __future__ import annotations

import csv
import random
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CARDS_CSV = ROOT / "data" / "derived" / "cards.csv"
ITEMS_CSV = ROOT / "data" / "derived" / "items.csv"
BATCH_DIR = ROOT / "data" / "derived" / "label_batches"

SHUFFLE_SEED = 46
BATCH_SIZE = 20
EXPECTED_CARDS = 779
EXPECTED_ITEMS = 303

FIELDS = ["id", "kind", "question", "answer"]
FORBIDDEN_NAME_PARTS = ("hand_labels", "check_", "_me")
STALE_BATCH = re.compile(r"batch_\d{3}\.csv")


def display_path(path: Path) -> str:
    """Show a repo-relative path when possible, else the absolute path."""
    try:
        return path.relative_to(ROOT).as_posix()
    except ValueError:
        return str(path)


def _assert_allowed(path: Path) -> None:
    """Refuse to touch any file whose name is on the never-read list."""
    name = path.name.lower()
    for part in FORBIDDEN_NAME_PARTS:
        if part in name:
            raise RuntimeError(
                f"refusing to open {path.name!r}: name contains {part!r}"
            )


def read_rows(path: Path, id_field: str, q_field: str, a_field: str) -> list[dict]:
    """Read one input table and return id/kind-ready rows."""
    _assert_allowed(path)
    if not path.is_file():
        raise RuntimeError(f"missing input: {display_path(path)}")
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
        fields = set(reader.fieldnames or [])
    missing = {id_field, q_field, a_field} - fields
    if missing:
        raise RuntimeError(
            f"{path.name}: missing column(s): {', '.join(sorted(missing))}"
        )
    return rows


def write_csv(path: Path, rows: list[dict]) -> None:
    """Write a batch CSV with a UTF-8 BOM and Unix newlines."""
    _assert_allowed(path)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=FIELDS, lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    problems: list[str] = []

    try:
        card_rows = read_rows(CARDS_CSV, "card_id", "front", "back")
    except (OSError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    try:
        item_rows = read_rows(ITEMS_CSV, "item_id", "question_text", "answer_text")
    except (OSError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if len(card_rows) != EXPECTED_CARDS:
        problems.append(
            f"cards.csv: {len(card_rows)} rows, expected {EXPECTED_CARDS}"
        )
    if len(item_rows) != EXPECTED_ITEMS:
        problems.append(
            f"items.csv: {len(item_rows)} rows, expected {EXPECTED_ITEMS}"
        )

    table: list[dict[str, str]] = []
    empty_answers: list[str] = []
    for kind, rows, id_field, q_field, a_field in (
        ("card", card_rows, "card_id", "front", "back"),
        ("exam_item", item_rows, "item_id", "question_text", "answer_text"),
    ):
        for row in rows:
            row_id = (row.get(id_field) or "").strip()
            question = row.get(q_field) or ""
            answer = row.get(a_field) or ""
            if not row_id:
                problems.append(f"{kind}: a row has an empty {id_field}")
                continue
            if not question.strip():
                problems.append(f"{kind} {row_id}: empty question")
            if not answer.strip():
                empty_answers.append(row_id)
            table.append(
                {
                    "id": row_id,
                    "kind": kind,
                    "question": question,
                    "answer": answer,
                }
            )

    ids = [row["id"] for row in table]
    duplicates = [row_id for row_id, n in Counter(ids).items() if n > 1]
    if duplicates:
        problems.append(
            f"duplicate id(s) across both inputs: {', '.join(sorted(duplicates)[:5])}"
        )

    expected_total = EXPECTED_CARDS + EXPECTED_ITEMS
    if len(table) != expected_total:
        problems.append(f"table has {len(table)} rows, expected {expected_total}")

    # Sort by id, then shuffle so the batches mix the two kinds.
    table.sort(key=lambda row: row["id"])
    random.Random(SHUFFLE_SEED).shuffle(table)

    batches = [
        table[start : start + BATCH_SIZE]
        for start in range(0, len(table), BATCH_SIZE)
    ]
    expected_batches = -(-expected_total // BATCH_SIZE)
    if len(batches) != expected_batches:
        problems.append(
            f"{len(batches)} batches, expected {expected_batches}"
        )
    if any(len(batch) > BATCH_SIZE for batch in batches):
        problems.append(f"a batch has more than {BATCH_SIZE} rows")
    if sorted(row["id"] for batch in batches for row in batch) != sorted(ids):
        problems.append("batches do not hold exactly the input rows")

    kind_counts = Counter(row["kind"] for row in table)
    mixed_batches = sum(
        1 for batch in batches if len({row["kind"] for row in batch}) == 2
    )

    print("Label batches")
    print(f"  cards.csv:   {len(card_rows):>4} rows -> {kind_counts['card']:>4} cards")
    print(f"  items.csv:   {len(item_rows):>4} rows -> {kind_counts['exam_item']:>4} exam items")
    print(f"  dropped:     {len(card_rows) + len(item_rows) - len(table):>4} rows "
          "(concatenation only)")
    print(f"  table:       {len(table):>4} rows, sorted by id then shuffled "
          f"(seed {SHUFFLE_SEED})")
    print(f"  batches:     {len(batches):>4} files of {BATCH_SIZE} "
          f"(last has {len(batches[-1]) if batches else 0})")
    print(f"  mixed:       {mixed_batches:>4} batches contain both kinds")
    print(f"  empty answers: {len(empty_answers)} "
          f"({', '.join(empty_answers) if empty_answers else 'none'}), kept")
    print()

    if problems:
        print(f"ERROR: {len(problems)} problem(s); no file written", file=sys.stderr)
        for problem in problems:
            print(f"  - {problem}", file=sys.stderr)
        return 1

    BATCH_DIR.mkdir(parents=True, exist_ok=True)
    stale = sorted(
        path for path in BATCH_DIR.glob("batch_*.csv")
        if STALE_BATCH.fullmatch(path.name)
    )
    for path in stale:
        _assert_allowed(path)
        path.unlink()
    if stale:
        print(f"Removed {len(stale)} stale batch file(s) from "
              f"{display_path(BATCH_DIR)}")

    for number, batch in enumerate(batches, start=1):
        write_csv(BATCH_DIR / f"batch_{number:03d}.csv", batch)

    print(
        f"Wrote {len(batches)} files to {display_path(BATCH_DIR)}/ "
        f"({len(table)} rows total)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
