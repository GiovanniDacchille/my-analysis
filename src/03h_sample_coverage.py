#!/usr/bin/env python
"""Draw the exam items for my blind coverage judgements.

Run from the repository root with:

    uv run python src/03h_sample_coverage.py
    uv run python src/03h_sample_coverage.py --if-missing

--if-missing leaves an existing pair of blank coverage samples untouched and
exits 0.

Reads
-----
derived/items.csv
    Columns item_id, exam, question, part, points, question_text, answer_text,
    answer_source, page, shared_block.
derived/shortlist.csv
    Columns item_id, rank, card_id, score; from src/03g_shortlist.py.
derived/cards.csv
    Columns card_id, lecture, slides, front, back, pass, rule_version.

Writes
------
hand/hand_coverage_items.csv
    item_id, question, answer, coverage, card_ids, comment; the sampled rows.
    question = question_text, answer = answer_text.  The last three columns
    are empty strings for my hand judgement.
hand/hand_coverage_cards.csv
    item_id, rank, card_id, front, back; one row per sampled item and card,
    sorted by item_id and rank, taken from shortlist.csv and cards.csv.

The items are drawn with a fixed seed on the sorted item_id list of all items
(no exclusions), so the draw is reproducible across runs and Python versions;
the ids are then sorted and the files are written in that sorted order.  The
sample may overlap the hand-label items; that does not bias R4.

Encodings: both outputs are UTF-8 without BOM, LF line endings.

The script opens only the three input paths above and its own output files,
never scans derived/, and refuses any path whose name contains
"hand_labels", "check_" or "_me", so the blind hand-label sets cannot leak in.
Hard checks run before anything is written; a failure prints and exits 1.
"""

from __future__ import annotations

import csv
import json
import random
import sys
from collections import Counter
from pathlib import Path

from course_paths import ROOT, course_root, load_config
COURSE_NAME, COURSE_ROOT = course_root()
DERIVED = COURSE_ROOT / "derived"
ITEMS_CSV = DERIVED / "items.csv"
SHORTLIST_CSV = DERIVED / "shortlist.csv"
CARDS_CSV = DERIVED / "cards.csv"
HAND_DIR = COURSE_ROOT / "hand"
HAND_ITEMS_CSV = HAND_DIR / "hand_coverage_items.csv"
HAND_CARDS_CSV = HAND_DIR / "hand_coverage_cards.csv"

CONFIG = load_config(COURSE_ROOT)
SAMPLE_SEED = CONFIG["seeds"]["coverage_sample"]
SAMPLE_SIZE = CONFIG["samples"]["coverage"]
TOP_N = CONFIG["batches"]["top_n"]

HAND_ITEMS_FIELDS = ["item_id", "question", "answer", "coverage", "card_ids", "comment"]
HAND_CARDS_FIELDS = ["item_id", "rank", "card_id", "front", "back"]

FORBIDDEN_NAME_PARTS = ("hand_labels", "check_", "_me")


def display_path(path: Path) -> str:
    """Show a repo-relative path when possible, else the absolute path."""
    for base in (COURSE_ROOT, ROOT):
        try:
            return path.relative_to(base).as_posix()
        except ValueError:
            pass
    return str(path)


def _guard(path: Path) -> None:
    """Refuse the blind sets, and anything outside derived/ or hand/."""
    name = path.name.lower()
    for part in FORBIDDEN_NAME_PARTS:
        if part in name:
            raise RuntimeError(
                f"refusing to open {path.name!r}: name contains {part!r}"
            )
    for base in (DERIVED, HAND_DIR):
        try:
            path.resolve().relative_to(base.resolve())
            return
        except ValueError:
            pass
    raise RuntimeError(
        f"refusing to open {path}: outside {display_path(DERIVED)}/ or "
        f"{display_path(HAND_DIR)}/"
    )


def read_table(path: Path, required: set[str]) -> list[dict]:
    """Read one derived CSV with utf-8-sig and check its columns."""
    _guard(path)
    if not path.is_file():
        raise RuntimeError(f"missing input: {display_path(path)}")
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
        fields = set(reader.fieldnames or [])
    missing = required - fields
    if missing:
        raise RuntimeError(
            f"{path.name}: missing column(s): {', '.join(sorted(missing))}"
        )
    return rows


def write_csv(path: Path, fields: list[str], rows: list[dict]) -> None:
    """Write a CSV as UTF-8 without BOM with Unix newlines."""
    _guard(path)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    problems: list[str] = []

    if "--if-missing" in sys.argv[1:]:
        existing = [path for path in (HAND_ITEMS_CSV, HAND_CARDS_CSV) if path.exists()]
        if len(existing) == 2:
            print(
                f"found {display_path(HAND_ITEMS_CSV)} and "
                f"{display_path(HAND_CARDS_CSV)}; not redrawn"
            )
            return 0
        if existing:
            print(
                "ERROR: one output exists without the other; refusing to "
                "overwrite a partial sample"
            )
            return 1

    try:
        item_rows = read_table(
            ITEMS_CSV, {"item_id", "question_text", "answer_text"}
        )
        shortlist_rows = read_table(
            SHORTLIST_CSV, {"item_id", "rank", "card_id", "score"}
        )
        card_rows = read_table(CARDS_CSV, {"card_id", "front", "back"})
    except (OSError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print("Hand coverage sample")
    expected_shortlist = len(item_rows) * TOP_N
    print(f"  items.csv:      {len(item_rows):>4} rows")
    print(f"  shortlist.csv:  {len(shortlist_rows):>4} rows "
          f"(expected {expected_shortlist})")
    print(f"  cards.csv:      {len(card_rows):>4} rows")

    if not item_rows:
        problems.append("items.csv: no rows")
    if len(shortlist_rows) != expected_shortlist:
        problems.append(
            f"shortlist.csv: {len(shortlist_rows)} rows, "
            f"expected {expected_shortlist}"
        )
    if not card_rows:
        problems.append("cards.csv: no rows")
    if problems:
        print(f"ERROR: {len(problems)} problem(s); no file written", file=sys.stderr)
        for problem in problems:
            print(f"  - {problem}", file=sys.stderr)
        return 1

    item_ids = [(row.get("item_id") or "").strip() for row in item_rows]
    if len(set(item_ids)) != len(item_ids):
        problems.append("items.csv: duplicate item_id")
    item_by_id = {row["item_id"].strip(): row for row in item_rows}

    # Shortlist: exactly 15 rows per item, ranks 1..15, card ids known.
    per_item: dict[str, list[dict]] = {}
    for row in shortlist_rows:
        item_id = (row.get("item_id") or "").strip()
        try:
            rank = int(row.get("rank") or "")
        except ValueError:
            problems.append(f"shortlist: non-numeric rank for {item_id!r}")
            continue
        per_item.setdefault(item_id, []).append({**row, "rank": rank})
    card_ids = {(row.get("card_id") or "").strip() for row in card_rows}
    card_by_id = {(row.get("card_id") or "").strip(): row for row in card_rows}

    shortlisted = set(per_item)
    if shortlisted != set(item_ids):
        problems.append("shortlist.csv items do not match items.csv")
    for item_id, rows in per_item.items():
        ranks = sorted(row["rank"] for row in rows)
        if len(rows) != TOP_N or ranks != list(range(1, TOP_N + 1)):
            problems.append(
                f"shortlist: {item_id} has {len(rows)} rows, ranks {ranks[:3]}..."
            )
        for row in rows:
            if (row.get("card_id") or "").strip() not in card_ids:
                problems.append(f"shortlist: {item_id} cites unknown card")

    print(f"  shortlist:      {len(per_item)} items, {TOP_N} cards each; "
          f"{len(card_ids)} distinct cards available")

    # --- Draw -------------------------------------------------------------
    drawn = sorted(
        random.Random(SAMPLE_SEED).sample(sorted(item_ids), SAMPLE_SIZE)
    )
    dropped = len(item_ids) - len(drawn)

    print()
    print(f"  drawn:          {len(drawn):>4} item(s) of {len(item_ids)} "
          f"(seed {SAMPLE_SEED}, no exclusions)")
    print(f"  dropped:        {dropped:>4} item(s) (not drawn)")
    print(f"  drawn ids:      {', '.join(drawn)}")
    print()

    items_out: list[dict] = []
    cards_out: list[dict] = []
    for item_id in drawn:
        row = item_by_id[item_id]
        items_out.append(
            {
                "item_id": item_id,
                "question": row.get("question_text") or "",
                "answer": row.get("answer_text") or "",
                "coverage": "",
                "card_ids": "",
                "comment": "",
            }
        )
        for entry in sorted(per_item[item_id], key=lambda r: r["rank"]):
            card = card_by_id[(entry.get("card_id") or "").strip()]
            cards_out.append(
                {
                    "item_id": item_id,
                    "rank": entry["rank"],
                    "card_id": (entry.get("card_id") or "").strip(),
                    "front": card.get("front") or "",
                    "back": card.get("back") or "",
                }
            )

    # --- Checks -----------------------------------------------------------
    if len(items_out) != SAMPLE_SIZE:
        problems.append(f"sample has {len(items_out)} rows, expected {SAMPLE_SIZE}")
    if len({row["item_id"] for row in items_out}) != SAMPLE_SIZE:
        problems.append("duplicate item_id in sample")
    if [row["item_id"] for row in items_out] != drawn:
        problems.append("sample is not in sorted item_id order")
    if len(cards_out) != SAMPLE_SIZE * TOP_N:
        problems.append(
            f"cards file has {len(cards_out)} rows, expected {SAMPLE_SIZE * TOP_N}"
        )
    per_item_counts = Counter(row["item_id"] for row in cards_out)
    if any(count != TOP_N for count in per_item_counts.values()):
        problems.append(f"a drawn item does not have {TOP_N} cards")
    if len({(row["item_id"], row["rank"]) for row in cards_out}) != len(cards_out):
        problems.append("duplicate item_id/rank pair in cards file")

    print(f"  hand_coverage_items.csv: {len(items_out):>4} rows")
    print(f"  hand_coverage_cards.csv: {len(cards_out):>4} rows "
          f"({SAMPLE_SIZE} items x {TOP_N} cards)")
    print()

    if problems:
        print(f"ERROR: {len(problems)} problem(s); no file written", file=sys.stderr)
        for problem in problems:
            print(f"  - {problem}", file=sys.stderr)
        return 1

    write_csv(HAND_ITEMS_CSV, HAND_ITEMS_FIELDS, items_out)
    write_csv(HAND_CARDS_CSV, HAND_CARDS_FIELDS, cards_out)

    print(f"Wrote {display_path(HAND_ITEMS_CSV)} ({len(items_out)} rows)")
    print(f"Wrote {display_path(HAND_CARDS_CSV)} ({len(cards_out)} rows)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
