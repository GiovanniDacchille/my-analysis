#!/usr/bin/env python
"""Validate the labeller's batch files and merge them into one table.

Run from the repository root with:

    uv run python src/03_validate.py

Reads (never modified)
----------------------
derived/label_batches/batch_NNN.csv
    Columns id, kind, question, answer: the labeller's input, one row per card
    and exam item.
derived/labels/batch_NNN.csv
    Columns id, type, difficulty, steps, needs_figure, evidence: one file per
    batch, same ids in the same order.

Writes
------
results/validation_report.csv
    One row per check per batch: check, batch, rows_checked, failures, detail.
    Written on every run, pass or fail; a failing row has failures > 0.
derived/labels.csv
    Columns id, kind, type, difficulty, steps, needs_figure, evidence, batch,
    evidence_ok, sorted by id.  Written only when every hard check passes.

Hard checks (any failure: every problem printed, exit 1, no labels.csv)
----------------------------------------------------------------------
- One label file per batch input, and the batch inputs are one file per
  configured batch size.
- Header exactly id,type,difficulty,steps,needs_figure,evidence, read raw.
- Field count, counted with csv.reader as in src/03a_merge_cards.py, because
  csv.DictReader hides an extra field under the None key:
    * exactly 6 fields: checked as written;
    * more than 6 fields: repaired at read time, but only when fields 1-5 pass
      every hard value check in this list; evidence is then fields 6..n
      rejoined with "," and the row is reported in soft_evidence_rejoined.
      The label files are never edited;
    * fewer than 6 fields, or more than 6 with a failing value in fields 1-5:
      hard failure, and the row is not checked further.
- The same ids, in the same order, as the input batch.
- No duplicate id across batches.
- One row per card and exam item in cards.csv and items.csv.
- type, difficulty, needs_figure are the codebook.md section 6 values; steps is
  a whole number >= 0; difficulty is advanced exactly when steps >= 3.
- The batch inputs are readable: header id,kind,question,answer, 4 fields a row
  (guards the checks above, which need the ids, kinds and texts).

Soft checks (reported in the same report and in labels.csv as evidence_ok;
never fatal)
---------------------------------------------------------------------------
- evidence is at most 2 spans joined by " / ".
- at most 25 words across the spans; words are whitespace-separated tokens.
- every span appears in that row's question or in its answer, character for
  character: no whitespace folding, and no span straddling the two cells.
- soft_evidence_rejoined lists every row whose evidence was rejoined from more
  than 6 fields, with its id and field count.

Span parsing: the separator is " / " (label-items skill v2.1 section 5), the
spans carry no quotes, and nothing is normalised, because the skill asks for the
same characters and the same spacing.

No file in derived/label_batches/ or derived/label_tests/ is ever
written; both are opened read-only.
"""

from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

from course_paths import ROOT, course_root, load_config
COURSE_NAME, COURSE_ROOT = course_root()
BATCH_DIR = COURSE_ROOT / "derived" / "label_batches"
LABEL_DIR = COURSE_ROOT / "derived" / "labels"
LABELS_OUT = COURSE_ROOT / "derived" / "labels.csv"
REPORT_OUT = COURSE_ROOT / "results" / "validation_report.csv"

BATCH_FIELDS = ["id", "kind", "question", "answer"]
LABEL_FIELDS = ["id", "type", "difficulty", "steps", "needs_figure", "evidence"]
MERGED_FIELDS = [
    "id",
    "kind",
    "type",
    "difficulty",
    "steps",
    "needs_figure",
    "evidence",
    "batch",
    "evidence_ok",
]
REPORT_FIELDS = ["check", "batch", "rows_checked", "failures", "detail"]

BATCH_NAME = re.compile(r"batch_\d{3}\.csv")

CONFIG = load_config(COURSE_ROOT)
CARDS_CSV = COURSE_ROOT / "derived" / "cards.csv"
ITEMS_CSV = COURSE_ROOT / "derived" / "items.csv"
LABEL_BATCH_SIZE = CONFIG["batches"]["label_batch_size"]


def _count_rows(path: Path) -> int:
    """Number of data rows in a derived CSV."""
    if not path.is_file():
        raise RuntimeError(f"missing input: {path}")
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return sum(1 for _ in csv.DictReader(handle))


EXPECTED_KIND_ROWS = {
    "card": _count_rows(CARDS_CSV),
    "exam_item": _count_rows(ITEMS_CSV),
}
EXPECTED_ROWS = sum(EXPECTED_KIND_ROWS.values())
EXPECTED_BATCHES = len(list(BATCH_DIR.glob("batch_*.csv")))

ALLOWED = {
    "type": {"recall", "compute", "code", "other/unclear"},
    "difficulty": {"basic", "advanced"},
    "needs_figure": {"yes", "no"},
}
ADVANCED_MIN_STEPS = 3
MAX_SPANS = 2
MAX_EVIDENCE_WORDS = 25
STEPS = re.compile(r"[0-9]+")
SPAN_SEPARATOR = " / "
VALUE_NAMES = ("type", "difficulty", "needs_figure")

DETAIL_LIMIT = 20


def display_path(path: Path) -> str:
    """Show a repo-relative path when possible, else the absolute path."""
    for base in (COURSE_ROOT, ROOT):
        try:
            return path.relative_to(base).as_posix()
        except ValueError:
            pass
    return str(path)


def list_batch_files(directory: Path) -> list[Path]:
    """Return the batch_NNN.csv files of one directory, sorted by name."""
    if not directory.is_dir():
        return []
    return sorted(
        path for path in directory.glob("batch_*.csv") if BATCH_NAME.fullmatch(path.name)
    )


def read_raw(path: Path) -> list[list[str]]:
    """Return every row of one CSV, header included, exactly as the file has it."""
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.reader(handle))


def field(row: list[str], index: int) -> str:
    """Return one field, or "" when the row is shorter than the index."""
    return row[index] if index < len(row) else ""


def split_spans(evidence: str) -> list[str]:
    """Split evidence on ' / ', the separator the skill defines.  No stripping."""
    if evidence == "":
        return []
    return evidence.split(SPAN_SEPARATOR)


def first_difference(got: list[str], expected: list[str]) -> str:
    """Describe where two id lists stop agreeing."""
    for position, (mine, theirs) in enumerate(zip(got, expected), start=1):
        if mine != theirs:
            return f"position {position}: {mine!r} where the batch has {theirs!r}"
    if len(got) > len(expected):
        return f"{len(got)} ids, extra from position {len(expected) + 1}: {got[len(expected)]!r}"
    if len(got) < len(expected):
        return f"{len(got)} ids, missing from position {len(got) + 1}: {expected[len(got)]!r}"
    return "no difference"


def write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, object]]) -> None:
    """Write one UTF-8 CSV, LF line endings, no BOM, one trailing newline."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


class Report:
    """One row per check per batch, plus every problem behind the counts."""

    def __init__(self) -> None:
        self.rows: list[dict[str, object]] = []
        self.problems: list[tuple[str, str, str, str]] = []

    def add(
        self,
        level: str,
        check: str,
        batch: str,
        rows_checked: int,
        problems: list[str],
        summary: str = "",
    ) -> None:
        """Record one check: level is "hard" or "soft", summary says what passed."""
        detail = summary
        if problems:
            shown = "; ".join(problems[:DETAIL_LIMIT])
            detail = f"{detail} | {shown}" if detail else shown
            if len(problems) > DETAIL_LIMIT:
                detail += f" | ... {len(problems) - DETAIL_LIMIT} more on stdout"
        self.rows.append(
            {
                "check": check,
                "batch": batch,
                "rows_checked": rows_checked,
                "failures": len(problems),
                "detail": detail,
            }
        )
        for message in problems:
            self.problems.append((level, check, batch, message))

    def summary(self, check: str, rows_checked: int, failures: int, detail: str) -> None:
        """Record one cross-batch row that carries no individual problems."""
        self.rows.append(
            {
                "check": check,
                "batch": "all",
                "rows_checked": rows_checked,
                "failures": failures,
                "detail": detail,
            }
        )

    def of_level(self, level: str) -> list[tuple[str, str, str, str]]:
        """Return the problems of one level."""
        return [problem for problem in self.problems if problem[0] == level]


def read_batches(
    report: Report,
) -> tuple[dict[str, list[str]], dict[str, str], dict[str, tuple[str, str]]]:
    """Read the labeller's inputs: ids per batch, kind per id, (question, answer)."""
    paths = list_batch_files(BATCH_DIR)
    print(f"Read {display_path(BATCH_DIR)}: {len(paths)} batch files")

    batch_ids: dict[str, list[str]] = {}
    kind_of: dict[str, str] = {}
    text_of: dict[str, tuple[str, str]] = {}
    problems: list[str] = []
    total = 0

    for path in paths:
        rows = read_raw(path)
        header = rows[0] if rows else []
        data = rows[1:]
        if header != BATCH_FIELDS:
            problems.append(f"{path.name}: header {header}")
        wrong = [str(n) for n, row in enumerate(data, start=2) if len(row) != len(BATCH_FIELDS)]
        if wrong:
            problems.append(
                f"{path.name}: {len(wrong)} row(s) without 4 fields, lines {', '.join(wrong[:5])}"
            )
        batch_ids[path.stem] = [row[0] for row in data if row]
        for row in data:
            if len(row) == len(BATCH_FIELDS):
                kind_of[row[0]] = row[1]
                text_of[row[0]] = (row[2], row[3])
        total += len(data)
        print(f"  {path.name}: {len(data)} rows, cumulative {total}")

    expected_from_rows = -(-EXPECTED_ROWS // LABEL_BATCH_SIZE)
    if len(paths) != expected_from_rows:
        problems.append(
            f"{len(paths)} batch files, but {EXPECTED_ROWS} rows / "
            f"{LABEL_BATCH_SIZE} per batch = {expected_from_rows}"
        )

    kinds = Counter(kind_of.values())
    report.add(
        "hard",
        "hard_batch_inputs",
        "all",
        total,
        problems,
        f"{len(paths)} files, {total} rows, 4 fields each; "
        f"cards {kinds['card']}, exam items {kinds['exam_item']}",
    )
    return batch_ids, kind_of, text_of


def read_labels(
    report: Report,
    batch_ids: dict[str, list[str]],
    kind_of: dict[str, str],
    text_of: dict[str, tuple[str, str]],
) -> list[dict[str, str]]:
    """Run the per-batch checks and return one record per label row."""
    paths = list_batch_files(LABEL_DIR)
    print(f"Read {display_path(LABEL_DIR)}: {len(paths)} label files")

    present = {path.stem for path in paths}
    file_problems = [f"missing label file {name}.csv" for name in sorted(set(batch_ids) - present)]
    file_problems += [
        f"label file with no batch input: {name}.csv" for name in sorted(present - set(batch_ids))
    ]
    if len(paths) != EXPECTED_BATCHES:
        file_problems.append(f"{len(paths)} label files, expected {EXPECTED_BATCHES}")
    report.add(
        "hard",
        "hard_label_files",
        "all",
        len(batch_ids),
        file_problems,
        f"{len(paths)} files, one per batch input",
    )

    records: list[dict[str, str]] = []
    total = 0

    for path in paths:
        rows = read_raw(path)
        header = rows[0] if rows else []
        data = rows[1:]
        expected_ids = batch_ids.get(path.stem)
        total += len(data)
        print(f"  {path.name}: {len(data)} rows, cumulative {total}")

        report.add(
            "hard",
            "hard_header",
            path.stem,
            1,
            [] if header == LABEL_FIELDS else [f"header {header}"],
            ",".join(LABEL_FIELDS) if header == LABEL_FIELDS else "",
        )

        if expected_ids is None:
            continue

        count_problems: list[str] = []
        value_problems: list[str] = []
        steps_problems: list[str] = []
        rule_problems: list[str] = []
        rejoined: list[str] = []
        span_problems: list[str] = []
        word_problems: list[str] = []
        verbatim_problems: list[str] = []
        most_words = 0
        checked = 0
        checked_evidence = 0

        for line, row in enumerate(data, start=2):
            row_id = field(row, 0)
            n_fields = len(row)
            values = {name: field(row, n) for n, name in enumerate(LABEL_FIELDS)}
            evidence = values["evidence"]
            values_ok = True
            row_evidence_ok = False

            if n_fields < len(LABEL_FIELDS):
                count_problems.append(
                    f"line {line}: {row_id or 'row with no id'} has "
                    f"{n_fields} field(s), expected 6"
                )
                values_ok = False
            else:
                checked += 1
                for name in VALUE_NAMES:
                    if values[name] not in ALLOWED[name]:
                        value_problems.append(f"{row_id}: {name}={values[name]!r}")
                        values_ok = False

                steps = int(values["steps"]) if STEPS.fullmatch(values["steps"]) else None
                if steps is None:
                    steps_problems.append(f"{row_id}: steps={values['steps']!r}")
                    values_ok = False
                elif values["difficulty"] in ALLOWED["difficulty"]:
                    expected = "advanced" if steps >= ADVANCED_MIN_STEPS else "basic"
                    if values["difficulty"] != expected:
                        rule_problems.append(
                            f"{row_id}: difficulty={values['difficulty']}, steps={steps}, "
                            f"expected {expected}"
                        )
                        values_ok = False

                if n_fields > len(LABEL_FIELDS):
                    if values_ok:
                        evidence = ",".join(row[len(LABEL_FIELDS) - 1 :])
                        rejoined.append(
                            f"line {line}: {row_id} has {n_fields} fields; "
                            f"evidence rejoined from fields 6-{n_fields}"
                        )
                        row_evidence_ok = True
                    else:
                        count_problems.append(
                            f"line {line}: {row_id} has {n_fields} fields and a failing "
                            f"value in fields 1-5; not rejoined"
                        )
                else:
                    row_evidence_ok = True

                if row_evidence_ok:
                    checked_evidence += 1
                    spans = split_spans(evidence)
                    if len(spans) > MAX_SPANS:
                        span_problems.append(f"{row_id}: {len(spans)} spans")
                        row_evidence_ok = False
                    elif any(span == "" for span in spans):
                        span_problems.append(f"{row_id}: empty span in {evidence!r}")
                        row_evidence_ok = False

                    words = sum(len(span.split()) for span in spans)
                    most_words = max(most_words, words)
                    if words > MAX_EVIDENCE_WORDS:
                        word_problems.append(f"{row_id}: {words} words")
                        row_evidence_ok = False

                    question, answer = text_of.get(row_id, ("", ""))
                    for span in spans:
                        if span and span not in question and span not in answer:
                            verbatim_problems.append(f"{row_id}: {span!r}")
                            row_evidence_ok = False

            records.append(
                {
                    "id": row_id,
                    "kind": kind_of.get(row_id, ""),
                    "type": values["type"],
                    "difficulty": values["difficulty"],
                    "steps": values["steps"],
                    "needs_figure": values["needs_figure"],
                    "evidence": evidence,
                    "batch": path.stem,
                    "evidence_ok": "yes" if values_ok and row_evidence_ok else "no",
                }
            )

        report.add(
            "hard",
            "hard_field_count",
            path.stem,
            len(data),
            count_problems,
            f"6 fields on {len(data)} rows" if not count_problems else "",
        )
        report.add(
            "hard",
            "hard_ids_and_order",
            path.stem,
            len(data),
            []
            if [row[0] if row else "" for row in data] == expected_ids
            else [first_difference([row[0] if row else "" for row in data], expected_ids)],
            f"same {len(expected_ids)} ids in input order"
            if [row[0] if row else "" for row in data] == expected_ids
            else "",
        )
        report.add(
            "hard",
            "hard_allowed_values",
            path.stem,
            checked,
            value_problems,
            f"3 fields on {checked} rows" if not value_problems else "",
        )
        report.add(
            "hard",
            "hard_steps_integer",
            path.stem,
            checked,
            steps_problems,
            f"whole numbers >= 0 on {checked} rows" if not steps_problems else "",
        )
        report.add(
            "hard",
            "hard_difficulty_rule",
            path.stem,
            checked,
            rule_problems,
            f"advanced iff steps >= {ADVANCED_MIN_STEPS} on {checked} rows"
            if not rule_problems
            else "",
        )
        report.add(
            "soft",
            "soft_evidence_rejoined",
            path.stem,
            checked,
            rejoined,
            f"no evidence cell needed rejoining on {checked} rows" if not rejoined else "",
        )
        report.add(
            "soft",
            "soft_evidence_spans",
            path.stem,
            checked_evidence,
            span_problems,
            f"at most {MAX_SPANS} spans on {checked_evidence} rows" if not span_problems else "",
        )
        report.add(
            "soft",
            "soft_evidence_words",
            path.stem,
            checked_evidence,
            word_problems,
            f"at most {MAX_EVIDENCE_WORDS} words, most seen {most_words}"
            if not word_problems
            else "",
        )
        report.add(
            "soft",
            "soft_evidence_verbatim",
            path.stem,
            checked_evidence,
            verbatim_problems,
            "every span found in the question or the answer" if not verbatim_problems else "",
        )

    duplicates = _duplicates(records)
    report.add(
        "hard",
        "hard_duplicate_ids",
        "all",
        len(records),
        [
            f"{row_id}: in {', '.join(sorted(batches))}"
            for row_id, batches in sorted(duplicates.items())
        ],
        "no id in two files" if not duplicates else "",
    )

    report.add(
        "hard",
        "hard_total_rows",
        "all",
        len(records),
        [] if len(records) == EXPECTED_ROWS else [f"{len(records)} rows, expected {EXPECTED_ROWS}"],
        f"{EXPECTED_ROWS} rows = {EXPECTED_KIND_ROWS['card']} cards + "
        f"{EXPECTED_KIND_ROWS['exam_item']} exam items"
        if len(records) == EXPECTED_ROWS
        else "",
    )

    kinds = Counter(record["kind"] for record in records)
    kind_problems = [
        f"{kind}: {kinds[kind]} rows, expected {expected}"
        for kind, expected in EXPECTED_KIND_ROWS.items()
        if kinds[kind] != expected
    ]
    report.add(
        "hard",
        "hard_kind_counts",
        "all",
        len(records),
        kind_problems,
        f"cards {kinds['card']}, exam items {kinds['exam_item']}",
    )

    return records


def _duplicates(records: list[dict[str, str]]) -> dict[str, set[str]]:
    """Return every id seen in more than one batch, with those batches."""
    seen: dict[str, set[str]] = {}
    for record in records:
        seen.setdefault(record["id"], set()).add(record["batch"])
    return {row_id: batches for row_id, batches in seen.items() if len(batches) > 1}


def print_report(report: Report) -> None:
    """Print one line per check, the batches that failed, and every problem."""
    print()
    print("Checks (rows_checked summed over the report rows)")
    by_check: dict[str, list[dict[str, object]]] = {}
    for row in report.rows:
        by_check.setdefault(str(row["check"]), []).append(row)
    for check, rows in by_check.items():
        if check == "run":
            continue
        checked = sum(int(row["rows_checked"]) for row in rows)
        failed = sum(int(row["failures"]) for row in rows)
        print(
            f"  {check:<24} {'pass' if failed == 0 else 'FAIL':<4} "
            f"{failed:>4} failure(s) over {checked:>5} rows_checked in {len(rows)} file(s)"
        )
        for row in rows:
            if int(row["failures"]) > 0:
                print(
                    f"      {row['batch']}: {row['failures']} failure(s) of "
                    f"{row['rows_checked']} checked"
                )
    for row in by_check.get("run", []):
        print(f"  {'run':<24} {row['detail']}")

    hard = report.of_level("hard")
    soft = report.of_level("soft")
    print()
    print(f"Hard check problems: {len(hard)}   Soft check problems: {len(soft)}")
    for level, label in (("hard", "HARD"), ("soft", "soft")):
        for _, check, batch, message in [p for p in report.problems if p[0] == level]:
            print(f"  {label} {check} [{batch}]: {message}")


def print_crosstab(records: list[dict[str, str]]) -> None:
    """Print type x difficulty x needs_figure, by kind."""
    print()
    print("type x difficulty x needs_figure, by kind")
    for kind in ("card", "exam_item"):
        rows = [record for record in records if record["kind"] == kind]
        print(f"  {kind}: {len(rows)} rows")
        counts = Counter(
            (record["type"], record["difficulty"], record["needs_figure"]) for record in rows
        )
        for key in sorted(counts):
            print(f"    {key[0]:<14} {key[1]:<9} {key[2]:<4} {counts[key]:>5}")


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    report = Report()

    batch_ids, kind_of, text_of = read_batches(report)
    if not batch_ids:
        print("ERROR: no batch inputs to check in derived/label_batches/", file=sys.stderr)
        return 1

    records = read_labels(report, batch_ids, kind_of, text_of)

    hard = report.of_level("hard")
    soft = report.of_level("soft")
    write_labels = not hard
    report.summary(
        "run",
        len(records),
        len(hard),
        f"hard problems {len(hard)}, soft problems {len(soft)}; "
        f"labels.csv {'written' if write_labels else 'NOT written'}",
    )

    print_report(report)
    print_crosstab(records)

    records.sort(key=lambda record: record["id"])
    print()
    print(
        f"Merge: {len(records)} label rows from {len(batch_ids)} batch files, "
        f"0 rows dropped, sorted by id"
    )

    write_csv(REPORT_OUT, REPORT_FIELDS, report.rows)
    print(f"Wrote {display_path(REPORT_OUT)} ({len(report.rows)} rows)")

    if not write_labels:
        print(f"{len(hard)} hard problem(s); no labels.csv written.", file=sys.stderr)
        return 1

    write_csv(LABELS_OUT, MERGED_FIELDS, records)
    soft_bad = sum(1 for record in records if record["evidence_ok"] == "no")
    print(
        f"Wrote {display_path(LABELS_OUT)} ({len(records)} rows; "
        f"evidence_ok no on {soft_bad})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
