#!/usr/bin/env python
"""09: draw run 2's sample of batches and copy their inputs.

Run from the repository root with:

    uv run python src/09_sample_rerun.py --dry-run
    uv run python src/09_sample_rerun.py

Reads (never modified)
----------------------
derived/label_batches/batch_NNN.csv
    The labeller inputs, columns id,kind,question,answer.
derived/exam_batches/ebatch_NNN.csv
    The examiner inputs, columns item_id,question,answer,rank,card_id,
    front,back; the configured cards per item and items per batch.

Writes
------
runs/run2/inputs/<name>.csv
    A byte-for-byte copy of each sampled input: the configured number of
    label and exam batches.  Nothing else in the repository is written.
runs/run2/sample.csv
    One row per copied file: kind,input_file,rows,items,copied_to.
    kind is label or exam; rows is the data rows in the input file; items is
    rows / 15 for an exam batch and empty for a label batch; copied_to is the
    run-2 path the file was copied to.

With --dry-run the same table is printed and nothing at all is written.

The sample is fixed by plan.md, "Run 2 and re-run" step 2: the configured
seed and counts, one random.Random stream, the label batches drawn first.
Names come from the folder sorted by name, so the draw never depends on the
file system's order.  Run-2 inputs are frozen: if a target file already
exists, the script stops rather than overwrite it.

Standard library only.  No model calls, no clock, no randomness beyond the
fixed seed.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import random
import re
import shutil
import sys
from pathlib import Path

from course_paths import ROOT, course_root, load_config
COURSE_NAME, COURSE_ROOT = course_root()
LABEL_IN = COURSE_ROOT / "derived" / "label_batches"
EXAM_IN = COURSE_ROOT / "derived" / "exam_batches"
RUN2 = COURSE_ROOT / "runs" / "run2"
INPUTS = RUN2 / "inputs"
SAMPLE = RUN2 / "sample.csv"

CONFIG = load_config(COURSE_ROOT)
LABELS_CSV = COURSE_ROOT / "derived" / "labels.csv"
ITEMS_CSV = COURSE_ROOT / "derived" / "items.csv"

SEED = CONFIG["seeds"]["run2"]  # plan.md, "Run 2 and re-run", step 2
K_LABEL = CONFIG["samples"]["run2_label"]
K_EXAM = CONFIG["samples"]["run2_exam"]
ROWS_PER_ITEM = CONFIG["batches"]["top_n"]
LABEL_NAME = re.compile(r"batch_\d{3}\.csv")
EXAM_NAME = re.compile(r"ebatch_\d{3}\.csv")
SAMPLE_FIELDS = ["kind", "input_file", "rows", "items", "copied_to"]


def display_path(path: Path) -> str:
    """Repo-relative path with forward slashes, like the other src scripts."""
    for base in (COURSE_ROOT, ROOT):
        try:
            return path.relative_to(base).as_posix()
        except ValueError:
            pass
    return str(path)


def list_inputs(directory: Path, pattern: re.Pattern[str], expected: int,
                what: str) -> list[Path]:
    """The input files of one folder, sorted by name, or a stop."""
    if not directory.is_dir():
        raise SystemExit(f"error: {display_path(directory)} is not a folder")
    paths = sorted(
        path for path in directory.iterdir()
        if path.is_file() and pattern.fullmatch(path.name)
    )
    if len(paths) != expected:
        raise SystemExit(
            f"error: {display_path(directory)} has {len(paths)} {what} files, "
            f"expected {expected}"
        )
    return paths


def count_rows(path: Path) -> int:
    """Data rows in one CSV, counted with csv.reader so a quoted newline is one row."""
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.reader(handle))
    return max(len(rows) - 1, 0)


def draw(label_paths: list[Path],
         exam_paths: list[Path]) -> tuple[list[Path], list[Path]]:
    """The plan's sample: one seed 50 stream, labels first, then exams."""
    rng = random.Random(SEED)
    label_pick = sorted(rng.sample(label_paths, K_LABEL), key=lambda path: path.name)
    exam_pick = sorted(rng.sample(exam_paths, K_EXAM), key=lambda path: path.name)
    return label_pick, exam_pick


def build_rows(label_pick: list[Path],
               exam_pick: list[Path]) -> list[dict[str, str]]:
    """The six sample.csv rows, in label-then-exam order."""
    rows: list[dict[str, str]] = []
    for path in label_pick:
        rows.append({
            "kind": "label",
            "input_file": path.name,
            "rows": str(count_rows(path)),
            "items": "",
            "copied_to": display_path(INPUTS / path.name),
        })
    for path in exam_pick:
        n_rows = count_rows(path)
        if n_rows % ROWS_PER_ITEM:
            raise SystemExit(
                f"error: {path.name} has {n_rows} rows, not a multiple of "
                f"{ROWS_PER_ITEM}; the examiner input does not have "
                f"{ROWS_PER_ITEM} cards per item"
            )
        rows.append({
            "kind": "exam",
            "input_file": path.name,
            "rows": str(n_rows),
            "items": str(n_rows // ROWS_PER_ITEM),
            "copied_to": display_path(INPUTS / path.name),
        })
    return rows


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Draw run 2's sample of label and exam batches and copy "
                    "their inputs to runs/run2/inputs/."
    )
    parser.add_argument("--course", metavar="NAME",
                        help="course under courses/ (default: the only one)")
    parser.add_argument("--dry-run", action="store_true",
                        help="print the sample and write nothing")
    args = parser.parse_args(argv)

    expected_label = math.ceil(
        count_rows(LABELS_CSV) / CONFIG["batches"]["label_batch_size"]
    )
    expected_exam = math.ceil(
        count_rows(ITEMS_CSV) / CONFIG["batches"]["exam_batch_size"]
    )
    label_paths = list_inputs(LABEL_IN, LABEL_NAME, expected_label, "label batch")
    exam_paths = list_inputs(EXAM_IN, EXAM_NAME, expected_exam, "exam batch")
    print(f"inputs: {len(label_paths)} label batches, {len(exam_paths)} exam "
          "batches, 0 dropped")

    label_pick, exam_pick = draw(label_paths, exam_paths)
    rows = build_rows(label_pick, exam_pick)

    print(f"sample, seed {SEED}: {K_LABEL} of {len(label_paths)} label batches, "
          f"{K_EXAM} of {len(exam_paths)} exam batches")
    for row in rows:
        unit = f"{row['items']} items" if row["items"] else f"{row['rows']} rows"
        print(f"  {row['kind']:<5} {row['input_file']:<16} {unit:>10} -> "
              f"{row['copied_to']}")

    if args.dry_run:
        print("dry run: nothing written")
        return 0

    targets = [INPUTS / row["input_file"] for row in rows]
    existing = [display_path(path) for path in targets + [SAMPLE] if path.exists()]
    if existing:
        print("error: run-2 inputs are frozen and these already exist: "
              + ", ".join(existing))
        print("       remove runs/run2/ yourself if this is a fresh run; "
              "this script does not delete anything")
        return 1

    INPUTS.mkdir(parents=True, exist_ok=True)
    for path in label_pick + exam_pick:
        shutil.copyfile(path, INPUTS / path.name)

    with SAMPLE.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=SAMPLE_FIELDS,
                                lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    print(f"copied {K_LABEL} label and {K_EXAM} exam input files to "
          f"{display_path(INPUTS)}, 6 files")
    print(f"wrote {display_path(SAMPLE)} ({len(rows)} rows x "
          f"{len(SAMPLE_FIELDS)} columns)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
