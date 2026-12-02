#!/usr/bin/env python
"""Validate the examiner's batch files and merge them into one table.

Run from the repository root with:

    uv run python src/03i_validate_coverage.py

Reads (never modified)
----------------------
derived/exam_batches/ebatch_NNN.csv
    Columns item_id, question, answer, rank, card_id, front, back: the
    examiner's input, one row per item and card, items in items.csv order.
derived/coverage/ebatch_NNN.csv
    Columns item_id, coverage, needs, covered, card_ids, evidence: one file
    per batch, one row per item, the same item ids in the same order.

Writes
------
results/coverage_validation.csv
    One row per check per batch: check, batch, rows_checked, failures, detail.
    Written on every run, pass or fail; a failing row has failures > 0.
derived/coverage.csv
    Columns item_id, coverage, needs, covered, card_ids, evidence, batch,
    evidence_ok, sorted by item_id.  Written only when every hard check
    passes.

Hard checks (any failure: every problem printed, exit 1, no coverage.csv)
----------------------------------------------------------------------
- One coverage file per batch input, ebatch_NNN.csv.
- The batch inputs are readable: header item_id,question,answer,rank,
  card_id,front,back, 7 fields a row, the configured cards per item and
  items per batch, and every item in items.csv (guards the checks below,
  which need the shortlists and the ids).
- Header exactly item_id,coverage,needs,covered,card_ids,evidence, read raw.
- Field count, counted with csv.reader as in src/03_validate.py, because
  csv.DictReader hides an extra field under the None key:
    * exactly 6 fields: checked as written;
    * more than 6 fields: repaired at read time, but only when fields 1-5
      (item_id, coverage, needs, covered, card_ids) pass every hard check in
      this list; evidence is then fields 6..n rejoined with "," and the row
      is reported in soft_evidence_rejoined.  The examiner files are never
      edited;
    * fewer than 6 fields, or more than 6 with a failing value in fields 1-5:
      hard failure, and the row is not checked further.
- The same item ids, in the same order, as the input batch: one row per item.
- No item id in two files.
- One row per item in items.csv, in total.
- coverage is full, partial or none.
- needs and covered are whole numbers >= 0, and covered <= needs.
- coverage is the level the two counts give: covered 0 -> none,
  covered = needs -> full, otherwise partial (plan.md, row C note;
  coverage.md section 2 step 4).
- card_ids is ";"-separated, at most 3 ids, no empty id, each among that
  item's 15 shortlisted cards, and empty exactly when covered is 0.

Soft checks (reported in the same report and in coverage.csv as evidence_ok;
never fatal)
----------------------------------------------------------------------------
- needs is at least 1 (plan.md, row C note: "at least 1").
- card_ids holds no repeated id.
- evidence is non-empty for full and partial.
- evidence is at most 2 spans joined by " / ".
- at most 25 words across the spans; words are whitespace-separated tokens.
- every span appears in the front or the back of a cited card, character for
  character: no whitespace folding, and no span straddling the two cells.
- for none, evidence is a non-empty reason (the span and word limits do not
  apply to a reason).
- soft_evidence_rejoined lists every row whose evidence was rejoined from
  more than 6 fields, with its id and field count.

Span parsing: the separator is " / " (coverage.md section 3), the spans
carry no quotes, and nothing is normalised, because the skill asks for the
same characters and the same spacing.  Card ids are split on ";", the
separator coverage.md section 3 defines.

No file in derived/exam_batches/ or derived/coverage/ is ever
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
BATCH_DIR = COURSE_ROOT / "derived" / "exam_batches"
COVERAGE_DIR = COURSE_ROOT / "derived" / "coverage"
COVERAGE_OUT = COURSE_ROOT / "derived" / "coverage.csv"
REPORT_OUT = COURSE_ROOT / "results" / "coverage_validation.csv"

BATCH_FIELDS = ["item_id", "question", "answer", "rank", "card_id", "front", "back"]
COVERAGE_FIELDS = ["item_id", "coverage", "needs", "covered", "card_ids", "evidence"]
MERGED_FIELDS = ["item_id", "coverage", "needs", "covered", "card_ids", "evidence",
                 "batch", "evidence_ok"]
REPORT_FIELDS = ["check", "batch", "rows_checked", "failures", "detail"]

BATCH_NAME = re.compile(r"ebatch_\d{3}\.csv")

CONFIG = load_config(COURSE_ROOT)
ITEMS_CSV = COURSE_ROOT / "derived" / "items.csv"


def _count_items() -> int:
    """Number of exam items in items.csv, the source of truth."""
    if not ITEMS_CSV.is_file():
        raise RuntimeError(f"missing input: {ITEMS_CSV}")
    with ITEMS_CSV.open("r", encoding="utf-8-sig", newline="") as handle:
        return sum(1 for _ in csv.DictReader(handle))


EXPECTED_ITEMS = _count_items()
ITEMS_PER_BATCH = CONFIG["batches"]["exam_batch_size"]
CARDS_PER_ITEM = CONFIG["batches"]["top_n"]
EXPECTED_BATCHES = -(-EXPECTED_ITEMS // ITEMS_PER_BATCH)
EXPECTED_CARD_ROWS = EXPECTED_ITEMS * CARDS_PER_ITEM
LAST_BATCH = f"ebatch_{EXPECTED_BATCHES:03d}"
LAST_BATCH_ITEMS = EXPECTED_ITEMS - (EXPECTED_BATCHES - 1) * ITEMS_PER_BATCH

LEVELS = {"full", "partial", "none"}
MAX_CARDS = 3
MAX_SPANS = 2
MAX_EVIDENCE_WORDS = 25
COUNT = re.compile(r"[0-9]+")
SPAN_SEPARATOR = " / "
CARD_SEPARATOR = ";"
REASON_LEVEL = "none"
CITED_LEVELS = ("full", "partial")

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
    """Return the ebatch_NNN.csv files of one directory, sorted by name."""
    if not directory.is_dir():
        return []
    return sorted(
        path for path in directory.glob("ebatch_*.csv") if BATCH_NAME.fullmatch(path.name)
    )


def read_raw(path: Path) -> list[list[str]]:
    """Return every row of one CSV, header included, exactly as the file has it."""
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.reader(handle))


def field(row: list[str], index: int) -> str:
    """Return one field, or "" when the row is shorter than the index."""
    return row[index] if index < len(row) else ""


def split_spans(evidence: str) -> list[str]:
    """Split evidence on ' / ', the separator coverage.md section 3 defines."""
    if evidence == "":
        return []
    return evidence.split(SPAN_SEPARATOR)


def split_cards(card_ids: str) -> list[str]:
    """Split card ids on ';', the separator coverage.md section 3 defines."""
    if card_ids == "":
        return []
    return card_ids.split(CARD_SEPARATOR)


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
) -> tuple[dict[str, list[str]], dict[str, dict[str, tuple[str, str]]]]:
    """Read the examiner's inputs: item ids per batch, and card text per item."""
    paths = list_batch_files(BATCH_DIR)
    print(f"Read {display_path(BATCH_DIR)}: {len(paths)} batch files")

    batch_items: dict[str, list[str]] = {}
    cards_of: dict[str, dict[str, tuple[str, str]]] = {}
    total = 0
    card_rows = 0

    for path in paths:
        rows = read_raw(path)
        header = rows[0] if rows else []
        data = rows[1:]
        total += len(data)
        card_rows += len(data)
        print(f"  {path.name}: {len(data)} rows, cumulative {total}")

        problems: list[str] = []
        if header != BATCH_FIELDS:
            problems.append(f"header {header}")
        wrong = [str(n) for n, row in enumerate(data, start=2) if len(row) != len(BATCH_FIELDS)]
        if wrong:
            problems.append(
                f"{len(wrong)} row(s) without 7 fields, lines {', '.join(wrong[:5])}"
            )

        order: list[str] = []
        cards: dict[str, dict[str, tuple[str, str]]] = {}
        for row in data:
            if len(row) != len(BATCH_FIELDS):
                continue
            item_id, card_id = row[0], row[4]
            if item_id not in cards:
                order.append(item_id)
                cards[item_id] = {}
            if card_id in cards[item_id]:
                problems.append(f"{item_id}: card {card_id} listed twice")
            cards[item_id][card_id] = (row[5], row[6])

        for item_id, item_cards in cards.items():
            if item_id in cards_of:
                problems.append(f"{item_id}: appears in more than one batch")
            cards_of[item_id] = item_cards
        batch_items[path.stem] = order

        report.add(
            "hard",
            "hard_batch_inputs",
            path.stem,
            len(data),
            problems,
            "7 fields a row, header " + ",".join(BATCH_FIELDS) if not problems else "",
        )

        expected_size = LAST_BATCH_ITEMS if path.stem == LAST_BATCH else ITEMS_PER_BATCH
        size_problems = (
            [] if len(order) == expected_size
            else [f"{len(order)} items, expected {expected_size}"]
        )
        report.add(
            "hard",
            "hard_batch_sizes",
            path.stem,
            len(order),
            size_problems,
            f"{len(order)} items" if not size_problems else "",
        )

        card_problems = [
            f"{item_id}: {len(item_cards)} cards, expected {CARDS_PER_ITEM}"
            for item_id, item_cards in cards.items()
            if len(item_cards) != CARDS_PER_ITEM
        ]
        report.add(
            "hard",
            "hard_item_card_counts",
            path.stem,
            len(order),
            card_problems,
            f"{CARDS_PER_ITEM} distinct cards on {len(order)} items" if not card_problems else "",
        )

    total_problems: list[str] = []
    if len(cards_of) != EXPECTED_ITEMS:
        total_problems.append(f"{len(cards_of)} items, expected {EXPECTED_ITEMS}")
    if card_rows != EXPECTED_CARD_ROWS:
        total_problems.append(f"{card_rows} card rows, expected {EXPECTED_CARD_ROWS}")
    if len(paths) != EXPECTED_BATCHES:
        total_problems.append(f"{len(paths)} batch files, expected {EXPECTED_BATCHES}")
    report.add(
        "hard",
        "hard_batch_total_items",
        "all",
        len(cards_of),
        total_problems,
        f"{EXPECTED_ITEMS} items x {CARDS_PER_ITEM} cards = {EXPECTED_CARD_ROWS} rows"
        if not total_problems
        else "",
    )
    return batch_items, cards_of


def read_coverage(
    report: Report,
    batch_items: dict[str, list[str]],
    cards_of: dict[str, dict[str, tuple[str, str]]],
) -> list[dict[str, str]]:
    """Run the per-batch checks and return one record per coverage row."""
    paths = list_batch_files(COVERAGE_DIR)
    print(f"Read {display_path(COVERAGE_DIR)}: {len(paths)} coverage files")

    present = {path.stem for path in paths}
    file_problems = [
        f"missing coverage file {name}.csv" for name in sorted(set(batch_items) - present)
    ]
    file_problems += [
        f"coverage file with no batch input: {name}.csv" for name in sorted(present - set(batch_items))
    ]
    if len(paths) != EXPECTED_BATCHES:
        file_problems.append(f"{len(paths)} coverage files, expected {EXPECTED_BATCHES}")
    report.add(
        "hard",
        "hard_coverage_files",
        "all",
        len(batch_items),
        file_problems,
        f"{len(paths)} files, one per batch input",
    )

    records: list[dict[str, str]] = []
    total = 0

    for path in paths:
        rows = read_raw(path)
        header = rows[0] if rows else []
        data = rows[1:]
        expected_ids = batch_items.get(path.stem)
        total += len(data)
        print(f"  {path.name}: {len(data)} rows, cumulative {total}")

        report.add(
            "hard",
            "hard_header",
            path.stem,
            1,
            [] if header == COVERAGE_FIELDS else [f"header {header}"],
            ",".join(COVERAGE_FIELDS) if header == COVERAGE_FIELDS else "",
        )

        if expected_ids is None:
            continue

        count_problems: list[str] = []
        level_problems: list[str] = []
        integer_problems: list[str] = []
        rule_problems: list[str] = []
        card_count_problems: list[str] = []
        shortlist_problems: list[str] = []
        empty_problems: list[str] = []
        needs_problems: list[str] = []
        unique_problems: list[str] = []
        rejoined: list[str] = []
        present_problems: list[str] = []
        span_problems: list[str] = []
        word_problems: list[str] = []
        verbatim_problems: list[str] = []
        reason_problems: list[str] = []
        most_words = 0
        checked = 0
        checked_evidence = 0

        for line, row in enumerate(data, start=2):
            item_id = field(row, 0)
            n_fields = len(row)
            values = {name: field(row, n) for n, name in enumerate(COVERAGE_FIELDS)}
            evidence = values["evidence"]
            values_ok = True
            row_evidence_ok = False
            needs: int | None = None
            covered: int | None = None

            if n_fields < len(COVERAGE_FIELDS):
                count_problems.append(
                    f"line {line}: {item_id or 'row with no id'} has "
                    f"{n_fields} field(s), expected 6"
                )
                values_ok = False
            else:
                checked += 1
                level = values["coverage"]
                if level not in LEVELS:
                    level_problems.append(f"{item_id}: coverage={level!r}")
                    values_ok = False

                needs = int(values["needs"]) if COUNT.fullmatch(values["needs"]) else None
                covered = (
                    int(values["covered"]) if COUNT.fullmatch(values["covered"]) else None
                )
                if needs is None or covered is None:
                    integer_problems.append(
                        f"{item_id}: needs={values['needs']!r}, "
                        f"covered={values['covered']!r}"
                    )
                    values_ok = False
                elif covered > needs:
                    integer_problems.append(
                        f"{item_id}: covered={covered} > needs={needs}"
                    )
                    values_ok = False

                if needs == 0:
                    needs_problems.append(f"{item_id}: needs=0")

                if needs is not None and covered is not None and level in LEVELS:
                    expected = (
                        REASON_LEVEL if covered == 0
                        else ("full" if covered == needs else "partial")
                    )
                    if level != expected:
                        rule_problems.append(
                            f"{item_id}: coverage={level}, needs={needs}, "
                            f"covered={covered}, expected {expected}"
                        )
                        values_ok = False

                card_ids = split_cards(values["card_ids"])
                if any(card == "" for card in card_ids):
                    card_count_problems.append(
                        f"{item_id}: empty card id in {values['card_ids']!r}"
                    )
                    values_ok = False
                elif len(card_ids) > MAX_CARDS:
                    card_count_problems.append(f"{item_id}: {len(card_ids)} cards")
                    values_ok = False

                shortlist = cards_of.get(item_id, {})
                for card in card_ids:
                    if card and card not in shortlist:
                        shortlist_problems.append(
                            f"{item_id}: {card} not in the item's {CARDS_PER_ITEM} cards"
                        )
                        values_ok = False

                if covered is not None and (len(card_ids) == 0) != (covered == 0):
                    empty_problems.append(
                        f"{item_id}: covered={covered}, card_ids={values['card_ids']!r}"
                    )
                    values_ok = False

                if len(set(card_ids)) != len(card_ids):
                    unique_problems.append(f"{item_id}: {values['card_ids']!r}")

                if n_fields > len(COVERAGE_FIELDS):
                    if values_ok:
                        evidence = ",".join(row[len(COVERAGE_FIELDS) - 1 :])
                        rejoined.append(
                            f"line {line}: {item_id} has {n_fields} fields; "
                            f"evidence rejoined from fields 6-{n_fields}"
                        )
                        row_evidence_ok = True
                    else:
                        count_problems.append(
                            f"line {line}: {item_id} has {n_fields} fields and a failing "
                            f"value in fields 1-5; not rejoined"
                        )
                else:
                    row_evidence_ok = True

                if row_evidence_ok:
                    checked_evidence += 1
                    if level == REASON_LEVEL:
                        if evidence.strip() == "":
                            reason_problems.append(f"{item_id}: empty reason")
                            row_evidence_ok = False
                    elif level in CITED_LEVELS:
                        if evidence.strip() == "":
                            present_problems.append(f"{item_id}: no evidence")
                            row_evidence_ok = False
                        else:
                            spans = split_spans(evidence)
                            if len(spans) > MAX_SPANS:
                                span_problems.append(f"{item_id}: {len(spans)} spans")
                                row_evidence_ok = False
                            elif any(span == "" for span in spans):
                                span_problems.append(
                                    f"{item_id}: empty span in {evidence!r}"
                                )
                                row_evidence_ok = False

                            words = sum(len(span.split()) for span in spans)
                            most_words = max(most_words, words)
                            if words > MAX_EVIDENCE_WORDS:
                                word_problems.append(f"{item_id}: {words} words")
                                row_evidence_ok = False

                            cited = {
                                card: shortlist[card]
                                for card in card_ids
                                if card in shortlist
                            }
                            for span in spans:
                                if span and not any(
                                    span in front or span in back
                                    for front, back in cited.values()
                                ):
                                    verbatim_problems.append(f"{item_id}: {span!r}")
                                    row_evidence_ok = False

            records.append(
                {
                    "item_id": item_id,
                    "coverage": values["coverage"],
                    "needs": values["needs"],
                    "covered": values["covered"],
                    "card_ids": values["card_ids"],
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
        got_ids = [row[0] if row else "" for row in data]
        report.add(
            "hard",
            "hard_ids_and_order",
            path.stem,
            len(data),
            [] if got_ids == expected_ids else [first_difference(got_ids, expected_ids)],
            f"same {len(expected_ids)} ids in input order" if got_ids == expected_ids else "",
        )
        report.add(
            "hard",
            "hard_allowed_levels",
            path.stem,
            checked,
            level_problems,
            f"full, partial or none on {checked} rows" if not level_problems else "",
        )
        report.add(
            "hard",
            "hard_counts_integer",
            path.stem,
            checked,
            integer_problems,
            f"whole numbers with covered <= needs on {checked} rows"
            if not integer_problems
            else "",
        )
        report.add(
            "hard",
            "hard_level_rule",
            path.stem,
            checked,
            rule_problems,
            f"level = the two counts give on {checked} rows" if not rule_problems else "",
        )
        report.add(
            "hard",
            "hard_card_ids_count",
            path.stem,
            checked,
            card_count_problems,
            f"at most {MAX_CARDS} card ids on {checked} rows" if not card_count_problems else "",
        )
        report.add(
            "hard",
            "hard_card_ids_shortlist",
            path.stem,
            checked,
            shortlist_problems,
            f"every card id among the item's {CARDS_PER_ITEM} cards on {checked} rows"
            if not shortlist_problems
            else "",
        )
        report.add(
            "hard",
            "hard_card_ids_empty",
            path.stem,
            checked,
            empty_problems,
            f"card_ids empty exactly when covered is 0 on {checked} rows"
            if not empty_problems
            else "",
        )
        report.add(
            "soft",
            "soft_needs_at_least_one",
            path.stem,
            checked,
            needs_problems,
            f"needs >= 1 on {checked} rows" if not needs_problems else "",
        )
        report.add(
            "soft",
            "soft_card_ids_unique",
            path.stem,
            checked,
            unique_problems,
            f"no repeated card id on {checked} rows" if not unique_problems else "",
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
            "soft_evidence_present",
            path.stem,
            checked_evidence,
            present_problems,
            f"evidence on every full and partial row ({checked_evidence} checked)"
            if not present_problems
            else "",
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
            "every span found in the front or back of a cited card"
            if not verbatim_problems
            else "",
        )
        report.add(
            "soft",
            "soft_evidence_reason",
            path.stem,
            checked_evidence,
            reason_problems,
            f"a non-empty reason on every none row ({checked_evidence} checked)"
            if not reason_problems
            else "",
        )

    duplicates = _duplicates(records)
    report.add(
        "hard",
        "hard_duplicate_ids",
        "all",
        len(records),
        [
            f"{item_id}: in {', '.join(sorted(batches))}"
            for item_id, batches in sorted(duplicates.items())
        ],
        "no item in two files" if not duplicates else "",
    )

    report.add(
        "hard",
        "hard_total_items",
        "all",
        len(records),
        [] if len(records) == EXPECTED_ITEMS else [f"{len(records)} rows, expected {EXPECTED_ITEMS}"],
        f"{EXPECTED_ITEMS} rows = {EXPECTED_ITEMS} exam items"
        if len(records) == EXPECTED_ITEMS
        else "",
    )

    return records


def _duplicates(records: list[dict[str, str]]) -> dict[str, set[str]]:
    """Return every item id seen in more than one batch, with those batches."""
    seen: dict[str, set[str]] = {}
    for record in records:
        seen.setdefault(record["item_id"], set()).add(record["batch"])
    return {item_id: batches for item_id, batches in seen.items() if len(batches) > 1}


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
            f"  {check:<28} {'pass' if failed == 0 else 'FAIL':<4} "
            f"{failed:>4} failure(s) over {checked:>5} rows_checked in {len(rows)} file(s)"
        )
        for row in rows:
            if int(row["failures"]) > 0:
                print(
                    f"      {row['batch']}: {row['failures']} failure(s) of "
                    f"{row['rows_checked']} checked"
                )
    for row in by_check.get("run", []):
        print(f"  {'run':<28} {row['detail']}")

    hard = report.of_level("hard")
    soft = report.of_level("soft")
    print()
    print(f"Hard check problems: {len(hard)}   Soft check problems: {len(soft)}")
    for level, label in (("hard", "HARD"), ("soft", "soft")):
        for _, check, batch, message in [p for p in report.problems if p[0] == level]:
            print(f"  {label} {check} [{batch}]: {message}")


def print_levels(records: list[dict[str, str]]) -> None:
    """Print the coverage levels overall and per exam."""
    print()
    print("Coverage levels, overall and per exam")
    overall = Counter(record["coverage"] for record in records)
    print(
        f"  {'all':<8} {len(records):>4} rows   "
        f"full {overall['full']:>3}  partial {overall['partial']:>3}  none {overall['none']:>3}"
    )
    by_exam: dict[str, Counter[str]] = {}
    for record in records:
        exam = record["item_id"].split("_")[0]
        by_exam.setdefault(exam, Counter())[record["coverage"]] += 1
    for exam in sorted(by_exam):
        counts = by_exam[exam]
        print(
            f"  {exam:<8} {sum(counts.values()):>4} rows   "
            f"full {counts['full']:>3}  partial {counts['partial']:>3}  none {counts['none']:>3}"
        )


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    report = Report()

    batch_items, cards_of = read_batches(report)
    if not batch_items:
        print(
            "ERROR: no batch inputs to check in derived/exam_batches/",
            file=sys.stderr,
        )
        return 1

    records = read_coverage(report, batch_items, cards_of)

    hard = report.of_level("hard")
    soft = report.of_level("soft")
    write_coverage = not hard
    report.summary(
        "run",
        len(records),
        len(hard),
        f"hard problems {len(hard)}, soft problems {len(soft)}; "
        f"coverage.csv {'written' if write_coverage else 'NOT written'}",
    )

    print_report(report)
    print_levels(records)

    records.sort(key=lambda record: record["item_id"])
    print()
    print(
        f"Merge: {len(records)} coverage rows from {len(batch_items)} batch files, "
        f"0 rows dropped, sorted by item_id"
    )

    write_csv(REPORT_OUT, REPORT_FIELDS, report.rows)
    print(f"Wrote {display_path(REPORT_OUT)} ({len(report.rows)} rows)")

    if not write_coverage:
        print(f"{len(hard)} hard problem(s); no coverage.csv written.", file=sys.stderr)
        return 1

    write_csv(COVERAGE_OUT, MERGED_FIELDS, records)
    soft_bad = sum(1 for record in records if record["evidence_ok"] == "no")
    print(
        f"Wrote {display_path(COVERAGE_OUT)} ({len(records)} rows; "
        f"evidence_ok no on {soft_bad})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
