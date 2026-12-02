#!/usr/bin/env python
"""Compare the examiner test outputs E1-E2 and write results/examiner_tests.md.

Run from the repository root with:

    uv run python src/03k_compare_examiner_tests.py

Reads
-----
derived/exam_tests/e1_run1.csv, e1_run2.csv, e2_reversed.csv
    The test inputs, made by src/03j_make_examiner_tests.py.  Read here for the
    item ids and their order only; no card text and no coverage level comes
    from this folder.
derived/coverage_test/e1_run1.csv
derived/coverage_test/e1_run2.csv
    E1: ebatch_001 judged in two fresh sessions; must agree by item_id.
derived/coverage_test/e2_reversed.csv
    E2: the same batch with its items in reverse order, against E1 run 1.

Writes
------
results/examiner_tests.md
    Items compared, coverage-level agreement, pass/fail against the bars in
    plan.md, every disagreement, the needs/covered counts of both runs, and the
    card_ids overlap per item.

Bars (plan.md, section "Examiner", fixed 12/01/2026, before any examiner run):
    E1  9 of 10    E2  9 of 10
Only the coverage level is graded.  The needs and covered counts and the
card_ids overlap are reported and carry no verdict: the plan grades the level,
the counts are the examiner's own bookkeeping (judge-coverage skill v2,
12/01/2026), and the ids are checked against each item's shortlist by
src/03i_validate_coverage.py, not here.

Items are matched by item_id, never by row position: E2 holds the same items in
a different order, so a positional match would test nothing.

Stops without writing results/examiner_tests.md if a file is missing, a header is
not exactly item_id,coverage,needs,covered,card_ids,evidence, a row does not
have exactly 6 fields, an item_id is empty or duplicated, the two id sets of a
test differ, a file does not hold the 10 items of ebatch_001, a coverage value
is not full, partial or none, needs or covered is not a whole number, covered is
above needs, coverage is not the level the two counts give, or e2_reversed.csv
is not the item order of e1_run1.csv reversed.  Rows are read with csv.reader,
so an unquoted comma shows up as a row of 7 fields instead of being silently
trimmed.

No random numbers and no model calls, so the same inputs give the same file.
Input freshness is checked against file times and reported on stdout only, so
this report does not change when the inputs are touched but not edited.  This
script never deletes or edits a coverage file.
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
COVERAGE_TEST_DIR = COURSE_ROOT / "derived" / "coverage_test"
EXAM_TESTS_DIR = COURSE_ROOT / "derived" / "exam_tests"
OUT_MD = COURSE_ROOT / "results" / "examiner_tests.md"

FIELDS = ["item_id", "coverage", "needs", "covered", "card_ids", "evidence"]
HEADER = ",".join(FIELDS)
INPUT_FIELDS = ["item_id", "question", "answer", "rank", "card_id", "front", "back"]
LEVELS = {"full", "partial", "none"}
GRADED = "coverage"
COUNT_FIELDS = ("needs", "covered")

CONFIG = load_config(COURSE_ROOT)
EXPECTED_ITEMS = CONFIG["batches"]["exam_batch_size"]
CARDS_PER_ITEM = CONFIG["batches"]["top_n"]
MAX_CARDS = 3

TESTS = [
    {
        "name": "E1",
        "what": "same input twice",
        "a": "e1_run1.csv",
        "b": "e1_run2.csv",
        "rows": EXPECTED_ITEMS,
        "bar": math.ceil(0.9 * EXPECTED_ITEMS),
        "detail": "`ebatch_001.csv` judged in two fresh sessions",
    },
    {
        "name": "E2",
        "what": "reversed item order",
        "a": "e2_reversed.csv",
        "b": "e1_run1.csv",
        "rows": EXPECTED_ITEMS,
        "bar": math.ceil(0.9 * EXPECTED_ITEMS),
        "detail": f"`ebatch_001.csv` with its {EXPECTED_ITEMS} items reversed, against E1 run 1",
    },
]


class InputError(Exception):
    """One or more problems with the coverage files; nothing may be compared."""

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


def read_item_order(path: Path) -> list[str]:
    """Read the item ids of one exam_tests input, in file order."""
    if not path.is_file():
        raise InputError([f"missing input: {display_path(path)}"])
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle)
        try:
            header = next(reader)
        except StopIteration as exc:
            raise InputError([f"{path.name}: empty file"]) from exc
        if header != INPUT_FIELDS:
            raise InputError(
                [f"{path.name}: header is {','.join(header)}, "
                 f"expected {','.join(INPUT_FIELDS)}"]
            )
        order: list[str] = []
        problems: list[str] = []
        for number, row in enumerate(reader, start=2):
            if len(row) != len(INPUT_FIELDS):
                problems.append(
                    f"{path.name}: line {number} has {len(row)} fields, "
                    f"expected {len(INPUT_FIELDS)}"
                )
                continue
            item_id = row[0].strip()
            if not item_id:
                problems.append(f"{path.name}: line {number} has an empty item_id")
                continue
            if not order or order[-1] != item_id:
                order.append(item_id)
    if problems:
        raise InputError(problems)
    if len(order) != EXPECTED_ITEMS:
        raise InputError(
            [f"{path.name}: {len(order)} item(s), expected {EXPECTED_ITEMS}"]
        )
    return order


def implied_level(needs: int, covered: int) -> str:
    """The level the two counts give (judge-coverage skill v2, §3 step D)."""
    if covered == 0:
        return "none"
    if covered == needs:
        return "full"
    return "partial"


def read_coverage(path: Path) -> list[dict]:
    """Read one coverage file, checking the header and 6 fields per row."""
    if not path.is_file():
        raise InputError([f"missing input: {display_path(path)}"])
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle)
        try:
            header = next(reader)
        except StopIteration as exc:
            raise InputError([f"{path.name}: empty file"]) from exc
        if header != FIELDS:
            raise InputError(
                [f"{path.name}: header is {','.join(header)!r}, "
                 f"expected {HEADER!r}"]
            )
        rows: list[dict] = []
        problems: list[str] = []
        for number, row in enumerate(reader, start=2):
            if len(row) != len(FIELDS):
                problems.append(
                    f"{path.name}: line {number} has {len(row)} fields, "
                    f"expected {len(FIELDS)}"
                )
                continue
            item_id, level, needs_raw, covered_raw, card_ids, evidence = (
                cell.strip() for cell in row
            )
            if not item_id:
                problems.append(f"{path.name}: line {number} has an empty item_id")
                continue
            if level not in LEVELS:
                problems.append(
                    f"{path.name} {item_id}: coverage={level!r}, not an allowed value"
                )
                continue
            counts: dict[str, int] = {}
            bad_count = False
            for name, raw in zip(COUNT_FIELDS, (needs_raw, covered_raw)):
                if not raw.isdigit():
                    problems.append(
                        f"{path.name} {item_id}: {name}={raw!r}, "
                        "not a whole number"
                    )
                    bad_count = True
                else:
                    counts[name] = int(raw)
            if bad_count:
                continue
            if counts["covered"] > counts["needs"]:
                problems.append(
                    f"{path.name} {item_id}: covered={counts['covered']} is above "
                    f"needs={counts['needs']}"
                )
                continue
            implied = implied_level(counts["needs"], counts["covered"])
            if level != implied:
                problems.append(
                    f"{path.name} {item_id}: coverage={level!r}, but needs="
                    f"{counts['needs']} and covered={counts['covered']} give "
                    f"{implied!r}"
                )
                continue
            ids = [card_id.strip() for card_id in card_ids.split(";") if card_id.strip()]
            if len(ids) > MAX_CARDS:
                problems.append(
                    f"{path.name} {item_id}: {len(ids)} card ids, at most "
                    f"{MAX_CARDS} are allowed"
                )
            rows.append(
                {"item_id": item_id, "coverage": level,
                 "needs": counts["needs"], "covered": counts["covered"],
                 "card_ids": ids, "evidence": evidence}
            )
    if problems:
        raise InputError(problems)
    return rows


def jaccard(a: list[str], b: list[str]) -> float:
    """Overlap of two card-id lists as sets; two empty sets count as 1.0."""
    left, right = set(a), set(b)
    if not left and not right:
        return 1.0
    return len(left & right) / len(left | right)


def pct(agreements: int, rows: int) -> str:
    return f"{agreements}/{rows} ({100 * agreements / rows:.1f}%)"


def collect(test: dict, expected: list[str]) -> dict:
    """Load the two coverage files of one test and compare them by item_id."""
    a_path = COVERAGE_TEST_DIR / test["a"]
    b_path = COVERAGE_TEST_DIR / test["b"]
    a_rows = read_coverage(a_path)
    b_rows = read_coverage(b_path)

    problems: list[str] = []
    for path, rows in ((a_path, a_rows), (b_path, b_rows)):
        ids = [row["item_id"] for row in rows]
        duplicates = sorted({item_id for item_id in ids if ids.count(item_id) > 1})
        if duplicates:
            problems.append(f"{path.name}: duplicate item_id(s): {', '.join(duplicates)}")
        if len(rows) != test["rows"]:
            problems.append(
                f"{path.name}: {len(rows)} items, expected {test['rows']}"
            )
        missing = [item_id for item_id in expected if item_id not in ids]
        extra = [item_id for item_id in ids if item_id not in expected]
        if missing:
            problems.append(
                f"{path.name}: missing item(s): {', '.join(missing)}"
            )
        if extra:
            problems.append(
                f"{path.name}: item(s) not in the test input: {', '.join(extra)}"
            )

    a_ids = [row["item_id"] for row in a_rows]
    b_ids = [row["item_id"] for row in b_rows]
    only_a = sorted(set(a_ids) - set(b_ids))
    only_b = sorted(set(b_ids) - set(a_ids))
    if only_a or only_b:
        if only_a:
            problems.append(
                f"{test['name']}: {len(only_a)} item(s) in {test['a']} only: "
                + ", ".join(only_a[:5])
            )
        if only_b:
            problems.append(
                f"{test['name']}: {len(only_b)} item(s) in {test['b']} only: "
                + ", ".join(only_b[:5])
            )
    if problems:
        raise InputError(problems)

    b_by_id = {row["item_id"]: row for row in b_rows}
    agree = 0
    disagreements: list[tuple[str, str, str]] = []
    overlap: list[dict] = []
    count_rows: list[dict] = []
    for row in a_rows:
        item_id = row["item_id"]
        other = b_by_id[item_id]
        if row[GRADED] == other[GRADED]:
            agree += 1
        else:
            disagreements.append((item_id, row[GRADED], other[GRADED]))
        overlap.append(
            {
                "item_id": item_id,
                "a": ";".join(row["card_ids"]),
                "b": ";".join(other["card_ids"]),
                "same": set(row["card_ids"]) == set(other["card_ids"]),
                "jaccard": jaccard(row["card_ids"], other["card_ids"]),
            }
        )
        count_rows.append(
            {
                "item_id": item_id,
                "needs_a": row["needs"],
                "needs_b": other["needs"],
                "covered_a": row["covered"],
                "covered_b": other["covered"],
                "level_same": row[GRADED] == other[GRADED],
                "counts_same": (
                    row["needs"] == other["needs"]
                    and row["covered"] == other["covered"]
                ),
            }
        )

    return {
        "test": test,
        "a_path": a_path,
        "b_path": b_path,
        "rows": len(a_rows),
        "agree": agree,
        "disagreements": disagreements,
        "overlap": overlap,
        "same_sets": sum(1 for entry in overlap if entry["same"]),
        "mean_jaccard": sum(entry["jaccard"] for entry in overlap) / len(overlap),
        "count_rows": count_rows,
        "needs_agree": sum(
            1 for entry in count_rows if entry["needs_a"] == entry["needs_b"]
        ),
        "covered_agree": sum(
            1 for entry in count_rows if entry["covered_a"] == entry["covered_b"]
        ),
        "same_counts": sum(1 for entry in count_rows if entry["counts_same"]),
        "mean_needs_gap": sum(
            abs(entry["needs_a"] - entry["needs_b"]) for entry in count_rows
        ) / len(count_rows),
        "mean_covered_gap": sum(
            abs(entry["covered_a"] - entry["covered_b"]) for entry in count_rows
        ) / len(count_rows),
        "count_drift": [
            entry["item_id"] for entry in count_rows
            if entry["level_same"] and not entry["counts_same"]
        ],
        "a_sha": short_sha(a_path),
        "b_sha": short_sha(b_path),
    }


def passes(result: dict) -> bool:
    return result["agree"] >= result["test"]["bar"]


def render(results: list[dict], expected: list[str], reversed_order: list[str]) -> str:
    lines: list[str] = []
    lines.append("# Examiner tests E1-E2: comparison")
    lines.append("")
    lines.append(
        "Made by `src/03k_compare_examiner_tests.py` from "
        f"`{display_path(COVERAGE_TEST_DIR)}/`, with the item order read from "
        f"`{display_path(EXAM_TESTS_DIR)}/`. Pass bars: `plan.md`, section "
        "\"Examiner\", fixed 12/01/2026 before any examiner run."
    )
    lines.append("")
    lines.append(
        "Items are matched by `item_id`, never by row position. Only the "
        "coverage level is graded. The `needs` and `covered` counts and the "
        "`card_ids` overlap are reported per item and carry no verdict."
    )
    lines.append("")

    passed = sum(1 for result in results if passes(result))
    lines.append("## Summary")
    lines.append("")
    lines.append(
        "| test | what | items compared | coverage agreement | needs agreement | "
        "covered agreement | bar | result | identical card sets | mean Jaccard |"
    )
    lines.append("|---|---|---|---|---|---|---|---|---|---|")
    for result in results:
        test = result["test"]
        lines.append(
            f"| {test['name']} | {test['what']} | {result['rows']} | "
            f"{pct(result['agree'], result['rows'])} | "
            f"{pct(result['needs_agree'], result['rows'])} | "
            f"{pct(result['covered_agree'], result['rows'])} | "
            f"{test['bar']}/{test['rows']} | "
            f"{'PASS' if passes(result) else 'FAIL'} | "
            f"{result['same_sets']}/{result['rows']} | "
            f"{result['mean_jaccard']:.2f} |"
        )
    lines.append("")
    lines.append(f"**{passed} of {len(results)} tests pass.**")
    lines.append("")

    for result in results:
        test = result["test"]
        lines.append(f"## {test['name']}: {test['what']}")
        lines.append("")
        lines.append(
            f"{test['detail']}. Bar: at least {test['bar']} of {test['rows']} "
            "items with the same coverage level."
        )
        lines.append("")
        lines.append("| side | file | columns |")
        lines.append("|---|---|---|")
        for side, path in (("A", result["a_path"]), ("B", result["b_path"])):
            lines.append(
                f"| {side} | `{display_path(path)}` | "
                f"{', '.join(f'`{column}`' for column in FIELDS)} |"
            )
        lines.append("")
        lines.append(
            f"Coverage agreement: {pct(result['agree'], result['rows'])} — "
            f"{'PASS' if passes(result) else 'FAIL'} "
            f"(bar {test['bar']} of {test['rows']})."
        )
        lines.append("")
        if result["disagreements"]:
            lines.append(
                f"### Level disagreements ({len(result['disagreements'])}), "
                f"in the item order of `{test['a']}`"
            )
            lines.append("")
            lines.append("| item_id | level A | level B |")
            lines.append("|---|---|---|")
            for item_id, level_a, level_b in result["disagreements"]:
                lines.append(f"| `{item_id}` | {level_a} | {level_b} |")
        else:
            lines.append(
                f"### Level disagreements: none, all {result['rows']} items agree"
            )
        lines.append("")
        lines.append("### Needs and covered, reported and not graded")
        lines.append("")
        lines.append(
            "| item_id | needs A | needs B | covered A | covered B | "
            "level agrees | counts agree |"
        )
        lines.append("|---|---|---|---|---|---|---|")
        for entry in result["count_rows"]:
            lines.append(
                f"| `{entry['item_id']}` | {entry['needs_a']} | "
                f"{entry['needs_b']} | {entry['covered_a']} | "
                f"{entry['covered_b']} | "
                f"{'yes' if entry['level_same'] else 'no'} | "
                f"{'yes' if entry['counts_same'] else 'no'} |"
            )
        lines.append("")
        drift = "`, `".join(result["count_drift"])
        lines.append(
            f"Needs agree on {pct(result['needs_agree'], result['rows'])} and "
            f"covered on {pct(result['covered_agree'], result['rows'])} of the items; "
            f"mean |Δneeds| {result['mean_needs_gap']:.2f}, "
            f"mean |Δcovered| {result['mean_covered_gap']:.2f}. The level agrees "
            f"while the counts differ on {len(result['count_drift'])} item(s)"
            + (f": `{drift}`." if drift else ".")
        )
        lines.append("")
        lines.append("### Card ids, reported and not graded")
        lines.append("")
        lines.append("| item_id | card_ids A | card_ids B | identical set | Jaccard |")
        lines.append("|---|---|---|---|---|")
        for entry in result["overlap"]:
            lines.append(
                f"| `{entry['item_id']}` | {entry['a'] or '—'} | "
                f"{entry['b'] or '—'} | {'yes' if entry['same'] else 'no'} | "
                f"{entry['jaccard']:.2f} |"
            )
        lines.append("")
        lines.append(
            f"Identical card sets on {result['same_sets']} of {result['rows']} "
            f"items; mean Jaccard {result['mean_jaccard']:.2f}. Two empty sets "
            "(both `none`) count as identical."
        )
        lines.append("")

    lines.append("## Input and output files")
    lines.append("")
    lines.append("| file | rows | sha256 (first 12) |")
    lines.append("|---|---|---|")
    for result in results:
        for path in (result["a_path"], result["b_path"]):
            lines.append(
                f"| `{display_path(path)}` | {result['rows']} | "
                f"`{short_sha(path)}` |"
            )
    lines.append("")

    lines.append("## The test inputs")
    lines.append("")
    lines.append(
        "`src/03j_make_examiner_tests.py` builds `exam_tests/` from "
        "`exam_batches/ebatch_001.csv`: two byte copies for E1, and the same "
        f"batch with its {EXPECTED_ITEMS} item blocks reversed for E2 (each item keeps its {CARDS_PER_ITEM} "
        "cards in rank order). This script re-reads those inputs and confirms "
        "the order:"
    )
    lines.append("")
    lines.append("| file | item order |")
    lines.append("|---|---|")
    lines.append(f"| `e1_run1.csv` | {', '.join(f'`{i}`' for i in expected)} |")
    lines.append(
        f"| `e2_reversed.csv` | {', '.join(f'`{i}`' for i in reversed_order)} |"
    )
    lines.append("")

    lines.append("## How this file was made")
    lines.append("")
    lines.append(
        "`src/03k_compare_examiner_tests.py` reads the coverage files with "
        "`csv.reader` and `utf-8-sig`, requires the header "
        f"`{HEADER}` and exactly 6 fields on every row, rejects any coverage "
        "value outside `full`, `partial`, `none`, any `needs` or `covered` that "
        "is not a whole number, `covered` above `needs`, and any level that its "
        "own two counts do not give, requires each file to hold the "
        f"{EXPECTED_ITEMS} items of `ebatch_001.csv`, matches rows by `item_id`, and writes this "
        "file only when every check passes. No random numbers, no model calls. A "
        "coverage file older than its test input is reported on stdout, not here."
    )
    lines.append("")

    lines.append("## What this file does not tell you")
    lines.append("")
    lines.append(
        "- **E1 measures repeatability, not correctness.** The examiner is pinned "
        "to temperature 0 (`plan.md`), so high agreement is expected and a "
        "failure would point at the run, not at the coverage rules."
    )
    lines.append(
        "- **E2 tests item order only.** Items are matched by `item_id`, so the "
        "test asks whether reversing the batch changes a level, not whether "
        "positions line up."
    )
    lines.append(
        "- **`card_ids` are not graded.** The plan fixes the bar on the coverage "
        "level. Whether each id is inside the item's shortlist is a hard check in "
        "`src/03i_validate_coverage.py`; whether the cited cards are the best "
        "ones is not checked anywhere."
    )
    lines.append(
        "- **`needs` and `covered` are not graded either.** They are the "
        "examiner's own working, written so a level can be recomputed from it, "
        "the way `steps` lets a `difficulty` label be recomputed. Two runs that "
        "agree on a level can count differently, and two runs that agree on both "
        "counts can both be wrong: only R4, against my "
        f"{CONFIG['samples']['coverage']} blind judgements, "
        "checks whether the levels are right."
    )
    lines.append(
        f"- **Only the {CARDS_PER_ITEM} shortlisted cards are in reach.** An "
        "item whose right card is not in its shortlist counts as not covered by "
        "every run alike; `plan.md` reports that limit."
    )
    lines.append(
        "- **E3 is not covered.** Skill triggering is checked by hand, in fresh "
        "Plan-mode sessions, and has no file here."
    )
    lines.append(
        "- **Nothing here compares the examiner with my hand judgements.** That "
        f"is R4, on the {CONFIG['samples']['coverage']} blind items in "
        "`hand/hand_coverage_items_me.csv`, a later script."
    )
    lines.append("")
    return "\n".join(lines)


def check_freshness() -> None:
    """Warn on stdout when a coverage file is older than the input it judged."""
    for test in TESTS:
        for name in (test["a"], test["b"]):
            coverage = COVERAGE_TEST_DIR / name
            source = EXAM_TESTS_DIR / name
            if not (coverage.is_file() and source.is_file()):
                continue
            if coverage.stat().st_mtime < source.stat().st_mtime:
                print(
                    f"WARNING: {display_path(coverage)} is older than "
                    f"{display_path(source)}; rerun the examiner before trusting "
                    "this comparison."
                )


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    if not COVERAGE_TEST_DIR.is_dir():
        print(f"ERROR: missing folder: {display_path(COVERAGE_TEST_DIR)}",
              file=sys.stderr)
        return 1

    try:
        expected = read_item_order(EXAM_TESTS_DIR / "e1_run1.csv")
        reversed_order = read_item_order(EXAM_TESTS_DIR / "e2_reversed.csv")
    except InputError as exc:
        print(f"ERROR: {len(exc.messages)} problem(s); no file written",
              file=sys.stderr)
        for problem in exc.messages:
            print(f"  - {problem}", file=sys.stderr)
        return 1
    if reversed_order != list(reversed(expected)):
        print(
            "ERROR: derived/exam_tests/e2_reversed.csv is not the item "
            "order of e1_run1.csv reversed; test E2 would test nothing. "
            "Rerun src/03j_make_examiner_tests.py. No file written.",
            file=sys.stderr,
        )
        return 1

    check_freshness()

    results: list[dict] = []
    problems: list[str] = []
    for test in TESTS:
        try:
            results.append(collect(test, expected))
        except InputError as exc:
            problems.extend(exc.messages)
    if problems:
        print(f"ERROR: {len(problems)} problem(s); no file written", file=sys.stderr)
        for problem in problems:
            print(f"  - {problem}", file=sys.stderr)
        return 1

    print("Examiner tests E1-E2")
    for result in results:
        test = result["test"]
        print(
            f"  {test['name']}  {test['a']} vs {test['b']}  "
            f"{result['rows']} items  coverage {result['agree']}/{result['rows']}  "
            f"needs {result['needs_agree']}/{result['rows']}  "
            f"covered {result['covered_agree']}/{result['rows']}  "
            f"{'PASS' if passes(result) else 'FAIL'}  "
            f"card sets identical {result['same_sets']}/{result['rows']}  "
            f"mean Jaccard {result['mean_jaccard']:.2f}"
        )
    disagreements = sum(len(result["disagreements"]) for result in results)
    print(f"  level disagreements: {disagreements}")
    print()

    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text(
        render(results, expected, reversed_order), encoding="utf-8", newline="\n"
    )
    print(f"Wrote {display_path(OUT_MD)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
