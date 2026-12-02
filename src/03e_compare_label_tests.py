#!/usr/bin/env python
"""Compare the labeller test outputs L1-L3 and write results/label_tests.md.

Run from the repository root with:

    uv run python src/03e_compare_label_tests.py

Reads
-----
derived/labels_test/t1_run1.csv
derived/labels_test/t1_run2.csv
    L1: batch_001 labelled in two fresh sessions; must agree by id.
derived/labels_test/t2_dev.csv
derived/label_tests/t2_key.csv
    L2: the 30 dev items, ids t2_01 ... t2_30, against their labels in
    codebook.md section 4.  t2_key.csv is written by src/03d_make_label_tests.py
    into the input folder and is denied to the labeller; it is read where it
    lies and never copied into derived/labels_test/.  The labeller's own
    output for this test is derived/labels_test/t2_dev.csv.
derived/labels_test/t3_reversed.csv
    L3: batch_001 with its rows reversed, against L1 run 1.

Writes
------
results/label_tests.md
    Rows compared, agreements per field, pass/fail against the bars in plan.md,
    and every disagreement.

Bars (plan.md, "Labeller tests", fixed 12/01/2026, before any test run):
    L1 and L3: ceil(0.95 x the label batch size); L2: ceil(0.9 x the dev size)

Rows are matched by id, never by row position: L3 holds the same rows in a
different order, so a positional match would test nothing.

Label values are checked against the codebook's allowed sets.  A value outside
them stops the run: an agreement counted on an illegal value would be wrong.

No random numbers and no model calls, so the same inputs give the same file.
Input freshness is checked against file times and reported on stdout only, so
this report does not change when the inputs are touched but not edited.

Stops without writing results/label_tests.md if a file is missing, a required
column is missing, a row has an empty id, an id is duplicated, the two id sets
differ, a row count is not the expected batch or dev size, or a label value
is not one of the codebook's allowed values.  This script never deletes a
label file.  It never copies or moves `t2_key.csv` either.
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import sys
from pathlib import Path

from course_paths import ROOT, course_root, load_config
COURSE_NAME, COURSE_ROOT = course_root()
LABELS_TEST_DIR = COURSE_ROOT / "derived" / "labels_test"
LABEL_TESTS_DIR = COURSE_ROOT / "derived" / "label_tests"
KEY_FILE = "t2_key.csv"  # the L2 answer key stays in the input folder
OUT_MD = COURSE_ROOT / "results" / "label_tests.md"

# codebook.md section 6, "Allowed labels"; the codebook is frozen at v1.
FIELDS = ["type", "difficulty", "needs_figure"]
ALLOWED = {
    "type": {"recall", "compute", "code", "other/unclear"},
    "difficulty": {"basic", "advanced"},
    "needs_figure": {"yes", "no"},
}
REQUIRED = ["id"] + FIELDS

CONFIG = load_config(COURSE_ROOT)
LABEL_BATCH_SIZE = CONFIG["batches"]["label_batch_size"]
DEV_SIZE = CONFIG["samples"]["dev"]

TESTS = [
    {
        "name": "L1",
        "what": "same input twice",
        "a": "t1_run1.csv",
        "b": "t1_run2.csv",
        "rows": LABEL_BATCH_SIZE,
        "bar": math.ceil(0.95 * LABEL_BATCH_SIZE),
        "detail": "`batch_001.csv` labelled in two fresh sessions",
    },
    {
        "name": "L2",
        "what": "codebook items",
        "a": "t2_dev.csv",
        "b": "t2_key.csv",
        "rows": DEV_SIZE,
        "bar": math.ceil(0.9 * DEV_SIZE),
        "detail": f"The {DEV_SIZE} dev items, ids replaced by `t2_01` ... "
                  f"`t2_{DEV_SIZE:02d}`, "
                  "against their labels in `codebook.md` section 4",
    },
    {
        "name": "L3",
        "what": "reversed order",
        "a": "t3_reversed.csv",
        "b": "t1_run1.csv",
        "rows": LABEL_BATCH_SIZE,
        "bar": math.ceil(0.95 * LABEL_BATCH_SIZE),
        "detail": "`batch_001.csv` with its rows reversed, against L1 run 1",
    },
]


class InputError(Exception):
    """One or more problems with the label files; nothing may be compared."""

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


def short_sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:12]


def read_labels(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    """Read one label file and check its shape and its label values."""
    if not path.is_file():
        raise InputError([f"missing input: {display_path(path)}"])
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        header = list(reader.fieldnames or [])
        rows = list(reader)

    missing = [column for column in REQUIRED if column not in header]
    if missing:
        raise InputError(
            [f"{path.name}: missing column(s): {', '.join(missing)}"]
        )

    problems: list[str] = []
    for row in rows:
        row_id = (row.get("id") or "").strip()
        if not row_id:
            problems.append(f"{path.name}: a row has an empty id")
            continue
        for field in FIELDS:
            value = (row.get(field) or "").strip()
            if value not in ALLOWED[field]:
                problems.append(
                    f"{path.name} {row_id}: {field}={value!r}, "
                    "not an allowed value"
                )
    if problems:
        raise InputError(problems)
    return header, rows


def pct(agreements: int, rows: int) -> str:
    return f"{agreements}/{rows} ({100 * agreements / rows:.1f}%)"


def passes(test: dict, field: str, result: dict) -> bool:
    return result["agree"][field] >= test["bar"]


def test_input(name: str, labels_dir: Path, key_dir: Path) -> Path:
    """Resolve one test file: the L2 key is read where 03d wrote it."""
    if name == KEY_FILE:
        return key_dir / name
    return labels_dir / name


def collect(test: dict, labels_dir: Path, key_dir: Path) -> dict:
    """Load the two files of one test and count agreements by id."""
    a_path = test_input(test["a"], labels_dir, key_dir)
    b_path = test_input(test["b"], labels_dir, key_dir)
    a_header, a_rows = read_labels(a_path)
    b_header, b_rows = read_labels(b_path)

    problems: list[str] = []
    for path, header, rows in ((a_path, a_header, a_rows), (b_path, b_header, b_rows)):
        ids = [(row.get("id") or "").strip() for row in rows]
        duplicates = sorted({row_id for row_id in ids if ids.count(row_id) > 1})
        if duplicates:
            problems.append(f"{path.name}: duplicate id(s): {', '.join(duplicates)}")
        if len(rows) != test["rows"]:
            problems.append(
                f"{path.name}: {len(rows)} rows, expected {test['rows']}"
            )

    a_ids = [(row.get("id") or "").strip() for row in a_rows]
    b_ids = [(row.get("id") or "").strip() for row in b_rows]
    only_a = sorted(set(a_ids) - set(b_ids))
    only_b = sorted(set(b_ids) - set(a_ids))
    if only_a or only_b:
        if only_a:
            problems.append(
                f"{test['name']}: {len(only_a)} id(s) in {test['a']} only: "
                + ", ".join(only_a[:5])
            )
        if only_b:
            problems.append(
                f"{test['name']}: {len(only_b)} id(s) in {test['b']} only: "
                + ", ".join(only_b[:5])
            )
    if problems:
        raise InputError(problems)

    b_by_id = {row["id"].strip(): row for row in b_rows}
    agree = {field: 0 for field in FIELDS}
    disagreements: list[tuple[str, str, str, str]] = []
    for row in a_rows:
        row_id = row["id"].strip()
        other = b_by_id[row_id]
        for field in FIELDS:
            value_a = (row.get(field) or "").strip()
            value_b = (other.get(field) or "").strip()
            if value_a == value_b:
                agree[field] += 1
            else:
                disagreements.append((row_id, field, value_a, value_b))

    return {
        "test": test,
        "a_path": a_path,
        "b_path": b_path,
        "a_header": a_header,
        "b_header": b_header,
        "rows": len(a_rows),
        "agree": agree,
        "disagreements": disagreements,
        "a_sha": short_sha(a_path),
        "b_sha": short_sha(b_path),
    }


def render(results: list[dict], labels_dir: Path, key_dir: Path) -> str:
    lines: list[str] = []
    lines.append("# Labeller tests L1-L3: comparison")
    lines.append("")
    lines.append(
        "Made by `src/03e_compare_label_tests.py` from "
        f"`{display_path(labels_dir)}/` and the L2 key `{KEY_FILE}`, read in "
        f"place from `{display_path(key_dir)}/`. "
        "Pass bars: `plan.md`, section \"Labeller tests\", fixed 12/01/2026 before "
        "any test run."
    )
    lines.append("")
    lines.append(
        "Rows are matched by `id`, never by row position. Agreements are counted "
        "per field, against the bar for that test. A test passes only if all "
        "three fields pass."
    )
    lines.append("")

    passed_tests = sum(
        1
        for result in results
        if all(passes(result["test"], field, result) for field in FIELDS)
    )
    lines.append("## Summary")
    lines.append("")
    lines.append(
        "| test | what | rows compared | `type` | `difficulty` | "
        "`needs_figure` | result |"
    )
    lines.append("|---|---|---|---|---|---|---|")
    for result in results:
        test = result["test"]
        cells = []
        for field in FIELDS:
            cells.append(
                f"{pct(result['agree'][field], result['rows'])} "
                f"{'PASS' if passes(test, field, result) else 'FAIL'}"
            )
        failed = sum(
            1 for field in FIELDS if not passes(test, field, result)
        )
        verdict = "PASS" if failed == 0 else f"FAIL ({failed} of 3 fields)"
        lines.append(
            f"| {test['name']} | {test['what']} | {result['rows']} | "
            + " | ".join(cells)
            + f" | {verdict} |"
        )
    lines.append("")
    lines.append(f"**{passed_tests} of {len(results)} tests pass.**")
    lines.append("")

    for result in results:
        test = result["test"]
        lines.append(f"## {test['name']}: {test['what']}")
        lines.append("")
        lines.append(
            f"{test['detail']}. Bar: at least {test['bar']} of {test['rows']} "
            "rows agree, for each of `type`, `difficulty` and `needs_figure`."
        )
        lines.append("")
        lines.append("| side | file | columns |")
        lines.append("|---|---|---|")
        for side, path, header in (
            ("A", result["a_path"], result["a_header"]),
            ("B", result["b_path"], result["b_header"]),
        ):
            lines.append(
                f"| {side} | `{display_path(path)}` | "
                f"{', '.join(f'`{column}`' for column in header)} |"
            )
        lines.append("")
        lines.append("| field | agreements | bar | result |")
        lines.append("|---|---|---|---|")
        for field in FIELDS:
            lines.append(
                f"| `{field}` | {pct(result['agree'][field], result['rows'])} | "
                f"{test['bar']}/{test['rows']} | "
                f"{'PASS' if passes(test, field, result) else 'FAIL'} |"
            )
        lines.append("")
        if result["disagreements"]:
            lines.append(
                f"### Disagreements ({len(result['disagreements'])}), "
                f"in the row order of `{test['a']}`"
            )
            lines.append("")
            lines.append("| id | field | value A | value B |")
            lines.append("|---|---|---|---|")
            for row_id, field, value_a, value_b in result["disagreements"]:
                lines.append(
                    f"| `{row_id}` | `{field}` | {value_a} | {value_b} |"
                )
        else:
            lines.append(
                f"### Disagreements: none, all {result['rows']} rows agree on "
                "all three fields"
            )
        lines.append("")

    lines.append("## Input files")
    lines.append("")
    lines.append("| file | rows | sha256 (first 12) |")
    lines.append("|---|---|---|")
    seen: dict[str, tuple[Path, int]] = {}
    for result in results:
        seen.setdefault(result["a_path"].name, (result["a_path"], result["rows"]))
        seen.setdefault(result["b_path"].name, (result["b_path"], result["rows"]))
    for _, (path, rows) in seen.items():
        lines.append(f"| `{display_path(path)}` | {rows} | `{short_sha(path)}` |")
    lines.append("")
    lines.append(
        "`t2_key.csv` carries no `evidence` column: it is an answer key, not a "
        "labeller output."
    )
    lines.append("")

    lines.append("## How this file was made")
    lines.append("")
    lines.append(
        "`src/03e_compare_label_tests.py` reads the label files with `utf-8-sig`, "
        "requires `id`, `type`, `difficulty` and `needs_figure`, rejects any value "
        "outside the codebook's allowed sets, matches rows by `id`, and writes this "
        "file only when every check passes. No random numbers, no model calls. "
        "A label file older than its input is reported on stdout, not here."
    )
    lines.append("")
    lines.append("## What this file does not tell you")
    lines.append("")
    lines.append(
        f"- **L2 is a floor, not an accuracy measure.** The {DEV_SIZE} dev "
        "items are exactly "
        "the rows of `codebook.md` section 4, and the labeller must read the codebook "
        "in full, so the key is in front of it. The plan says this; accuracy is T3."
    )
    lines.append(
        "- **L1 measures repeatability, not correctness.** The labeller is pinned to "
        "temperature 0 (`plan.md`), so high agreement is expected and a failure would "
        "point at the run, not at the definitions."
    )
    lines.append(
        "- **L3 tests order only.** Rows are matched by `id`, so the test asks whether "
        "reversing the input changes a label, not whether positions line up."
    )
    lines.append(
        "- **No kappa or F1 here.** Raw agreement on three fields is what the labeller "
        "tests fix; Cohen's kappa and F1 against the hand labels are T3 "
        "(`src/07_agreement.py`)."
    )
    lines.append(
        "- **L4 is not covered.** Skill triggering is checked by hand, in fresh "
        "Plan-mode sessions, and has no file here."
    )
    lines.append("")
    return "\n".join(lines)


def check_freshness() -> None:
    """Warn on stdout when a label file is older than the input it labels."""
    for test in TESTS:
        for name in (test["a"], test["b"]):
            labels = LABELS_TEST_DIR / name
            source = LABEL_TESTS_DIR / name
            if not (labels.is_file() and source.is_file()):
                continue
            if labels.stat().st_mtime < source.stat().st_mtime:
                print(
                    f"WARNING: {display_path(labels)} is older than "
                    f"{display_path(source)}; rerun the labeller before trusting "
                    "this comparison."
                )


def main(
    labels_dir: Path | None = None,
    key_dir: Path | None = None,
    out_md: Path | None = None,
) -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    labels_dir = Path(labels_dir) if labels_dir else LABELS_TEST_DIR
    key_dir = Path(key_dir) if key_dir else LABEL_TESTS_DIR
    out_md = Path(out_md) if out_md else OUT_MD

    if not labels_dir.is_dir():
        print(
            f"ERROR: missing folder: {display_path(labels_dir)}",
            file=sys.stderr,
        )
        return 1

    check_freshness()

    results: list[dict] = []
    problems: list[str] = []
    for test in TESTS:
        try:
            results.append(collect(test, labels_dir, key_dir))
        except InputError as exc:
            problems.extend(exc.messages)
    if problems:
        print(f"ERROR: {len(problems)} problem(s); no file written", file=sys.stderr)
        for problem in problems:
            print(f"  - {problem}", file=sys.stderr)
        return 1

    print("Labeller tests L1-L3")
    for result in results:
        test = result["test"]
        fields = "  ".join(
            f"{field} {result['agree'][field]}/{result['rows']}" for field in FIELDS
        )
        failed = sum(1 for field in FIELDS if not passes(test, field, result))
        verdict = "PASS" if failed == 0 else f"FAIL ({failed} of 3 fields)"
        print(
            f"  {test['name']}  {test['a']} vs {test['b']}  "
            f"{result['rows']} rows  {fields}  {verdict}"
        )
    disagreements = sum(len(result["disagreements"]) for result in results)
    print(f"  disagreements: {disagreements}")
    print()

    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_md.write_text(
        render(results, labels_dir, key_dir), encoding="utf-8", newline="\n"
    )
    print(f"Wrote {display_path(out_md)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
