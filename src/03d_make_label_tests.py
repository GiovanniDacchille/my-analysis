#!/usr/bin/env python
"""Build the input files for the labeller tests L1-L3.

Run from the repository root with:

    uv run python src/03d_make_label_tests.py

Reads
-----
derived/label_batches/batch_001.csv
    Columns id, kind, question, answer.  One batch of rows, UTF-8 with a
    byte-order mark.
derived/dev_items.csv
    Columns item_id, exam, question, part, points, question_text, answer_text,
    answer_source, page, shared_block.  One row per dev item.
codebook.md
    The table in section 4: item_id, type, difficulty, needs_figure.

Writes
------
derived/label_tests/t1_run1.csv
derived/label_tests/t1_run2.csv
    Byte copies of batch_001.csv, so two fresh labeller sessions get the same
    bytes (test L1).
derived/label_tests/t3_reversed.csv
    batch_001.csv with its data rows in reverse order, header first (L3).
derived/label_tests/t2_dev.csv
    The dev items in the batch format, id,kind,question,answer, with kind
    "exam_item" and their ids replaced by t2_01 ... in dev-file order
    (test L2).
derived/label_tests/t2_key.csv
    The L2 answer key: id, item_id, type, difficulty, needs_figure, read from
    the table in codebook.md section 4.

Every file written here is UTF-8 with a byte-order mark and LF line endings,
like the batches in derived/label_batches/.  No random numbers are used,
so a rerun gives byte-identical files.

All checks run before anything is written: a failure prints and exits 1 with
nothing written.  The post-write verification is the one exception, since by
then the files exist; it exits 1 and says so.

This script never deletes a file, and it never opens a file in
derived/labels_test/ (the labeller's output folder).  It only lists that
folder, to warn that rerunning the tests makes earlier labels stale.
"""

from __future__ import annotations

import csv
import json
import shutil
import sys
from collections import Counter
from pathlib import Path

from course_paths import ROOT, course_root, load_config
COURSE_NAME, COURSE_ROOT = course_root()
BATCH_001 = COURSE_ROOT / "derived" / "label_batches" / "batch_001.csv"
DEV_ITEMS = COURSE_ROOT / "derived" / "dev_items.csv"
CODEBOOK = ROOT / "codebook.md"
OUT_DIR = COURSE_ROOT / "derived" / "label_tests"
LABELS_TEST_DIR = COURSE_ROOT / "derived" / "labels_test"

BATCH_FIELDS = ["id", "kind", "question", "answer"]
KEY_FIELDS = ["id", "item_id", "type", "difficulty", "needs_figure"]

CONFIG = load_config(COURSE_ROOT)
EXPECTED_BATCH_ROWS = CONFIG["batches"]["label_batch_size"]
EXPECTED_DEV_ROWS = CONFIG["samples"]["dev"]
KEY_PREFIX = "t2_"
T2_DEV_KIND = "exam_item"

# codebook.md section 6, "Allowed labels"; the codebook is frozen at v1.
ALLOWED = {
    "type": {"recall", "compute", "code", "other/unclear"},
    "difficulty": {"basic", "advanced"},
    "needs_figure": {"yes", "no"},
}


def display_path(path: Path) -> str:
    """Show a repo-relative path when possible, else the absolute path."""
    for base in (COURSE_ROOT, ROOT):
        try:
            return path.relative_to(base).as_posix()
        except ValueError:
            pass
    return str(path)


def read_table(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    """Read a CSV the way the batches are read: UTF-8, byte-order mark allowed."""
    if not path.is_file():
        raise RuntimeError(f"missing input: {display_path(path)}")
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
        fields = list(reader.fieldnames or [])
    return fields, rows


def write_table(path: Path, fields: list[str], rows: list[dict[str, str]]) -> None:
    """Write a test file with the batch encoding: UTF-8 BOM, LF."""
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def read_codebook_answers() -> list[dict[str, str]]:
    """Parse the item table in codebook.md section 4.

    Only the text between the "## 4." heading and the next "## " heading is
    read, so the tables in sections 1 and 2 cannot leak in.  Rows are kept when
    they have exactly four cells, the first cell is not the header and no cell
    is a separator.
    """
    if not CODEBOOK.is_file():
        raise RuntimeError(f"missing input: {display_path(CODEBOOK)}")
    lines = CODEBOOK.read_text(encoding="utf-8").splitlines()

    start = next(
        (i for i, line in enumerate(lines) if line.startswith("## 4.")), None
    )
    if start is None:
        raise RuntimeError("codebook.md: no '## 4.' heading found")
    end = next(
        (i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")),
        len(lines),
    )

    answers: list[dict[str, str]] = []
    for line in lines[start + 1 : end]:
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if len(cells) != 4:
            continue
        if cells[0] == "item_id":
            continue
        if all(set(cell) <= set("-: ") for cell in cells):
            continue
        answers.append(dict(zip(("item_id", "type", "difficulty", "needs_figure"), cells)))

    if not answers:
        raise RuntimeError("codebook.md section 4: no table rows found")
    return answers


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    problems: list[str] = []

    try:
        batch_fields, batch_rows = read_table(BATCH_001)
        dev_fields, dev_rows = read_table(DEV_ITEMS)
    except (OSError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    try:
        codebook_rows = read_codebook_answers()
    except (OSError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    # --- batch_001.csv: the input for L1 and L3 -------------------------------
    if batch_fields != BATCH_FIELDS:
        problems.append(
            f"batch_001.csv: header is {','.join(batch_fields)}, "
            f"expected {','.join(BATCH_FIELDS)}"
        )
    if len(batch_rows) != EXPECTED_BATCH_ROWS:
        problems.append(
            f"batch_001.csv: {len(batch_rows)} rows, expected {EXPECTED_BATCH_ROWS}"
        )
    batch_ids = [(row.get("id") or "").strip() for row in batch_rows]
    if any(not row_id for row_id in batch_ids):
        problems.append("batch_001.csv: a row has an empty id")
    duplicate_batch = sorted(
        row_id for row_id, n in Counter(batch_ids).items() if n > 1
    )
    if duplicate_batch:
        problems.append(
            f"batch_001.csv: duplicate id(s): {', '.join(duplicate_batch)}"
        )

    # --- dev_items.csv: the source for t2_dev.csv -----------------------------
    missing_dev_fields = {"item_id", "question_text", "answer_text"} - set(dev_fields)
    if missing_dev_fields:
        problems.append(
            "dev_items.csv: missing column(s): "
            + ", ".join(sorted(missing_dev_fields))
        )
    if len(dev_rows) != EXPECTED_DEV_ROWS:
        problems.append(
            f"dev_items.csv: {len(dev_rows)} rows, expected {EXPECTED_DEV_ROWS}"
        )
    dev_ids = [(row.get("item_id") or "").strip() for row in dev_rows]
    duplicate_dev = sorted(row_id for row_id, n in Counter(dev_ids).items() if n > 1)
    if duplicate_dev:
        problems.append(
            f"dev_items.csv: duplicate item_id(s): {', '.join(duplicate_dev)}"
        )

    # --- codebook.md section 4: the source for t2_key.csv ---------------------
    if len(codebook_rows) != EXPECTED_DEV_ROWS:
        problems.append(
            f"codebook.md section 4: {len(codebook_rows)} rows, "
            f"expected {EXPECTED_DEV_ROWS}"
        )
    codebook_ids = [row["item_id"] for row in codebook_rows]
    duplicate_codebook = sorted(
        row_id for row_id, n in Counter(codebook_ids).items() if n > 1
    )
    if duplicate_codebook:
        problems.append(
            "codebook.md section 4: duplicate item_id(s): "
            + ", ".join(duplicate_codebook)
        )
    absent = [item_id for item_id in dev_ids if item_id not in set(codebook_ids)]
    if absent:
        problems.append(
            "item_id missing from the codebook.md section 4 table: "
            + ", ".join(absent)
        )
    for row in codebook_rows:
        for field in ("type", "difficulty", "needs_figure"):
            if row[field] not in ALLOWED[field]:
                problems.append(
                    f"codebook.md section 4: {row['item_id']} has {field}="
                    f"{row[field]!r}, not an allowed value"
                )

    # --- t3_reversed.csv: batch_001 with the data rows reversed --------------
    reversed_rows = list(reversed(batch_rows))
    if [row["id"] for row in reversed_rows] != list(reversed(batch_ids)):
        problems.append("t3_reversed.csv: row order is not the reverse of batch_001")

    # --- t2_dev.csv and t2_key.csv -------------------------------------------
    by_item_id = {row["item_id"]: row for row in codebook_rows}
    dev_out: list[dict[str, str]] = []
    key_out: list[dict[str, str]] = []
    for number, (item_id, dev_row) in enumerate(zip(dev_ids, dev_rows), start=1):
        test_id = f"{KEY_PREFIX}{number:02d}"
        question = dev_row.get("question_text") or ""
        answer = dev_row.get("answer_text") or ""
        if not question.strip():
            problems.append(f"dev_items.csv {item_id}: empty question_text")
        dev_out.append(
            {
                "id": test_id,
                "kind": T2_DEV_KIND,
                "question": question,
                "answer": answer,
            }
        )
        answer_row = by_item_id.get(item_id)
        if answer_row is None:
            continue
        key_out.append(
            {
                "id": test_id,
                "item_id": item_id,
                "type": answer_row["type"],
                "difficulty": answer_row["difficulty"],
                "needs_figure": answer_row["needs_figure"],
            }
        )

    if len(key_out) != EXPECTED_DEV_ROWS:
        problems.append(
            f"t2_key.csv: {len(key_out)} rows, expected {EXPECTED_DEV_ROWS}"
        )
    key_ids = [row["id"] for row in key_out]
    expected_key_ids = [
        f"{KEY_PREFIX}{number:02d}" for number in range(1, len(dev_rows) + 1)
    ]
    if key_ids != expected_key_ids:
        problems.append("t2_key.csv: ids are not t2_01 ... in dev-file order")

    # --- print the plan, then either stop or write ----------------------------
    print("Labeller test inputs")
    print(f"  source batch:  {display_path(BATCH_001)}  {len(batch_rows)} rows")
    print(f"  source dev:    {display_path(DEV_ITEMS)}  {len(dev_rows)} rows")
    print(f"  codebook:      {display_path(CODEBOOK)} section 4  "
          f"{len(codebook_rows)} rows")
    print()
    print(f"  {'file':<18} {'rows':>4}  {'columns':<36}  note")
    print(f"  {'t1_run1.csv':<18} {len(batch_rows):>4}  {'id,kind,question,answer':<36}"
          "  byte copy of batch_001")
    print(f"  {'t1_run2.csv':<18} {len(batch_rows):>4}  {'id,kind,question,answer':<36}"
          "  byte copy of batch_001")
    print(f"  {'t3_reversed.csv':<18} {len(batch_rows):>4}  {'id,kind,question,answer':<36}"
          "  batch_001, rows reversed")
    print(f"  {'t2_dev.csv':<18} {len(dev_out):>4}  {'id,kind,question,answer':<36}"
          "  dev items, ids t2_NN")
    print(f"  {'t2_key.csv':<18} {len(key_out):>4}  "
          f"{'id,item_id,type,difficulty,needs_figure':<36}  codebook section 4")
    print()

    if LABELS_TEST_DIR.is_dir():
        existing = sorted(path.name for path in LABELS_TEST_DIR.glob("*.csv"))
        if existing:
            print(
                f"WARNING: {display_path(LABELS_TEST_DIR)}/ already holds "
                f"{len(existing)} file(s); labels made from the current inputs "
                "become stale when this script rewrites them."
            )
            print()

    if problems:
        print(f"ERROR: {len(problems)} problem(s); no file written", file=sys.stderr)
        for problem in problems:
            print(f"  - {problem}", file=sys.stderr)
        return 1

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(BATCH_001, OUT_DIR / "t1_run1.csv")
    shutil.copyfile(BATCH_001, OUT_DIR / "t1_run2.csv")
    write_table(OUT_DIR / "t3_reversed.csv", BATCH_FIELDS, reversed_rows)
    write_table(OUT_DIR / "t2_dev.csv", BATCH_FIELDS, dev_out)
    write_table(OUT_DIR / "t2_key.csv", KEY_FIELDS, key_out)

    # --- verify what landed on disk ------------------------------------------
    written = [
        ("t1_run1.csv", len(batch_rows)),
        ("t1_run2.csv", len(batch_rows)),
        ("t3_reversed.csv", len(batch_rows)),
        ("t2_dev.csv", len(dev_out)),
        ("t2_key.csv", len(key_out)),
    ]
    source_bytes = BATCH_001.read_bytes()
    for name, expected in written:
        path = OUT_DIR / name
        raw = path.read_bytes()
        if not raw.startswith(b"\xef\xbb\xbf"):
            problems.append(f"{name}: no UTF-8 byte-order mark")
        if b"\r\n" in raw:
            problems.append(f"{name}: CRLF line ending")
        try:
            fields, rows = read_table(path)
        except (OSError, RuntimeError) as exc:
            problems.append(f"{name}: {exc}")
            continue
        if len(rows) != expected:
            problems.append(f"{name}: {len(rows)} rows on disk, expected {expected}")
        if name.startswith("t1_run") and raw != source_bytes:
            problems.append(f"{name}: not a byte copy of batch_001.csv")
        print(f"  wrote {display_path(path)}  {len(rows)} rows, "
              f"{','.join(fields)}")

    if problems:
        print(
            f"\nERROR: {len(problems)} problem(s) after writing; "
            f"the files in {display_path(OUT_DIR)}/ are left in place",
            file=sys.stderr,
        )
        for problem in problems:
            print(f"  - {problem}", file=sys.stderr)
        return 1

    total = sum(count for _, count in written)
    print()
    print(
        f"Wrote {len(written)} files to {display_path(OUT_DIR)}/ "
        f"({total} rows total)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
