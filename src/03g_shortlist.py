#!/usr/bin/env python
"""Rank the 779 cards against each of the 303 exam items by TF-IDF cosine.

Run from the repository root with:

    uv run python src/03g_shortlist.py

Reads
-----
data/derived/cards.csv
    Columns card_id, lecture, slides, front, back, pass, rule_version.
    Card text = front + " " + back.
data/derived/items.csv
    Columns item_id, exam, question, part, points, question_text, answer_text,
    answer_source, page, shared_block.
    Item text = question_text + " " + answer_text (empty answer for the 4
    fa24 items that share one solution box).

Writes
------
data/derived/shortlist.csv
    item_id, rank, card_id, score; 303 items x 15 cards = 4,545 rows.
data/derived/exam_batches/ebatch_001.csv ... ebatch_031.csv
    item_id, question, answer, rank, card_id, front, back; one row per item
    and candidate card.  10 items per batch in items.csv order, last batch 3.

Method
------
- Lowercase; tokens are runs of ASCII letters, digits and underscore
  (re.findall(r"[a-z0-9_]+", text)); drop tokens shorter than 2 characters,
  then drop the fixed stopword list below.
- idf over the 779 cards only: idf(t) = ln(779 / df(t)), df = number of cards
  containing t.  No smoothing (every counted term has df >= 1).
- tf = raw count.  Cosine is invariant to any per-document scaling, so raw
  counts and relative frequencies give identical ranks and identical scores.
- A term that occurs in no card has no idf; item tokens outside the card
  vocabulary are dropped.  An item that shares no term with any card scores
  0.0 against every card and still gets 15 candidates (lowest card ids first).
- score = sum_t tf_item * idf^2 * tf_card / (||item|| * ||card||), in [0, 1].
- Rank by (-score, card_id), keep the top 15.  Ranking uses full precision;
  only the written score is rounded to 6 decimals.

Encodings: both outputs are UTF-8 without BOM, LF line endings.

The script opens only the two input paths above and its own output files,
never scans data/derived/, and refuses any path whose name contains
"hand_labels", "check_" or "_me", so the blind hand-label sets cannot leak in.
Hard checks run before anything is written; a failure prints and exits 1.
"""

from __future__ import annotations

import csv
import math
import re
import statistics
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DERIVED = ROOT / "data" / "derived"
CARDS_CSV = DERIVED / "cards.csv"
ITEMS_CSV = DERIVED / "items.csv"
SHORTLIST_CSV = DERIVED / "shortlist.csv"
BATCH_DIR = DERIVED / "exam_batches"

EXPECTED_CARDS = 779
EXPECTED_ITEMS = 303
TOP_N = 15
BATCH_SIZE = 10
LOW_SCORE = 0.05
SCORE_DECIMALS = 6

SHORTLIST_FIELDS = ["item_id", "rank", "card_id", "score"]
BATCH_FIELDS = [
    "item_id",
    "question",
    "answer",
    "rank",
    "card_id",
    "front",
    "back",
]

FORBIDDEN_NAME_PARTS = ("hand_labels", "check_", "_me")
STALE_BATCH = re.compile(r"ebatch_\d{3}\.csv")

TOKEN_RE = re.compile(r"[a-z0-9_]+")

# Short fixed English stopword list.  No course-specific words: adding terms
# such as "dataframe" or "slide" would tune the shortlist by hand.
STOPWORDS = frozenset(
    """
    a about above after again all also am an and any are as at be because been
    before being below between both but by can could did do does doing down
    during each few for from further had has have having he her here hers him
    his how i if in into is it its itself just me more most my no nor not of
    off on once only or other our out over own same she should so some such
    than that the their them then there these they this those through to too
    under until up very was we were what when where which while who whom why
    will with would you your
    """.split()
)


def display_path(path: Path) -> str:
    """Show a repo-relative path when possible, else the absolute path."""
    try:
        return path.relative_to(ROOT).as_posix()
    except ValueError:
        return str(path)


def _guard(path: Path) -> None:
    """Refuse the blind sets, and anything outside data/derived/."""
    name = path.name.lower()
    for part in FORBIDDEN_NAME_PARTS:
        if part in name:
            raise RuntimeError(
                f"refusing to open {path.name!r}: name contains {part!r}"
            )
    try:
        path.resolve().relative_to(DERIVED.resolve())
    except ValueError as exc:
        raise RuntimeError(
            f"refusing to open {path}: outside {display_path(DERIVED)}/"
        ) from exc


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


def tokenize(text: str) -> list[str]:
    """Lowercase, keep [a-z0-9_]+ runs of 2+ characters, drop stopwords."""
    return [
        token
        for token in TOKEN_RE.findall(text.lower())
        if len(token) >= 2 and token not in STOPWORDS
    ]


def write_csv(path: Path, fields: list[str], rows: list[dict]) -> None:
    """Write a CSV as UTF-8 without BOM with Unix newlines."""
    _guard(path)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def describe(values: list[float]) -> str:
    """One-line min / percentiles / max / mean / sd of a score list."""
    ordered = sorted(values)
    hundreds = statistics.quantiles(ordered, n=100, method="inclusive")
    quarters = statistics.quantiles(ordered, n=4, method="inclusive")
    return (
        f"n={len(ordered)}  min={ordered[0]:.4f}  p05={hundreds[4]:.4f}  "
        f"p10={hundreds[9]:.4f}  q1={quarters[0]:.4f}  "
        f"median={quarters[1]:.4f}  q3={quarters[2]:.4f}  "
        f"p90={hundreds[89]:.4f}  max={ordered[-1]:.4f}  "
        f"mean={statistics.fmean(ordered):.4f}  "
        f"sd={statistics.stdev(ordered):.4f}"
    )


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    problems: list[str] = []

    try:
        card_rows = read_table(CARDS_CSV, {"card_id", "front", "back"})
        item_rows = read_table(
            ITEMS_CSV, {"item_id", "question_text", "answer_text"}
        )
    except (OSError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    # --- Step 1: input counts -------------------------------------------
    print("TF-IDF shortlist")
    print(f"  cards.csv:   {len(card_rows):>4} rows read (expected {EXPECTED_CARDS})")
    print(f"  items.csv:   {len(item_rows):>4} rows read (expected {EXPECTED_ITEMS})")

    if len(card_rows) != EXPECTED_CARDS:
        problems.append(f"cards.csv: {len(card_rows)} rows, expected {EXPECTED_CARDS}")
    if len(item_rows) != EXPECTED_ITEMS:
        problems.append(f"items.csv: {len(item_rows)} rows, expected {EXPECTED_ITEMS}")

    card_ids = [(row.get("card_id") or "").strip() for row in card_rows]
    item_ids = [(row.get("item_id") or "").strip() for row in item_rows]
    if not all(card_ids):
        problems.append("cards.csv: an empty card_id")
    if not all(item_ids):
        problems.append("items.csv: an empty item_id")
    if len(set(card_ids)) != len(card_ids):
        problems.append("cards.csv: duplicate card_id")
    if len(set(item_ids)) != len(item_ids):
        problems.append("items.csv: duplicate item_id")

    if problems:
        print(f"ERROR: {len(problems)} problem(s); nothing computed", file=sys.stderr)
        for problem in problems:
            print(f"  - {problem}", file=sys.stderr)
        return 1

    card_texts = [
        f"{row.get('front') or ''} {row.get('back') or ''}" for row in card_rows
    ]
    item_texts = [
        f"{row.get('question_text') or ''} {row.get('answer_text') or ''}"
        for row in item_rows
    ]
    empty_answers = [
        item_ids[i]
        for i, row in enumerate(item_rows)
        if not (row.get("answer_text") or "").strip()
    ]

    # --- Step 2: vectors -------------------------------------------------
    card_counts = [Counter(tokenize(text)) for text in card_texts]
    doc_freq: Counter[str] = Counter()
    for counts in card_counts:
        doc_freq.update(counts.keys())
    vocabulary = set(doc_freq)
    n_cards = len(card_rows)
    idf = {term: math.log(n_cards / df) for term, df in doc_freq.items()}

    # term -> [(card index, tf)] for the dot products.
    postings: dict[str, list[tuple[int, int]]] = {term: [] for term in vocabulary}
    for index, counts in enumerate(card_counts):
        for term, tf in counts.items():
            postings[term].append((index, tf))

    card_norms = [
        math.sqrt(sum((tf * idf[term]) ** 2 for term, tf in counts.items()))
        for counts in card_counts
    ]
    card_lengths = [sum(counts.values()) for counts in card_counts]

    item_counts = [Counter(tokenize(text)) for text in item_texts]
    item_lengths = [sum(counts.values()) for counts in item_counts]

    print()
    print(f"  cards:       {len(card_lengths):>4} documents tokenised; "
          f"tokens per card min={min(card_lengths)} "
          f"mean={statistics.fmean(card_lengths):.1f} max={max(card_lengths)}")
    print(f"  items:       {len(item_lengths):>4} documents tokenised; "
          f"tokens per item min={min(item_lengths)} "
          f"mean={statistics.fmean(item_lengths):.1f} max={max(item_lengths)}")
    print(f"  vocabulary:  {len(vocabulary):>4} terms in the 779 cards "
          f"(idf = ln({n_cards}/df))")
    print(f"  stopwords:   {len(STOPWORDS):>4} fixed terms dropped before counting")
    print(f"  empty answers: {len(empty_answers)} item(s), matched on the question "
          f"only: {', '.join(empty_answers) if empty_answers else 'none'}")

    if any(norm <= 0 for norm in card_norms):
        problems.append("a card has an empty vector")

    # --- Step 3: cosine and top 15 --------------------------------------
    scores_by_item: list[list[float]] = []
    order_by_item: list[list[int]] = []
    zero_overlap: list[str] = []
    item_vocab_dropped: list[int] = []

    for item_index, counts in enumerate(item_counts):
        kept = {term: tf for term, tf in counts.items() if term in vocabulary}
        item_vocab_dropped.append(sum(counts.values()) - sum(kept.values()))
        scores = [0.0] * n_cards
        if kept:
            norm = math.sqrt(sum((tf * idf[term]) ** 2 for term, tf in kept.items()))
            for term, tf in kept.items():
                weight = tf * idf[term] ** 2
                for index, card_tf in postings[term]:
                    scores[index] += weight * card_tf
            if norm > 0:
                scores = [
                    dot / (norm * card_norms[index]) if dot else 0.0
                    for index, dot in enumerate(scores)
                ]
        if not any(scores):
            zero_overlap.append(item_ids[item_index])
        order = sorted(range(n_cards), key=lambda i: (-scores[i], card_ids[i]))
        scores_by_item.append(scores)
        order_by_item.append(order[:TOP_N])

    fully_dropped = sum(
        1
        for dropped, length in zip(item_vocab_dropped, item_lengths)
        if length and dropped == length
    )
    print(f"  item tokens outside the card vocabulary: {sum(item_vocab_dropped)} "
          f"of {sum(item_lengths)} dropped; {fully_dropped} item(s) left with "
          "no term")
    print(f"  items with no shared term with any card: {len(zero_overlap)} "
          f"(still given 15 candidates: {', '.join(zero_overlap) if zero_overlap else 'none'})")

    # --- Step 4: outputs -------------------------------------------------
    shortlist_rows: list[dict] = []
    rank1_scores: list[float] = []
    for item_index, (item_id, order) in enumerate(zip(item_ids, order_by_item)):
        scores = scores_by_item[item_index]
        for rank, card_index in enumerate(order, start=1):
            score = scores[card_index]
            shortlist_rows.append(
                {
                    "item_id": item_id,
                    "rank": rank,
                    "card_id": card_ids[card_index],
                    "score": f"{score:.{SCORE_DECIMALS}f}",
                }
            )
        rank1_scores.append(scores[order[0]])

    expected_shortlist = EXPECTED_ITEMS * TOP_N
    if len(shortlist_rows) != expected_shortlist:
        problems.append(
            f"shortlist has {len(shortlist_rows)} rows, expected {expected_shortlist}"
        )

    batches = [
        list(range(start, min(start + BATCH_SIZE, len(item_rows))))
        for start in range(0, len(item_rows), BATCH_SIZE)
    ]
    card_by_id = {
        row["card_id"]: row for row in card_rows if (row.get("card_id") or "").strip()
    }
    batch_rows_per_file: list[int] = []
    for batch in batches:
        rows_in_file = 0
        for item_index in batch:
            for rank, card_index in enumerate(order_by_item[item_index], start=1):
                card = card_by_id[card_ids[card_index]]
                rows_in_file += 1
        batch_rows_per_file.append(rows_in_file)

    print()
    print(f"  shortlist:   {len(shortlist_rows):>4} rows "
          f"({EXPECTED_ITEMS} items x {TOP_N} cards)")
    print(f"  batches:     {len(batches):>4} files of {BATCH_SIZE} items "
          f"(last has {len(batches[-1]) if batches else 0}); "
          f"{sum(batch_rows_per_file)} batch rows")

    print()
    print("  rank-1 score distribution (the best card of each item):")
    print(f"    {describe(rank1_scores)}")

    best = sorted(zip(rank1_scores, item_ids), reverse=True)[:5]
    worst = sorted(zip(rank1_scores, item_ids))[:5]
    print("  5 highest rank-1 items:")
    for score, item_id in best:
        print(f"    {item_id:<14} {score:.4f}")
    print("  5 lowest rank-1 items:")
    for score, item_id in worst:
        print(f"    {item_id:<14} {score:.4f}")

    low = sorted(
        (score, item_id)
        for score, item_id in zip(rank1_scores, item_ids)
        if score < LOW_SCORE
    )
    print()
    print(f"  items with rank-1 score < {LOW_SCORE}: {len(low)}")
    for score, item_id in low:
        print(f"    {item_id:<14} {score:.4f}")

    if problems:
        print(f"ERROR: {len(problems)} problem(s); no file written", file=sys.stderr)
        for problem in problems:
            print(f"  - {problem}", file=sys.stderr)
        return 1

    # --- Step 5: write ---------------------------------------------------
    write_csv(SHORTLIST_CSV, SHORTLIST_FIELDS, shortlist_rows)
    print()
    print(f"Wrote {display_path(SHORTLIST_CSV)} ({len(shortlist_rows)} rows)")

    BATCH_DIR.mkdir(parents=True, exist_ok=True)
    stale = sorted(
        path
        for path in BATCH_DIR.glob("ebatch_*.csv")
        if STALE_BATCH.fullmatch(path.name)
    )
    for path in stale:
        _guard(path)
        path.unlink()
    if stale:
        print(f"Removed {len(stale)} stale ebatch file(s) from "
              f"{display_path(BATCH_DIR)}/")

    for number, batch in enumerate(batches, start=1):
        rows: list[dict] = []
        for item_index in batch:
            item_id = item_ids[item_index]
            question = item_rows[item_index].get("question_text") or ""
            answer = item_rows[item_index].get("answer_text") or ""
            for rank, card_index in enumerate(order_by_item[item_index], start=1):
                card = card_by_id[card_ids[card_index]]
                rows.append(
                    {
                        "item_id": item_id,
                        "question": question,
                        "answer": answer,
                        "rank": rank,
                        "card_id": card_ids[card_index],
                        "front": card.get("front") or "",
                        "back": card.get("back") or "",
                    }
                )
        write_csv(BATCH_DIR / f"ebatch_{number:03d}.csv", BATCH_FIELDS, rows)

    print(f"Wrote {len(batches)} files to {display_path(BATCH_DIR)}/ "
          f"({sum(batch_rows_per_file)} rows total)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
