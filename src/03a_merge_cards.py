#!/usr/bin/env python
"""Merge and validate the per-lecture card files.

Run from the repository root with:

    uv run python src/03a_merge_cards.py --course <name>

Rule version: course.card_rule_version (or a top-level card_rule_version) sets
one version for every first-pass card file; without it, Data 100's historical
mapping is used (v2 for L01-L11, v3 for L12+).  Second-pass files are always
second_pass.

Reads (never modified)
----------------------
derived/cards/*.csv
    One file per lecture (LNN.csv), plus optional second-pass files
    (LNN_extra.csv).  Required columns: card_id, lecture, slides, front, back.
    Every raw row, header included, must have exactly those 5 fields, counted
    with csv.reader; a row with more or fewer is a hard error naming the
    card_id and the field count.
derived/card_counts.csv
    The card writer's row count per file, keyed by file stem.
derived/lectures.csv
    The lecture table written by src/01b_lectures.py: lecture_id, slide_file,
    one row per lecture in the slide files' sorted order.  Every lecture needs
    a first-pass card file, and every card file's lecture must be listed here.
derived/slides/*.md
    One Markdown file per lecture, named by lectures.csv.  A cited slide N must
    exist as a "## slide N" heading in the matching lecture file.

Writes
------
derived/cards.csv
    All cards with columns card_id, lecture, slides, front, back, pass,
    rule_version.
results/card_validation.csv
    One row per card file with its card count and warning counts.

Hard checks abort the run and write nothing.  Warnings are only counted.
"""

from __future__ import annotations

import csv
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from course_paths import ROOT, course_root, load_config
COURSE_NAME, COURSE_ROOT = course_root()
CONFIG = load_config(COURSE_ROOT)
COURSE = CONFIG.get("course", {})
CARD_RULE_VERSION = COURSE.get("card_rule_version") or CONFIG.get("card_rule_version")
CARDS_DIR = COURSE_ROOT / "derived" / "cards"
SLIDES_DIR = COURSE_ROOT / "derived" / "slides"
LECTURES_CSV = COURSE_ROOT / "derived" / "lectures.csv"
COUNTS_CSV = COURSE_ROOT / "derived" / "card_counts.csv"
CARDS_OUT = COURSE_ROOT / "derived" / "cards.csv"
VALIDATION_OUT = COURSE_ROOT / "results" / "card_validation.csv"

REQUIRED_FIELDS = ["card_id", "lecture", "slides", "front", "back"]
CARDS_FIELDS = REQUIRED_FIELDS + ["pass", "rule_version"]

WARNING_PHRASES = (
    ("warn_the_slide", "the slide"),
    ("warn_the_lecture", "the lecture"),
    ("warn_the_deck", "the deck"),
)
WARNING_FIELDS = [field for field, _ in WARNING_PHRASES] + [
    "warn_front_two_qmarks",
    "warn_front_and_why",
]
VALIDATION_FIELDS = [
    "file",
    "lecture",
    "pass",
    "rule_version",
    "cards",
    *WARNING_FIELDS,
    "warnings_total",
]

FIRST_PASS_MIN = 5
FIRST_PASS_MAX = 30
RULE_V2_LAST = 11


def parse_stem(stem: str) -> tuple[str, bool]:
    """Return (lecture, is_second_pass) for LNN or LNN_extra."""
    match = re.fullmatch(r"(L\d{2})(_extra)?", stem)
    if match is None:
        raise ValueError(
            f"file name {stem!r} does not match LNN.csv or LNN_extra.csv"
        )
    return match.group(1), match.group(2) is not None


def rule_version_for(lecture: str, is_extra: bool) -> str:
    """The course's card rule version, or the historical Data 100 mapping."""
    if is_extra:
        return "second_pass"
    if isinstance(CARD_RULE_VERSION, str) and CARD_RULE_VERSION:
        return CARD_RULE_VERSION
    return "v2" if int(lecture[1:]) <= RULE_V2_LAST else "v3"


def file_sort_key(path: Path) -> tuple[int, int, str]:
    """Lecture number, first pass before second pass, then file name."""
    try:
        lecture, is_extra = parse_stem(path.stem)
    except ValueError:
        return (10**9, 1, path.stem)
    return (int(lecture[1:]), int(is_extra), path.stem)


def read_card_counts(path: Path) -> dict[str, int]:
    """Read derived/card_counts.csv, keyed by file stem (the lecture column)."""
    counts: dict[str, int] = {}
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        fields = set(reader.fieldnames or [])
        if not {"lecture", "n_cards"} <= fields:
            raise ValueError("missing lecture or n_cards column")
        for line_no, row in enumerate(reader, start=2):
            lecture = (row.get("lecture") or "").strip()
            raw = (row.get("n_cards") or "").strip()
            if not lecture:
                raise ValueError(f"line {line_no}: empty lecture")
            if not raw.isdigit():
                raise ValueError(
                    f"line {line_no}: n_cards {raw!r} is not an integer"
                )
            if lecture in counts:
                raise ValueError(f"line {line_no}: duplicate lecture {lecture}")
            counts[lecture] = int(raw)
    return counts


def read_lectures(path: Path) -> dict[str, str]:
    """Read lectures.csv and return lecture id -> slide file name."""
    if not path.is_file():
        raise ValueError(
            "missing derived/lectures.csv; run src/01b_lectures.py first"
        )
    mapping: dict[str, str] = {}
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != ["lecture_id", "slide_file"]:
            raise ValueError(
                "header must be exactly lecture_id,slide_file (found "
                f"{reader.fieldnames})"
            )
        for line_no, row in enumerate(reader, start=2):
            lecture = (row.get("lecture_id") or "").strip()
            name = (row.get("slide_file") or "").strip()
            if re.fullmatch(r"L\d{2}", lecture) is None:
                raise ValueError(
                    f"line {line_no}: lecture_id {lecture!r} is not LNN"
                )
            if not name:
                raise ValueError(f"line {line_no}: empty slide_file")
            if Path(name).name != name:
                raise ValueError(
                    f"line {line_no}: slide_file {name!r} must be a file name"
                )
            if lecture in mapping:
                raise ValueError(f"line {line_no}: duplicate lecture {lecture}")
            mapping[lecture] = name
    if not mapping:
        raise ValueError("no lectures listed")
    expected = [f"L{number:02d}" for number in range(1, len(mapping) + 1)]
    if sorted(mapping) != expected:
        raise ValueError(
            "lecture ids must run L01..L%02d without gaps (found %s)"
            % (len(mapping), ", ".join(sorted(mapping)))
        )
    listed = set(mapping.values())
    missing = sorted(listed - {p.name for p in SLIDES_DIR.glob("*.md")})
    if missing:
        raise ValueError("slide file(s) not found: " + ", ".join(missing))
    unlisted = sorted(
        p.name for p in SLIDES_DIR.glob("*.md") if p.name not in listed
    )
    if unlisted:
        raise ValueError(
            "slide file(s) not listed in lectures.csv: " + ", ".join(unlisted)
        )
    return mapping


def slide_numbers(path: Path) -> set[int]:
    """Return the N values from the file's '## slide N' headings."""
    text = path.read_text(encoding="utf-8", errors="replace")
    return {int(number) for number in re.findall(r"^## slide (\d+)", text, re.MULTILINE)}


def display_path(path: Path) -> str:
    """Show a repo-relative path when possible, else the absolute path."""
    for base in (COURSE_ROOT, ROOT):
        try:
            return str(path.relative_to(base))
        except ValueError:
            pass
    return str(path)


def count_warnings(front: str, back: str) -> dict[str, int]:
    """Count each warning type once per card (presence, not occurrences)."""
    counts = {field: 0 for field in WARNING_FIELDS}
    text = (front + "\n" + back).lower()
    for field, phrase in WARNING_PHRASES:
        if phrase in text:
            counts[field] = 1
    if front.count("?") >= 2:
        counts["warn_front_two_qmarks"] = 1
    if "and why" in front.lower():
        counts["warn_front_and_why"] = 1
    return counts


def check_field_counts(path: Path) -> list[str]:
    """Return one message per raw row whose field count is not len(REQUIRED_FIELDS).

    Counts fields with csv.reader, which keeps every field.  csv.DictReader
    hides a row with extra fields (they land under the None key) and skips a
    blank line, so this cannot be checked on the dict rows.
    """
    expected = len(REQUIRED_FIELDS)
    messages: list[str] = []
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.reader(handle)
        for row in reader:
            if len(row) == expected:
                continue
            if reader.line_num == 1:
                label = "header row"
            else:
                card_id = row[0].strip() if row else ""
                label = f"card {card_id!r}" if card_id else "row with no card_id"
            messages.append(
                f"{path.name} line {reader.line_num}: {label} has "
                f"{len(row)} field(s), expected {expected}"
            )
    return messages


def main() -> int:
    errors: list[str] = []
    files = sorted(CARDS_DIR.glob("*.csv"), key=file_sort_key)
    if not files:
        print(f"ERROR: no card files found in {CARDS_DIR}", file=sys.stderr)
        return 1

    try:
        counts = read_card_counts(COUNTS_CSV)
    except (OSError, ValueError) as exc:
        errors.append(f"derived/card_counts.csv: {exc}")
        counts = {}

    try:
        lectures = read_lectures(LECTURES_CSV)
        slide_files = {lecture: SLIDES_DIR / name for lecture, name in lectures.items()}
    except (OSError, ValueError) as exc:
        errors.append(f"derived/lectures.csv: {exc}")
        slide_files = {}

    records: list[dict[str, str]] = []
    per_file: list[dict[str, object]] = []
    ids_seen: dict[str, str] = {}
    numbers_by_lecture: dict[str, list[int]] = defaultdict(list)
    first_pass_max: dict[str, int] = {}
    second_pass_min: dict[str, int] = {}
    cards_with_warnings = 0

    for path in files:
        try:
            lecture, is_extra = parse_stem(path.stem)
        except ValueError as exc:
            errors.append(f"{path.name}: {exc}")
            continue

        pass_name = "second" if is_extra else "first"
        rule_version = rule_version_for(lecture, is_extra)

        try:
            field_errors = check_field_counts(path)
            if field_errors:
                errors.extend(field_errors)
                continue
            with path.open(newline="", encoding="utf-8-sig") as handle:
                reader = csv.DictReader(handle)
                fieldnames = reader.fieldnames
                if fieldnames is None:
                    errors.append(f"{path.name}: no header row")
                    continue
                missing = [
                    field for field in REQUIRED_FIELDS if field not in fieldnames
                ]
                if missing:
                    errors.append(
                        f"{path.name}: missing column(s): {', '.join(missing)}"
                    )
                    continue
                rows = list(reader)
        except OSError as exc:
            errors.append(f"{path.name}: cannot read: {exc}")
            continue
        except UnicodeDecodeError as exc:
            errors.append(f"{path.name}: not valid UTF-8: {exc}")
            continue

        if not rows:
            errors.append(f"{path.name}: no data rows")
            continue

        slide_path = slide_files.get(lecture)
        existing_slides = slide_numbers(slide_path) if slide_path else set()
        if slide_path is None:
            errors.append(
                f"{path.name}: lecture {lecture} is not in derived/lectures.csv"
            )

        warning_counts = {field: 0 for field in WARNING_FIELDS}
        file_numbers: list[int] = []

        for line_no, row in enumerate(rows, start=2):
            values: dict[str, str] = {}
            for field in REQUIRED_FIELDS:
                raw = row.get(field)
                if raw is None:
                    errors.append(
                        f"{path.name} line {line_no}: missing value for {field}"
                    )
                    values[field] = ""
                    continue
                if raw.strip() == "":
                    errors.append(f"{path.name} line {line_no}: empty {field}")
                values[field] = raw

            row_lecture = values["lecture"].strip()
            if row_lecture != lecture:
                errors.append(
                    f"{path.name} line {line_no}: lecture {row_lecture!r} "
                    f"does not match file lecture {lecture!r}"
                )

            card_id = values["card_id"].strip()
            id_match = re.fullmatch(r"(L\d{2})_C(\d+)", card_id)
            if id_match is None:
                errors.append(
                    f"{path.name} line {line_no}: card_id {card_id!r} "
                    "does not match LNN_C<number>"
                )
            else:
                prefix, number = id_match.group(1), int(id_match.group(2))
                if prefix != lecture:
                    errors.append(
                        f"{path.name} line {line_no}: card_id prefix {prefix!r} "
                        f"does not match lecture {lecture!r}"
                    )
                file_numbers.append(number)
                if card_id in ids_seen:
                    errors.append(
                        f"{path.name} line {line_no}: duplicate card_id {card_id!r} "
                        f"(also in {ids_seen[card_id]})"
                    )
                else:
                    ids_seen[card_id] = path.name

            for token in values["slides"].split(";"):
                token = token.strip()
                if token == "":
                    errors.append(
                        f"{path.name} line {line_no}: empty slide token "
                        f"in {values['slides']!r}"
                    )
                elif not token.isdigit():
                    errors.append(
                        f"{path.name} line {line_no}: slide token {token!r} "
                        "is not an integer"
                    )
                elif slide_path is not None and int(token) not in existing_slides:
                    errors.append(
                        f"{path.name} line {line_no}: slide {token} has no "
                        f"'## slide {token}' heading in {slide_path.name}"
                    )

            warnings = count_warnings(values["front"], values["back"])
            for field, value in warnings.items():
                warning_counts[field] += value
            if sum(warnings.values()) > 0:
                cards_with_warnings += 1

            records.append(
                {
                    "card_id": card_id,
                    "lecture": row_lecture,
                    "slides": values["slides"],
                    "front": values["front"],
                    "back": values["back"],
                    "pass": pass_name,
                    "rule_version": rule_version,
                }
            )

        if file_numbers:
            if is_extra:
                second_pass_min[lecture] = min(file_numbers)
            else:
                first_pass_max[lecture] = max(file_numbers)
        numbers_by_lecture[lecture].extend(file_numbers)

        if not is_extra and not (FIRST_PASS_MIN <= len(rows) <= FIRST_PASS_MAX):
            errors.append(
                f"{path.name}: first pass has {len(rows)} cards, "
                f"outside {FIRST_PASS_MIN}-{FIRST_PASS_MAX}"
            )

        logged = counts.get(path.stem)
        if logged is None:
            errors.append(f"{path.name}: no row in derived/card_counts.csv")
        elif logged != len(rows):
            errors.append(
                f"{path.name}: {len(rows)} rows but derived/card_counts.csv "
                f"says {logged}"
            )

        per_file.append(
            {
                "file": path.name,
                "lecture": lecture,
                "pass": pass_name,
                "rule_version": rule_version,
                "cards": len(rows),
                **warning_counts,
                "warnings_total": sum(warning_counts.values()),
            }
        )

    for lecture, numbers in sorted(numbers_by_lecture.items()):
        ordered = sorted(numbers)
        expected = list(range(1, len(ordered) + 1))
        if ordered != expected:
            missing = sorted(set(expected) - set(ordered))
            unexpected = sorted(set(ordered) - set(expected))
            details = []
            if missing:
                details.append(f"missing {missing}")
            if unexpected:
                details.append(f"unexpected {unexpected}")
            errors.append(
                f"{lecture}: card numbers are not 1..{len(ordered)} "
                f"without gaps ({'; '.join(details)})"
            )

    first_pass = {
        str(row["lecture"]) for row in per_file if row["pass"] == "first"
    }
    for lecture in sorted(slide_files):
        if lecture not in first_pass:
            errors.append(
                f"{lecture}: no first-pass card file {lecture}.csv for a "
                "lecture in lectures.csv"
            )

    for lecture, first_number in sorted(second_pass_min.items()):
        if lecture not in first_pass_max:
            errors.append(f"{lecture}: second pass exists but no first pass")
        elif first_number != first_pass_max[lecture] + 1:
            errors.append(
                f"{lecture}: second pass starts at C{first_number:02d} but "
                f"first pass ends at C{first_pass_max[lecture]:02d}"
            )

    discovered = {path.stem for path in files}
    for stem in sorted(set(counts) - discovered):
        errors.append(
            f"derived/card_counts.csv lists {stem!r} but there is no card file"
        )

    if errors:
        print(f"{len(errors)} hard check(s) failed:", file=sys.stderr)
        for message in errors:
            print(f"  ERROR: {message}", file=sys.stderr)
        print("No files written.", file=sys.stderr)
        return 1

    CARDS_OUT.parent.mkdir(parents=True, exist_ok=True)
    with CARDS_OUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=CARDS_FIELDS, lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(records)

    VALIDATION_OUT.parent.mkdir(parents=True, exist_ok=True)
    with VALIDATION_OUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=VALIDATION_FIELDS, lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(per_file)

    first_total = sum(
        row["cards"] for row in per_file if row["pass"] == "first"
    )
    second_total = sum(
        row["cards"] for row in per_file if row["pass"] == "second"
    )
    total = len(records)
    rule_totals: Counter[str] = Counter()
    for row in per_file:
        rule_totals[str(row["rule_version"])] += int(row["cards"])

    warning_totals = {
        field: sum(int(row[field]) for row in per_file)
        for field in WARNING_FIELDS
    }

    print(f"Read {len(files)} card files from derived/cards/")
    for row in per_file:
        print(
            f"  {row['file']}: {row['cards']} cards "
            f"({row['pass']} pass, rule {row['rule_version']})"
        )
    print()
    print(
        f"Field count: all {total} data rows in {len(files)} card files "
        f"have exactly {len(REQUIRED_FIELDS)} fields."
    )
    print(
        f"Merged {len(per_file)} files -> {total} cards: "
        f"first pass {first_total}, second pass {second_total}; "
        "0 rows dropped (concatenation only)."
    )
    if isinstance(CARD_RULE_VERSION, str) and CARD_RULE_VERSION:
        print(
            "Rule versions: "
            + ", ".join(f"{name} {count}" for name, count in sorted(rule_totals.items()))
            + "."
        )
    else:
        print(
            "Rule versions: "
            f"v2 {rule_totals['v2']}, v3 {rule_totals['v3']}, "
            f"second_pass {rule_totals['second_pass']}."
        )
    print("Warnings (counted, not fatal):")
    labels = {
        "warn_the_slide": "front/back mention 'the slide'",
        "warn_the_lecture": "front/back mention 'the lecture'",
        "warn_the_deck": "front/back mention 'the deck'",
        "warn_front_two_qmarks": "front has two question marks",
        "warn_front_and_why": "front contains 'and why'",
    }
    for field in WARNING_FIELDS:
        print(f"  {labels[field]}: {warning_totals[field]}")
    print(
        f"  total: {sum(warning_totals.values())} warnings "
        f"across {cards_with_warnings} cards"
    )
    print()
    print(f"Wrote {display_path(CARDS_OUT)} ({total} rows)")
    print(f"Wrote {display_path(VALIDATION_OUT)} ({len(per_file)} rows)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
