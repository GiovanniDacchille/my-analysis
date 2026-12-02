#!/usr/bin/env python
"""09b: run 2 vs run 1 on the sampled batches.

Run from the repository root with:

    uv run python src/09b_compare_runs.py --self-test
    uv run python src/09b_compare_runs.py

Reads (never modified)
----------------------
runs/run2/sample.csv
    kind,input_file,rows,items,copied_to: what src/09_sample_rerun.py copied.
runs/run2/inputs/<name>.csv
    The run-2 inputs, to check the ids and their order.
runs/run2/labels/<name>.csv        (written by the labeller in run 2)
runs/run2/coverage/<name>.csv      (written by the examiner in run 2)
derived/labels/<name>.csv
    Run 1's labels for the same sample.
derived/coverage/<name>.csv
    Run 1's coverage for the same sample.
derived/label_batches/ and derived/exam_batches/
    The inputs of both runs; --self-test uses run 1's own files.
git
    Only for the old-versions section: git diff and git show.

Writes
------
runs/run2/run_comparison.md
    The hard-check results first, then the agreement per field (run 2 vs
    run 1) and the old vs new comparison for run 1's relabelled batches, with
    every difference listed by id.  Nothing else is written, ever.

    With --self-test nothing is written: run 1 is compared with itself in
    memory and every field must agree 100%.

Checks, in this order
---------------------
1. Hard checks on each run-2 file, before any agreement is computed: the
   header exactly as in 03/03i; one row per input id; the same ids in the
   same order; the allowed values; difficulty = advanced exactly when
   steps >= 3; coverage = the level its needs and covered give; card_ids at
   most 3, each one of that item's own shortlisted cards, empty exactly when
   covered is 0.  A row with more than 6 fields is repaired the way 03 and
   03i repair it (evidence is fields 6..n rejoined with ","), but only when
   fields 1-5 pass; it is listed as repaired.  Fewer than 6 fields is a hard
   failure.
2. Agreement per field, run 2 vs run 1, over the sampled files.  The
   three plan.md names come first (type, difficulty, coverage level); steps,
   needs, covered and card ids follow as extra, descriptive columns.  Rows
   are paired by id, never by position.
3. Old vs new for run 1's relabelled batches, if git has the old versions:
   the old version in OLD_COMMIT (3d2f54a) vs the run-1 file as it is now.
   The old version gets the same hard checks, and its problems are counted
   and listed, never discarded.  Rows are paired by id.  The file list comes
   from git, never from a hardcoded list of names.

Evidence text is a soft check only: a span that is not present in the item is
listed and never fails the run, because that is 03's and 03i's job.  09b's
hard checks are the four plan.md names.

Exit code 0 when every hard check passes, 1 otherwise.  The report is written
either way, so a failure has a record.

Standard library only, no randomness, no model calls.
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import re
import subprocess
import sys
from pathlib import Path

from course_paths import ROOT, course_root, load_config
COURSE_NAME, COURSE_ROOT = course_root()
RUN2 = COURSE_ROOT / "runs" / "run2"
SAMPLE = RUN2 / "sample.csv"
INPUTS = RUN2 / "inputs"
RUN2_LABELS = RUN2 / "labels"
RUN2_COVERAGE = RUN2 / "coverage"
OUT_MD = RUN2 / "run_comparison.md"
RUN1_LABELS = COURSE_ROOT / "derived" / "labels"
RUN1_COVERAGE = COURSE_ROOT / "derived" / "coverage"
LABEL_IN = COURSE_ROOT / "derived" / "label_batches"
EXAM_IN = COURSE_ROOT / "derived" / "exam_batches"

OLD_COMMIT = "3d2f54a"  # last commit before the 21 batches were relabelled
OLD_END = "b2781a6"     # first commit after the relabel; fixes the diff to the 21
LABEL_FIELDS = ["id", "type", "difficulty", "steps", "needs_figure", "evidence"]
COVER_FIELDS = ["item_id", "coverage", "needs", "covered", "card_ids", "evidence"]
LABEL_INPUT_FIELDS = ["id", "kind", "question", "answer"]
EXAM_INPUT_FIELDS = ["item_id", "question", "answer", "rank", "card_id",
                     "front", "back"]
TYPES = ["recall", "compute", "code", "other/unclear"]
DIFFICULTIES = ["basic", "advanced"]
LEVELS = ["none", "partial", "full"]
ADVANCED_MIN_STEPS = 3
MAX_CARD_IDS = 3

CONFIG = load_config(COURSE_ROOT)
ROWS_PER_ITEM = CONFIG["batches"]["top_n"]


def _count_rows(path: Path) -> int:
    """Number of data rows in a derived CSV."""
    if not path.is_file():
        raise RuntimeError(f"missing input: {path}")
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return sum(1 for _ in csv.DictReader(handle))


EXPECTED_LABEL_ROWS = _count_rows(COURSE_ROOT / "derived" / "labels.csv")
EXPECTED_ITEMS = _count_rows(COURSE_ROOT / "derived" / "items.csv")

DIGITS = re.compile(r"\d+")
BATCH_NAME = re.compile(r"batch_\d{3}\.csv")
EBATCH_NAME = re.compile(r"ebatch_\d{3}\.csv")
LABEL_REPORT_FIELDS = ["type", "difficulty", "steps"]
COVER_REPORT_FIELDS = ["coverage", "needs", "covered"]

Rows = list[dict[str, str]]
Pair = tuple[str, dict[str, str] | None, dict[str, str] | None]


def display_path(path: Path) -> str:
    for base in (COURSE_ROOT, ROOT):
        try:
            return path.relative_to(base).as_posix()
        except ValueError:
            pass
    return str(path)


def read_rows(path: Path) -> list[list[str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.reader(handle))


def split_row(row: list[str], fields: list[str]) -> tuple[dict[str, str], bool]:
    """The six values of one row, and whether extra fields were rejoined.

    Same rule as 03 (docstring: "more than 6 fields ... rejoined") and 03i.
    """
    values = {name: row[index] for index, name in enumerate(fields[:-1])}
    values[fields[-1]] = ",".join(row[len(fields) - 1:])
    return values, len(row) > len(fields)


def read_label_input(path: Path) -> list[str] | None:
    """The ids of one label batch input, in file order, or None if malformed."""
    rows = read_rows(path)
    if not rows or rows[0] != LABEL_INPUT_FIELDS:
        return None
    return [row[0] if row else "" for row in rows[1:]]


def read_exam_input(path: Path) -> tuple[list[str], dict[str, set[str]]] | None:
    """The item ids in file order and each item's own card ids, or None."""
    rows = read_rows(path)
    if not rows or rows[0] != EXAM_INPUT_FIELDS:
        return None
    ids: list[str] = []
    cards: dict[str, set[str]] = {}
    for row in rows[1:]:
        if len(row) < 5:
            return None
        item_id, card_id = row[0], row[4]
        if item_id not in cards:
            cards[item_id] = set()
            ids.append(item_id)
        cards[item_id].add(card_id)
    if len(ids) * ROWS_PER_ITEM != len(rows) - 1:
        return None
    return ids, cards


def check_label(rows: list[list[str]], input_ids: list[str]
                ) -> tuple[Rows, list[str], list[str]]:
    """Hard-check one labels file. Return (rows, problems, repaired ids)."""
    problems: list[str] = []
    repaired: list[str] = []
    if not rows or rows[0] != LABEL_FIELDS:
        return [], [f"header {rows[0] if rows else []} is not {LABEL_FIELDS}"], []
    data = rows[1:]
    if len(data) != len(input_ids):
        problems.append(f"{len(data)} rows, the input has {len(input_ids)}")
    checked: Rows = []
    for position, row in enumerate(data, start=2):
        if len(row) < len(LABEL_FIELDS):
            problems.append(f"line {position}: {len(row)} fields, expected 6")
            continue
        values, rejoined = split_row(row, LABEL_FIELDS)
        row_id = values["id"]
        if position - 2 < len(input_ids) and row_id != input_ids[position - 2]:
            problems.append(
                f"line {position}: id {row_id!r}, the input has "
                f"{input_ids[position - 2]!r}"
            )
        if values["type"] not in TYPES:
            problems.append(f"{row_id}: type {values['type']!r}")
        if values["difficulty"] not in DIFFICULTIES:
            problems.append(f"{row_id}: difficulty {values['difficulty']!r}")
        if not DIGITS.fullmatch(values["steps"]):
            problems.append(f"{row_id}: steps {values['steps']!r}")
        else:
            expected = ("advanced" if int(values["steps"]) >= ADVANCED_MIN_STEPS
                        else "basic")
            if values["difficulty"] != expected:
                problems.append(
                    f"{row_id}: difficulty {values['difficulty']!r} with "
                    f"steps {values['steps']}"
                )
        if values["needs_figure"] not in ("yes", "no"):
            problems.append(f"{row_id}: needs_figure {values['needs_figure']!r}")
        if rejoined:
            repaired.append(row_id)
        checked.append(values)
    return checked, problems, repaired


def check_coverage(rows: list[list[str]], input_ids: list[str],
                   cards_by_item: dict[str, set[str]]
                   ) -> tuple[Rows, list[str], list[str]]:
    """Hard-check one coverage file. Return (rows, problems, repaired ids)."""
    problems: list[str] = []
    repaired: list[str] = []
    if not rows or rows[0] != COVER_FIELDS:
        return [], [f"header {rows[0] if rows else []} is not {COVER_FIELDS}"], []
    data = rows[1:]
    if len(data) != len(input_ids):
        problems.append(f"{len(data)} rows, the input has {len(input_ids)} items")
    checked: Rows = []
    for position, row in enumerate(data, start=2):
        if len(row) < len(COVER_FIELDS):
            problems.append(f"line {position}: {len(row)} fields, expected 6")
            continue
        values, rejoined = split_row(row, COVER_FIELDS)
        item_id = values["item_id"]
        if position - 2 < len(input_ids) and item_id != input_ids[position - 2]:
            problems.append(
                f"line {position}: item_id {item_id!r}, the input has "
                f"{input_ids[position - 2]!r}"
            )
        level = values["coverage"]
        needs_text, covered_text = values["needs"], values["covered"]
        needs = int(needs_text) if DIGITS.fullmatch(needs_text) else None
        covered = int(covered_text) if DIGITS.fullmatch(covered_text) else None
        if level not in LEVELS:
            problems.append(f"{item_id}: coverage {level!r}")
        if needs is None or covered is None:
            problems.append(
                f"{item_id}: needs {needs_text!r} / covered {covered_text!r}")
        else:
            if covered > needs:
                problems.append(f"{item_id}: covered {covered} above needs {needs}")
            expected = ("none" if covered == 0
                        else "full" if covered == needs else "partial")
            if level != expected:
                problems.append(f"{item_id}: level {level!r} but {covered}/{needs}")
        ids = [card for card in values["card_ids"].split(";") if card]
        if values["card_ids"].strip() and not ids:
            problems.append(f"{item_id}: card_ids {values['card_ids']!r}")
        if len(ids) > MAX_CARD_IDS:
            problems.append(f"{item_id}: {len(ids)} card ids, at most 3")
        if covered == 0 and ids:
            problems.append(f"{item_id}: {len(ids)} card ids with covered 0")
        if covered not in (None, 0) and not ids:
            problems.append(f"{item_id}: no card ids with covered {covered}")
        own = cards_by_item.get(item_id, set())
        for card in ids:
            if card not in own:
                problems.append(
                    f"{item_id}: card {card} is not one of its "
                    f"{ROWS_PER_ITEM}"
                )
        if rejoined:
            repaired.append(item_id)
        checked.append(values)
    return checked, problems, repaired


def align(old_rows: Rows, new_rows: Rows, key: str) -> tuple[list[Pair], list[str]]:
    """Pair two sets of rows by id, never by position.

    The pairs follow the new rows' order, then any id only the old side has.
    Return (pairs, ids present on one side only).
    """
    old_by_id: dict[str, dict[str, str]] = {}
    for row in old_rows:
        old_by_id.setdefault(row[key], row)
    new_by_id: dict[str, dict[str, str]] = {}
    for row in new_rows:
        new_by_id.setdefault(row[key], row)
    pairs: list[Pair] = [(row_id, old_by_id.get(row_id), row)
                         for row_id, row in new_by_id.items()]
    pairs += [(row_id, row, None) for row_id, row in old_by_id.items()
              if row_id not in new_by_id]
    missing = [row_id for row_id, old, new in pairs if old is None or new is None]
    return pairs, missing


def field_pairs(pairs: list[Pair], fields: list[str]) -> dict[str, list[tuple[str, str]]]:
    """One (old, new) string pair per row per field; a missing side is empty."""
    out: dict[str, list[tuple[str, str]]] = {field: [] for field in fields}
    for _, old, new in pairs:
        for field in fields:
            out[field].append((old[field] if old else "",
                               new[field] if new else ""))
    return out


def agreement(pairs: list[tuple[str, str]]) -> tuple[int, int, float]:
    """(n, agreements, percent) for one field's old/new pairs."""
    n = len(pairs)
    agree = sum(1 for old, new in pairs if old == new)
    return n, agree, (100.0 * agree / n if n else 0.0)


def jaccard(old_ids: str, new_ids: str) -> float:
    old = {card for card in old_ids.split(";") if card}
    new = {card for card in new_ids.split(";") if card}
    if not old and not new:
        return 1.0
    return len(old & new) / len(old | new)


def git(*args: str) -> subprocess.CompletedProcess[str] | None:
    """One git call in the repository root, or None when git is not usable."""
    try:
        return subprocess.run(
            ["git", *args], cwd=ROOT, capture_output=True, text=True,
            encoding="utf-8", errors="replace",
        )
    except OSError:
        return None


def field_table(pairs_by_field: dict[str, list[tuple[str, str]]],
                title: str) -> list[str]:
    """The markdown table for one group of fields."""
    lines = [f"| {title} | n | agree | % |", "|---|---|---|---|"]
    for field, pairs in pairs_by_field.items():
        n, agree, pct = agreement(pairs)
        lines.append(f"| {field} | {n} | {agree} | {pct:.1f} |")
    return lines


def diff_lines(pairs: list[Pair], fields: list[str], name: str) -> list[str]:
    """One line per field that differs, with the id and both values."""
    lines: list[str] = []
    for row_id, old, new in pairs:
        for field in fields:
            old_value = old[field] if old else "<missing>"
            new_value = new[field] if new else "<missing>"
            if old_value != new_value:
                lines.append(f"- {name} {row_id} {field}: "
                             f"{old_value!r} -> {new_value!r}")
    return lines


def self_test() -> int:
    """Compare run 1 with itself in memory. 100% or fail. Write nothing."""
    print("self-test: run 1 against itself, in memory, nothing written")
    label_files = sorted(
        path for path in RUN1_LABELS.iterdir() if BATCH_NAME.fullmatch(path.name)
    )
    cover_files = sorted(
        path for path in RUN1_COVERAGE.iterdir() if EBATCH_NAME.fullmatch(path.name)
    )
    problems: list[str] = []
    label_rows = 0
    item_rows = 0
    card_equal = 0
    for path in label_files:
        input_ids = read_label_input(LABEL_IN / path.name)
        if input_ids is None:
            problems.append(f"{path.name}: input is malformed")
            continue
        values, found, _ = check_label(read_rows(path), input_ids)
        problems += [f"{path.name}: {problem}" for problem in found]
        pairs, _ = align(values, [dict(row) for row in values], "id")
        for _, old, new in pairs:
            label_rows += 1
            for field in LABEL_REPORT_FIELDS:
                if old is None or new is None or old[field] != new[field]:
                    problems.append(f"{path.name}: {field} differs from itself")
    for path in cover_files:
        pair = read_exam_input(EXAM_IN / path.name)
        if pair is None:
            problems.append(f"{path.name}: input is malformed")
            continue
        input_ids, cards = pair
        values, found, _ = check_coverage(read_rows(path), input_ids, cards)
        problems += [f"{path.name}: {problem}" for problem in found]
        pairs, _ = align(values, [dict(row) for row in values], "item_id")
        for _, old, new in pairs:
            item_rows += 1
            for field in COVER_REPORT_FIELDS:
                if old is None or new is None or old[field] != new[field]:
                    problems.append(f"{path.name} {old or new}: {field} differs "
                                    "from itself")
            if old is not None and new is not None:
                if jaccard(old["card_ids"], new["card_ids"]) != 1.0:
                    problems.append(f"{path.name}: card_ids differ from itself")
                else:
                    card_equal += 1

    print(f"hard checks: {len(label_files)} label files, {len(cover_files)} "
          f"coverage files, {len(problems)} problem(s)")
    for problem in problems[:20]:
        print(f"  {problem}")
    print(f"  label rows {label_rows} (expected {EXPECTED_LABEL_ROWS:,}), "
          f"items {item_rows} (expected {EXPECTED_ITEMS})")
    print(f"  card_ids identical on {card_equal}/{item_rows} items")
    ok = (not problems and label_rows == EXPECTED_LABEL_ROWS
          and item_rows == EXPECTED_ITEMS and card_equal == item_rows)
    if not ok:
        print("self-test FAIL")
        return 1
    print("self-test PASS: every field agrees 100% with itself, hard checks 0; "
          "nothing written")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check run 2's sampled files, then compare them with run 1."
    )
    parser.add_argument("--course", metavar="NAME",
                        help="course under courses/ (default: the only one)")
    parser.add_argument("--self-test", action="store_true",
                        help="compare run 1 with itself in memory and write nothing")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()

    if not SAMPLE.is_file():
        print(f"error: {display_path(SAMPLE)} is missing; run "
              "src/09_sample_rerun.py first")
        return 1
    with SAMPLE.open("r", encoding="utf-8-sig", newline="") as handle:
        sample = list(csv.DictReader(handle))
    if len(sample) != 6:
        print(f"error: {display_path(SAMPLE)} has {len(sample)} rows, expected 6")
        return 1
    print(f"sample: {len(sample)} files, 0 dropped")

    problems: list[str] = []
    repaired: list[str] = []
    label_checks: list[tuple[str, list[Pair], list[str]]] = []
    cover_checks: list[tuple[str, list[Pair], list[str]]] = []
    for record in sample:
        kind = (record.get("kind") or "").strip()
        name = (record.get("input_file") or "").strip()
        if kind == "label":
            input_ids = read_label_input(INPUTS / name)
            run2_path = RUN2_LABELS / name
            run1_path = RUN1_LABELS / name
        elif kind == "exam":
            pair = read_exam_input(INPUTS / name)
            input_ids = pair[0] if pair else None
            run2_path = RUN2_COVERAGE / name
            run1_path = RUN1_COVERAGE / name
        else:
            problems.append(f"{name or 'a row'}: kind {kind!r} is not label or exam")
            continue
        if input_ids is None:
            problems.append(f"{name}: the run-2 input is missing or malformed")
            continue
        if not run2_path.is_file():
            problems.append(f"{name}: {display_path(run2_path)} was not written")
            continue
        if not run1_path.is_file():
            problems.append(f"{name}: {display_path(run1_path)} is missing")
            continue
        if kind == "label":
            run2_values, found, fixed = check_label(read_rows(run2_path), input_ids)
            run1_values, run1_found, _ = check_label(read_rows(run1_path), input_ids)
            pairs, missing = align(run1_values, run2_values, "id")
            label_checks.append((name, pairs, missing))
        else:
            cards = pair[1]
            run2_values, found, fixed = check_coverage(
                read_rows(run2_path), input_ids, cards)
            run1_values, run1_found, _ = check_coverage(
                read_rows(run1_path), input_ids, cards)
            pairs, missing = align(run1_values, run2_values, "item_id")
            cover_checks.append((name, pairs, missing))
        problems += [f"{name}: {problem}" for problem in found]
        problems += [f"run 1 {name}: {problem}" for problem in run1_found]
        problems += [f"{name}: id {row_id} is on one side only" for row_id in missing]
        repaired += [f"{name} {row_id}" for row_id in fixed]
        print(f"  {kind:<5} {name:<16} {len(run2_values)} rows, "
              f"{len(found)} problem(s)")

    label_pairs: dict[str, list[tuple[str, str]]] = {
        field: [] for field in LABEL_REPORT_FIELDS
    }
    for _, pairs, _ in label_checks:
        for field, values in field_pairs(pairs, LABEL_REPORT_FIELDS).items():
            label_pairs[field] += values
    cover_pairs: dict[str, list[tuple[str, str]]] = {
        field: [] for field in COVER_REPORT_FIELDS
    }
    card_pairs: list[tuple[str, str]] = []
    for _, pairs, _ in cover_checks:
        for field, values in field_pairs(pairs, COVER_REPORT_FIELDS).items():
            cover_pairs[field] += values
        card_pairs += [(old["card_ids"] if old else "",
                        new["card_ids"] if new else "") for _, old, new in pairs]

    lines = [
        "# Run 2 vs run 1",
        "",
        "Made by `src/09b_compare_runs.py` from `runs/run2/sample.csv` and the six "
        "run-2 files.  No model calls and no randomness; every number on this page "
        "comes from the files named here.  Rows are paired by id, not by position.",
        "",
        "## Hard checks",
        "",
    ]
    if problems:
        lines.append(f"{len(problems)} problem(s).  The run-2 files are not accepted.")
        lines.append("")
        lines += [f"- {problem}" for problem in problems]
    else:
        lines.append(f"0 problems in {len(sample)} files.")
    lines += ["", "Repaired rows (more than 6 fields, evidence rejoined): "
              + (", ".join(repaired) if repaired else "none"), ""]

    lines += ["## Agreement, run 2 vs run 1 (sampled batches)", ""]
    lines += field_table(label_pairs, "Label field")
    lines += [""]
    lines += field_table(cover_pairs, "Coverage field")
    n_ids, agree_ids, pct_ids = agreement(card_pairs)
    lines.append(f"| card_ids (jaccard 1.0) | {n_ids} | {agree_ids} | "
                 f"{pct_ids:.1f} |")
    lines += ["", "Rows where a field differs:"]
    changed: list[str] = []
    for name, pairs, _ in label_checks:
        changed += diff_lines(pairs, LABEL_REPORT_FIELDS, name)
    for name, pairs, _ in cover_checks:
        changed += diff_lines(pairs, COVER_REPORT_FIELDS, name)
    lines += changed if changed else ["- none"]
    lines.append("")

    lines += ["## Old vs new, run 1's relabelled batches", ""]
    diff = git("diff", "--name-only", OLD_COMMIT, OLD_END, "--",
               "data/derived/labels")
    if diff is None or diff.returncode != 0:
        lines.append(f"`git diff` from {OLD_COMMIT} is not available here, so the "
                     "old versions were not compared.")
    else:
        names = sorted(
            Path(line.strip()).name for line in diff.stdout.splitlines()
            if BATCH_NAME.fullmatch(Path(line.strip()).name)
        )
        lines.append(f"{len(names)} batches differ from {OLD_COMMIT}: "
                     + ", ".join(names) + ".")
        lines.append("")
        old_pairs: dict[str, list[tuple[str, str]]] = {
            field: [] for field in LABEL_REPORT_FIELDS
        }
        old_changes: list[str] = []
        old_problems: list[str] = []
        skipped: list[str] = []
        checked_files = 0
        for name in names:
            shown = git("show", f"{OLD_COMMIT}:data/derived/labels/{name}")
            if shown is None or shown.returncode != 0:
                skipped.append(name)
                continue
            input_ids = read_label_input(LABEL_IN / name)
            if input_ids is None:
                skipped.append(name)
                continue
            old_values, found_old, _ = check_label(
                list(csv.reader(io.StringIO(shown.stdout))), input_ids)
            new_values, found_new, _ = check_label(read_rows(RUN1_LABELS / name),
                                                   input_ids)
            old_problems += [f"{name} (old version): {problem}"
                             for problem in found_old]
            old_problems += [f"{name} (current version): {problem}"
                             for problem in found_new]
            pairs, missing = align(old_values, new_values, "id")
            old_problems += [f"{name}: id {row_id} is on one side only"
                             for row_id in missing]
            checked_files += 1
            for field, values in field_pairs(pairs, LABEL_REPORT_FIELDS).items():
                old_pairs[field] += values
            old_changes += diff_lines(pairs, LABEL_REPORT_FIELDS, name)
        lines.append(f"Old-version hard checks: {len(old_problems)} problem(s) in "
                     f"{checked_files} files.")
        if old_problems:
            lines += [f"- {problem}" for problem in old_problems]
        lines += [""]
        lines += field_table(old_pairs, "Old vs new field")
        lines += ["", "Rows where a field differs:"]
        lines += old_changes if old_changes else ["- none"]
        if skipped:
            lines += ["", "Not compared (the old version or the input is missing): "
                      + ", ".join(skipped)]

    lines += [
        "",
        "## Notes",
        "",
        "- These figures are descriptive.  plan.md fixes no bar for the comparison.",
        f"- The {CONFIG['samples']['run2_label']} + "
        f"{CONFIG['samples']['run2_exam']} sample decides nothing about the "
        "run-1 labels as a whole.",
        "- Evidence text is not hard-checked here; that is 03's and 03i's job.  A span "
        "that is present in neither the item nor the cited cards would therefore pass "
        "this file.",
        "",
    ]

    OUT_MD.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {display_path(OUT_MD)} ({len(lines)} lines)")
    if problems:
        print(f"hard checks: {len(problems)} problem(s); the run-2 files are not "
              "accepted")
        return 1
    print("hard checks: 0 problems")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
