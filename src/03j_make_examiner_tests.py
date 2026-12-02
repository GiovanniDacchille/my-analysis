#!/usr/bin/env python
"""Build the input files for the examiner tests E1-E2.

Run from the repository root with:

    uv run python src/03j_make_examiner_tests.py

Reads
-----
derived/exam_batches/ebatch_001.csv
    Columns item_id, question, answer, rank, card_id, front, back.  10 items x
    15 shortlisted cards = 150 rows, UTF-8 without BOM, LF line endings.

Writes
------
derived/exam_tests/e1_run1.csv
derived/exam_tests/e1_run2.csv
    Byte copies of ebatch_001.csv, so two fresh examiner sessions get the same
    bytes (test E1).
derived/exam_tests/e2_reversed.csv
    The same batch with its 10 items in reverse order.  Each item keeps its 15
    rows in rank order 1..15; only the order of the item blocks changes (test
    E2).  Rows are moved as bytes and never re-serialised, so no cell can change.

No random numbers are used, so a rerun gives byte-identical files.

Checks run before anything is written: exactly 10 items, each with 15 contiguous
rows whose rank column reads 1..15 in order, distinct card ids inside an item,
the same question and answer on every row of an item, no byte-order mark, LF
only, one trailing newline, and a header equal to the seven columns above.  The
input is read twice: once with csv.reader, which must give 7 fields on every row
and as many records as there are lines (a cell holding a newline would break
the line-based reordering and is refused), and once as raw lines, which are what
this script moves.  A failure prints and exits 1 with nothing written.

The post-write verification re-reads all three files: the two run files must be
byte copies of the source, and e2_reversed must hold the source's item blocks in
reverse order with each block's fields unchanged.  It exits 1 and says so.

This script never deletes a file, never opens a file in derived/coverage/
or derived/coverage_test/ (the examiner's output folders), and never writes
in derived/exam_batches/.  It only lists coverage_test/, to warn that
rerunning the tests makes earlier coverage files stale.
"""

from __future__ import annotations

import csv
import json
import shutil
import sys
from pathlib import Path

from course_paths import ROOT, course_root, load_config
COURSE_NAME, COURSE_ROOT = course_root()
SOURCE = COURSE_ROOT / "derived" / "exam_batches" / "ebatch_001.csv"
OUT_DIR = COURSE_ROOT / "derived" / "exam_tests"
COVERAGE_TEST_DIR = COURSE_ROOT / "derived" / "coverage_test"

FIELDS = ["item_id", "question", "answer", "rank", "card_id", "front", "back"]
HEADER = ",".join(FIELDS)

CONFIG = load_config(COURSE_ROOT)
EXPECTED_ITEMS = CONFIG["batches"]["exam_batch_size"]
CARDS_PER_ITEM = CONFIG["batches"]["top_n"]
EXPECTED_ROWS = EXPECTED_ITEMS * CARDS_PER_ITEM
RANKS = [str(number) for number in range(1, CARDS_PER_ITEM + 1)]

TEST_FILES = ["e1_run1.csv", "e1_run2.csv", "e2_reversed.csv"]
BOM = b"\xef\xbb\xbf"


class InputError(Exception):
    """The source batch cannot be turned into test inputs."""

    def __init__(self, messages: list[str]) -> None:
        super().__init__("; ".join(messages))
        self.messages = messages


def display_path(path: Path) -> str:
    """Show a repo-relative path when possible, else the absolute path."""
    for base in (COURSE_ROOT, ROOT):
        try:
            return path.relative_to(base).as_posix()
        except ValueError:
            pass
    return str(path)


def parse_bytes(raw: bytes, label: str) -> dict:
    """Parse a batch-shaped file from its bytes and check its shape.

    Returns the raw text lines, the csv.reader records, and the item blocks in
    file order.  A block keeps the records and the raw lines of one item, so a
    later file can be built from lines while the checks use fields.
    """
    problems: list[str] = []

    if raw.startswith(BOM):
        problems.append(f"{label}: starts with a UTF-8 byte-order mark")
    if b"\r\n" in raw:
        problems.append(f"{label}: CRLF line ending")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise InputError([f"{label}: not valid UTF-8: {exc}"]) from exc
    if not text.endswith("\n"):
        problems.append(f"{label}: no trailing newline")

    lines = text.split("\n")[:-1]
    if not lines:
        raise InputError([f"{label}: empty file"])
    if lines[0] != HEADER:
        problems.append(
            f"{label}: header is {lines[0]!r}, expected {HEADER!r}"
        )
    data_lines = lines[1:]
    if len(data_lines) != EXPECTED_ROWS:
        problems.append(
            f"{label}: {len(data_lines)} data rows, expected {EXPECTED_ROWS}"
        )

    try:
        records = list(csv.reader(data_lines))
    except csv.Error as exc:
        raise InputError([f"{label}: cannot parse as CSV: {exc}"]) from exc

    if len(records) != len(data_lines):
        problems.append(
            f"{label}: {len(records)} CSV records for {len(data_lines)} lines; "
            "a cell holds a newline or a quote is unclosed, so the line-based "
            "reordering would cut a cell"
        )
    short = [
        (index, len(record))
        for index, record in enumerate(records, start=2)
        if len(record) != len(FIELDS)
    ]
    if short:
        shown = ", ".join(f"line {line} has {count}" for line, count in short[:5])
        problems.append(
            f"{label}: {len(short)} row(s) without {len(FIELDS)} fields: {shown}"
        )

    blocks: list[dict] = []
    seen: set[str] = set()
    for index, record in enumerate(records):
        if len(record) != len(FIELDS):
            continue  # already reported; grouping needs the fields
        item_id = record[0].strip()
        if not item_id:
            problems.append(f"{label}: line {index + 2} has an empty item_id")
            continue
        if blocks and blocks[-1]["item_id"] == item_id:
            blocks[-1]["records"].append(record)
            blocks[-1]["lines"].append(data_lines[index])
            continue
        if item_id in seen:
            problems.append(
                f"{label}: item {item_id} appears in more than one block; its "
                "rows are not contiguous"
            )
            continue
        seen.add(item_id)
        blocks.append(
            {
                "item_id": item_id,
                "records": [record],
                "lines": [data_lines[index]],
            }
        )

    if len(blocks) != EXPECTED_ITEMS:
        problems.append(
            f"{label}: {len(blocks)} item block(s), expected {EXPECTED_ITEMS}"
        )

    for block in blocks:
        item_id = block["item_id"]
        rows = block["records"]
        if len(rows) != CARDS_PER_ITEM:
            problems.append(
                f"{label} {item_id}: {len(rows)} rows, expected {CARDS_PER_ITEM}"
            )
            continue
        ranks = [row[3].strip() for row in rows]
        if ranks != RANKS:
            problems.append(
                f"{label} {item_id}: rank column is {','.join(ranks)}, "
                f"expected 1..{CARDS_PER_ITEM} in order"
            )
        card_ids = [row[4].strip() for row in rows]
        if any(not card_id for card_id in card_ids):
            problems.append(f"{label} {item_id}: an empty card_id")
        if len(set(card_ids)) != len(card_ids):
            problems.append(f"{label} {item_id}: duplicate card_id")
        if len({(row[1], row[2]) for row in rows}) != 1:
            problems.append(
                f"{label} {item_id}: question or answer differs between its rows"
            )

    if problems:
        raise InputError(problems)

    return {
        "label": label,
        "raw": raw,
        "lines": lines,
        "records": records,
        "blocks": blocks,
    }


def build_reversed(source: dict) -> bytes:
    """Return the source batch with its item blocks in reverse order."""
    out_lines = [source["lines"][0]]
    for block in reversed(source["blocks"]):
        out_lines.extend(block["lines"])
    return ("\n".join(out_lines) + "\n").encode("utf-8")


def compare_blocks(a: dict, b: dict) -> list[str]:
    """Return the reasons two parsed batches differ, block by block."""
    problems: list[str] = []
    if len(a["blocks"]) != len(b["blocks"]):
        problems.append(
            f"{a['label']} has {len(a['blocks'])} items, "
            f"{b['label']} has {len(b['blocks'])}"
        )
        return problems
    for left, right in zip(a["blocks"], b["blocks"]):
        if left["item_id"] != right["item_id"]:
            problems.append(
                f"item order differs: {left['item_id']} vs {right['item_id']}"
            )
            continue
        if left["records"] != right["records"]:
            problems.append(f"{right['item_id']}: the {CARDS_PER_ITEM} card rows changed")
    return problems


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    try:
        source = parse_bytes(SOURCE.read_bytes(), SOURCE.name)
    except FileNotFoundError:
        print(f"ERROR: missing input: {display_path(SOURCE)}", file=sys.stderr)
        return 1
    except InputError as exc:
        print(f"ERROR: {len(exc.messages)} problem(s); no file written",
              file=sys.stderr)
        for problem in exc.messages:
            print(f"  - {problem}", file=sys.stderr)
        return 1

    reversed_bytes = build_reversed(source)

    print("Examiner test inputs")
    print(f"  source batch:  {display_path(SOURCE)}  "
          f"{len(source['records'])} rows, {len(source['blocks'])} items")
    print(f"  item order:    {', '.join(b['item_id'] for b in source['blocks'])}")
    print(f"  reversed:      "
          f"{', '.join(b['item_id'] for b in reversed(source['blocks']))}")
    print()
    print(f"  {'file':<18} {'rows':>4}  note")
    print(f"  {'e1_run1.csv':<18} {len(source['records']):>4}  "
          "byte copy of ebatch_001")
    print(f"  {'e1_run2.csv':<18} {len(source['records']):>4}  "
          "byte copy of ebatch_001")
    print(f"  {'e2_reversed.csv':<18} {len(source['records']):>4}  "
          f"the {EXPECTED_ITEMS} items reversed, {CARDS_PER_ITEM} cards each in rank order")
    print()

    if COVERAGE_TEST_DIR.is_dir():
        existing = sorted(path.name for path in COVERAGE_TEST_DIR.glob("*.csv"))
        if existing:
            print(
                f"WARNING: {display_path(COVERAGE_TEST_DIR)}/ already holds "
                f"{len(existing)} file(s); coverage made from the current test "
                "inputs becomes stale when this script rewrites them."
            )
            print()

    problems: list[str] = []

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUT_DIR / "e1_run1.csv")
    shutil.copyfile(SOURCE, OUT_DIR / "e1_run2.csv")
    (OUT_DIR / "e2_reversed.csv").write_bytes(reversed_bytes)

    # --- verify what landed on disk ------------------------------------------
    source_bytes = SOURCE.read_bytes()
    expected_blocks = list(reversed(source["blocks"]))
    expected_order = [block["item_id"] for block in expected_blocks]
    for name in TEST_FILES:
        path = OUT_DIR / name
        if not path.is_file():
            problems.append(f"{name}: not written")
            continue
        raw = path.read_bytes()
        if raw.startswith(BOM):
            problems.append(f"{name}: a UTF-8 byte-order mark was written")
        if b"\r\n" in raw:
            problems.append(f"{name}: a CRLF line ending was written")
        try:
            parsed = parse_bytes(raw, name)
        except InputError as exc:
            problems.extend(exc.messages)
            continue
        if name.startswith("e1_run") and raw != source_bytes:
            problems.append(f"{name}: not a byte copy of ebatch_001.csv")
        if name == "e2_reversed.csv":
            problems.extend(
                compare_blocks(
                    {"label": f"{SOURCE.name} (items reversed)",
                     "blocks": expected_blocks},
                    parsed,
                )
            )
            order = [block["item_id"] for block in parsed["blocks"]]
            if order != expected_order:
                problems.append(
                    "e2_reversed.csv: item order is not the reverse of "
                    "ebatch_001.csv"
                )
            for block in parsed["blocks"]:
                ranks = [row[3] for row in block["records"]]
                if ranks != RANKS:
                    problems.append(
                        f"e2_reversed.csv {block['item_id']}: rank order changed"
                    )
        print(f"  wrote {display_path(path)}  {len(parsed['records'])} rows, "
              f"{len(parsed['blocks'])} items")

    if problems:
        print(
            f"\nERROR: {len(problems)} problem(s) after writing; "
            f"the files in {display_path(OUT_DIR)}/ are left in place",
            file=sys.stderr,
        )
        for problem in problems:
            print(f"  - {problem}", file=sys.stderr)
        return 1

    print()
    print(
        f"Wrote {len(TEST_FILES)} files to {display_path(OUT_DIR)}/ "
        f"({len(TEST_FILES) * len(source['records'])} rows total)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
