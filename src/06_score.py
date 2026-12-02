#!/usr/bin/env python
"""06: expected score per deck, delta, placebo, extra runs, R1/R2/R2.b.

Run from the repository root with:

    uv run python src/04_target_mix.py      # writes results/target_mix.csv
    uv run python src/05_decks.py           # writes results/decks/round_*.csv
    uv run python src/06_score.py

Reads (never modified)
----------------------
config.json
    exam_ids, copies_per_card_unweighted, memory_rates, flat_r,
    placebo_count, placebo_seeds.
derived/labels.csv
    id, kind, type, difficulty, needs_figure: card difficulty decides r;
    exam-item needs_figure drives extra run (b).
derived/items.csv
    item_id, exam, points: the held-out exam's points and its total.
derived/coverage.csv
    item_id, coverage, needs, covered, card_ids: the examiner's coverage.
results/decks/round_<exam>.csv
    one row per card, one column per deck (the named decks plus one per
    configured placebo seed).
plan.md
    only to check, word for word, that the three decision bars quoted in
    results/decisions.md are still the ones the plan holds.

Writes
------
results/scores.csv
    One row per round x sample x deck x rate set x run.
    Columns: round_index, held_out, sample, deck, deck_kind, placebo_seed,
    rate_set, run, n_items, total_points, E_points, E_pct, E_unweighted,
    delta_pp.
results/decisions.md
    The R1, R2 and R2.b verdicts with each bar quoted word for word, the
    headline and extra-run tables, the held-out vs in-sample comparison,
    the ceiling per exam, and the descriptive copy-share diagnostic.

Definitions (plan.md, "Analysis design (04-06)", fixed 12/01/2026)
-------------------------------------------------------------------
- Memory: p = 1 - (1 - r)^m for a card with m copies; r = 0.6 basic /
  0.3 advanced (rate set base), 0.8/0.5 (high) and 0.4/0.2 (low) for R2,
  and 0.6 for every card in extra run (c) (flat).
- Item probability: full -> product of p over its cited cards;
  partial -> (covered / needs) x that product; none -> 0.
- E = sum over the exam's items of points x probability.
- Delta = E(deck) - E(unweighted), in percentage points of the exam's
  total points (the points of the items analysed in that run).
- Samples: held_out (one exam) and in_sample (the building exams), both
  scored with the same round's decks and coverage.
- Placebo: each random deck's delta against the unweighted deck, per
  round; R2.b compares the weighted deck's mean delta over the rounds
  with the random decks' means over the rounds.
- Verdicts R1, R2 and R2.b use sample = held_out only.

Checks that stop the run before anything is written
---------------------------------------------------
- a missing or malformed input, an id out of place, a label outside
  codebook.md section 6;
- a cited card id that is not a card in labels.csv or not in a deck file;
- a full or partial item with no card ids, a none item with card ids, a
  duplicated cited id, needs <= 0 with full or partial coverage, or
  covered > needs;
- an item without exactly one coverage row;
- a deck file with the wrong header, cards, order, cell or copy total;
- a decision bar that no longer appears word for word in plan.md.

Known data limits, reported not fixed (see results/decisions.md)
---------------------------------------------------------------
- Some items have needs = 0; if they are coverage none they add 0 points
  and no division is made.
- The examiner caps the card ids per item, so some full or partial items
  cite fewer cards than covered.  Their probability is the product over
  the cited cards only, which makes it larger than a product over all
  covered parts would be.
- Advanced cards are rare, which is why extra run (c) and the no-floor
  deck exist.

A self-test with hand-computed values runs first on every execution.
Standard library only; no randomness, so the output is reproducible.
"""

from __future__ import annotations

import csv
import json
import math
import statistics
import sys
from pathlib import Path

from course_paths import ROOT, course_root, load_config
COURSE_NAME, COURSE_ROOT = course_root()
CONFIG_PATH = COURSE_ROOT / "course.json"
LABELS_PATH = COURSE_ROOT / "derived" / "labels.csv"
ITEMS_PATH = COURSE_ROOT / "derived" / "items.csv"
COVERAGE_PATH = COURSE_ROOT / "derived" / "coverage.csv"
DECKS_DIR = COURSE_ROOT / "results" / "decks"
PLAN_PATH = ROOT / "plan.md"
OUT_CSV = COURSE_ROOT / "results" / "scores.csv"
OUT_MD = COURSE_ROOT / "results" / "decisions.md"

# codebook.md section 6, "Allowed labels"; the codebook is frozen at v1.
TYPES = ["recall", "compute", "code", "other/unclear"]
DIFFICULTIES = ["basic", "advanced"]
LEVELS = ["none", "partial", "full"]

NAMED_DECKS = ["unweighted", "weighted", "weighted_type", "weighted_nofloor"]
RATE_SETS = ["base", "high", "low", "flat"]
R2_SETS = ["base", "high", "low"]
RUNS = ["headline", "partial_as_none", "drop_figure"]
SAMPLES = ["held_out", "in_sample"]

FLOOR_COPIES = 1
TOL = 1e-12

# plan.md "Decision rule": the bars are quoted from the plan and checked
# against it on every run, so decisions.md can never quote a stale rule.
BAR_R1 = (
    "R1(T1 + T2) Supported if the mean held-out Δ > 0 pp and Δ > 0 in at "
    "least 4 of 6 rounds"
)
BAR_R2 = (
    "R2(T2) Δ has the same sign in at least 2 of the 3 memory settings "
    "(0.6/0.3, 0.8/0.5, 0.4/0.2)"
)
BAR_R2B = (
    "R2.b(T2.b) The weighted deck's mean Δ is above the 95th percentile of "
    "the 100 random decks, meaning it beats ≥ 95 of 100"
)
BAR_T2B = (
    "T2.b) -> Refuted if the weighted deck beats fewer than 95 of the 100 "
    "random decks."
)
BARS = [BAR_R1, BAR_R2, BAR_R2B, BAR_T2B]


class InputError(Exception):
    """One or more problems with the inputs; nothing may be written."""

    def __init__(self, messages: list[str]) -> None:
        super().__init__("; ".join(messages))
        self.messages = messages


class SelfTestError(Exception):
    """A hand-computed example no longer matches the implementation."""


def display_path(path: Path) -> str:
    """Show a repo-relative path when possible, else the absolute path."""
    for base in (COURSE_ROOT, ROOT):
        try:
            return path.relative_to(base).as_posix()
        except ValueError:
            pass
    return str(path)


def read_csv_rows(path: Path, required: list[str], what: str) -> list[dict[str, str]]:
    """Read a CSV with utf-8-sig and check that the required columns exist."""
    if not path.is_file():
        raise InputError([f"missing input: {display_path(path)}"])
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        header = list(reader.fieldnames or [])
        rows = list(reader)
    missing = [column for column in required if column not in header]
    if missing:
        raise InputError([f"{what}: missing column(s): {', '.join(missing)}"])
    return rows


def read_config() -> dict:
    """Read config.json and check every key 06 relies on."""
    if not CONFIG_PATH.is_file():
        raise InputError([f"missing input: {display_path(CONFIG_PATH)}"])
    try:
        cfg = load_config(COURSE_ROOT)
    except json.JSONDecodeError as exc:
        raise InputError([f"config.json: not valid JSON: {exc}"]) from exc

    problems: list[str] = []
    if "exam_ids" not in cfg:
        course = cfg.get("course")
        exams = course.get("exams") if isinstance(course, dict) else None
        if isinstance(exams, dict) and exams:
            cfg["exam_ids"] = list(exams)
    exams = cfg.get("exam_ids")
    if (
        not isinstance(exams, list)
        or not all(isinstance(e, str) and e for e in exams)
        or len(set(exams)) != len(exams)
    ):
        problems.append(
            "config.json: exam_ids must be unique non-empty strings"
        )
    per_card = cfg.get("copies_per_card_unweighted")
    if not isinstance(per_card, int) or per_card <= 0:
        problems.append(
            "config.json: copies_per_card_unweighted must be a positive integer"
        )
    rates = cfg.get("memory_rates")
    if not isinstance(rates, dict) or set(rates) != {"base", "high", "low"}:
        problems.append("config.json: memory_rates must hold base, high and low")
    else:
        for name in ("base", "high", "low"):
            pair = rates.get(name)
            if (
                not isinstance(pair, list)
                or len(pair) != 2
                or not all(isinstance(v, (int, float)) and 0 < v <= 1 for v in pair)
            ):
                problems.append(
                    f"config.json: memory_rates.{name} must be two numbers in (0, 1]"
                )
    flat = cfg.get("flat_r")
    if not isinstance(flat, (int, float)) or not 0 < flat <= 1:
        problems.append("config.json: flat_r must be a number in (0, 1]")
    count = cfg.get("placebo_count")
    seeds = cfg.get("placebo_seeds")
    if not isinstance(count, int) or count <= 0:
        problems.append("config.json: placebo_count must be a positive integer")
    if not isinstance(seeds, list) or not all(isinstance(s, int) for s in seeds):
        problems.append("config.json: placebo_seeds must be a list of integers")
    elif isinstance(count, int) and len(seeds) != count:
        problems.append(
            f"config.json: placebo_count is {count} but placebo_seeds has "
            f"{len(seeds)} values"
        )
    elif len(set(seeds)) != len(seeds):
        problems.append("config.json: placebo_seeds has duplicate values")

    if problems:
        raise InputError(problems)
    return cfg


def read_labels() -> tuple[list[str], dict[str, str], dict[str, tuple[str, str]],
                           dict[str, str]]:
    """Read labels.csv; return (cards, difficulty, cell, item needs_figure)."""
    rows = read_csv_rows(
        LABELS_PATH,
        ["id", "kind", "type", "difficulty", "needs_figure"],
        "labels.csv",
    )
    problems: list[str] = []
    if not rows:
        problems.append("labels.csv: no rows")
    seen: set[str] = set()
    cards: list[str] = []
    difficulty_by_card: dict[str, str] = {}
    cell_by_card: dict[str, tuple[str, str]] = {}
    needs_figure_by_item: dict[str, str] = {}
    for row in rows:
        row_id = (row.get("id") or "").strip()
        kind = (row.get("kind") or "").strip()
        label_type = (row.get("type") or "").strip()
        difficulty = (row.get("difficulty") or "").strip()
        needs_figure = (row.get("needs_figure") or "").strip()
        if not row_id:
            problems.append("labels.csv: a row has an empty id")
            continue
        if row_id in seen:
            problems.append(f"labels.csv: duplicate id: {row_id}")
            continue
        seen.add(row_id)
        if kind not in {"card", "exam_item"}:
            problems.append(f"labels.csv {row_id}: kind {kind!r} not allowed")
        if label_type not in TYPES:
            problems.append(
                f"labels.csv {row_id}: type {label_type!r} not in codebook.md"
            )
        if difficulty not in DIFFICULTIES:
            problems.append(
                f"labels.csv {row_id}: difficulty {difficulty!r} not in codebook.md"
            )
        if needs_figure not in {"yes", "no"}:
            problems.append(
                f"labels.csv {row_id}: needs_figure {needs_figure!r} not allowed"
            )
        if kind == "card":
            cards.append(row_id)
            difficulty_by_card[row_id] = difficulty
            cell_by_card[row_id] = (label_type, difficulty)
        else:
            needs_figure_by_item[row_id] = needs_figure
    if problems:
        raise InputError(problems)
    cards.sort()
    if not cards:
        raise InputError(["labels.csv: no cards"])
    print(
        f"  labels.csv: {len(rows)} rows read, {len(cards)} cards kept, "
        f"{len(needs_figure_by_item)} exam items kept, 0 dropped"
    )
    return cards, difficulty_by_card, cell_by_card, needs_figure_by_item


def read_items(exams: list[str]) -> tuple[list[dict], dict[str, list[tuple[str, float]]],
                                         dict[str, float]]:
    """Read items.csv; return (rows, items by exam, points by exam)."""
    rows = read_csv_rows(ITEMS_PATH, ["item_id", "exam", "points"], "items.csv")
    problems: list[str] = []
    if not rows:
        problems.append("items.csv: no rows")
    seen: set[str] = set()
    items_by_exam: dict[str, list[tuple[str, float]]] = {e: [] for e in exams}
    points_by_exam: dict[str, float] = {e: 0.0 for e in exams}
    for row in rows:
        item_id = (row.get("item_id") or "").strip()
        exam = (row.get("exam") or "").strip()
        raw_points = (row.get("points") or "").strip()
        if not item_id:
            problems.append("items.csv: a row has an empty item_id")
            continue
        if item_id in seen:
            problems.append(f"items.csv: duplicate item_id: {item_id}")
            continue
        seen.add(item_id)
        if exam not in exams:
            problems.append(f"items.csv {item_id}: exam {exam!r} not in config.json")
            continue
        try:
            points = float(raw_points)
        except ValueError:
            problems.append(
                f"items.csv {item_id}: points {raw_points!r} is not a number"
            )
            continue
        if points <= 0:
            problems.append(f"items.csv {item_id}: points must be positive")
            continue
        items_by_exam[exam].append((item_id, points))
        points_by_exam[exam] += points

    missing_exams = [exam for exam in exams if not items_by_exam[exam]]
    if missing_exams:
        problems.append(
            "items.csv: no items for exam(s): " + ", ".join(missing_exams)
        )
    if problems:
        raise InputError(problems)

    print(
        f"  items.csv: {len(rows)} rows read, {len(seen)} kept, 0 dropped"
    )
    for exam in exams:
        print(
            f"    {exam:<5} {len(items_by_exam[exam]):>4} items  "
            f"{points_by_exam[exam]:>7.1f} points"
        )
    print(
        f"    total {sum(len(v) for v in items_by_exam.values()):>4} items  "
        f"{sum(points_by_exam.values()):>7.1f} points"
    )
    return rows, items_by_exam, points_by_exam


def read_coverage(items_by_exam: dict[str, list[tuple[str, float]]],
                  card_set: set[str]) -> tuple[dict[str, dict], dict[str, object]]:
    """Read coverage.csv, check it against the codebook and the items."""
    rows = read_csv_rows(
        COVERAGE_PATH,
        ["item_id", "coverage", "needs", "covered", "card_ids"],
        "coverage.csv",
    )
    item_ids = {item_id for items in items_by_exam.values() for item_id, _ in items}
    problems: list[str] = []
    if len(rows) != len(item_ids):
        problems.append(
            f"coverage.csv: {len(rows)} rows, expected {len(item_ids)}"
        )
    seen: set[str] = set()
    cov: dict[str, dict] = {}
    for row in rows:
        item_id = (row.get("item_id") or "").strip()
        level = (row.get("coverage") or "").strip()
        raw_needs = (row.get("needs") or "").strip()
        raw_covered = (row.get("covered") or "").strip()
        raw_ids = (row.get("card_ids") or "").strip()
        if not item_id:
            problems.append("coverage.csv: a row has an empty item_id")
            continue
        if item_id in seen:
            problems.append(f"coverage.csv: duplicate item_id: {item_id}")
            continue
        seen.add(item_id)
        if item_id not in item_ids:
            problems.append(f"coverage.csv {item_id}: no such item in items.csv")
        if level not in LEVELS:
            problems.append(f"coverage.csv {item_id}: coverage {level!r} not allowed")
            continue
        if not raw_needs.isdigit() or not raw_covered.isdigit():
            problems.append(
                f"coverage.csv {item_id}: needs {raw_needs!r} / covered "
                f"{raw_covered!r} must be whole numbers"
            )
            continue
        needs = int(raw_needs)
        covered = int(raw_covered)
        ids = [part.strip() for part in raw_ids.split(";") if part.strip()]
        if covered > needs:
            problems.append(
                f"coverage.csv {item_id}: covered {covered} > needs {needs}"
            )
        if level == "none":
            if covered != 0:
                problems.append(
                    f"coverage.csv {item_id}: none with covered {covered}"
                )
            if ids:
                problems.append(f"coverage.csv {item_id}: none with card ids")
        else:
            if needs <= 0:
                problems.append(
                    f"coverage.csv {item_id}: {level} with needs {needs}"
                )
            if not ids:
                problems.append(
                    f"coverage.csv {item_id}: {level} with no card ids"
                )
            if level == "full" and covered != needs:
                problems.append(
                    f"coverage.csv {item_id}: full with covered {covered} "
                    f"!= needs {needs}"
                )
            if level == "partial" and not 0 < covered < needs:
                problems.append(
                    f"coverage.csv {item_id}: partial with covered {covered}, "
                    f"needs {needs}"
                )
        if len(set(ids)) != len(ids):
            problems.append(f"coverage.csv {item_id}: duplicate card ids")
        for card in ids:
            if card not in card_set:
                problems.append(
                    f"coverage.csv {item_id}: cited card {card} is not a card "
                    "in labels.csv"
                )
        cov[item_id] = {
            "level": level,
            "needs": needs,
            "covered": covered,
            "ids": ids,
        }
    missing = sorted(item_ids - seen)
    if missing:
        problems.append(
            f"coverage.csv: {len(missing)} item(s) without a coverage row: "
            + ", ".join(missing[:5])
        )
    if problems:
        raise InputError(problems)

    levels = {level: 0 for level in LEVELS}
    for row in cov.values():
        levels[row["level"]] += 1
    cited = {card for row in cov.values() for card in row["ids"]}
    short = [
        (item_id, row["level"], row["covered"], row["needs"], len(row["ids"]))
        for item_id, row in cov.items()
        if row["ids"] and len(row["ids"]) != row["covered"]
    ]
    zero_needs = [
        item_id
        for item_id, row in cov.items()
        if row["needs"] == 0
    ]
    print(
        f"  coverage.csv: {len(rows)} rows read, {len(cov)} items, 0 dropped; "
        f"none {levels['none']}, partial {levels['partial']}, "
        f"full {levels['full']}"
    )
    print(
        f"    cited cards: {len(cited)} distinct, all cards and all present in "
        f"the deck files"
    )
    print(
        f"    needs = 0: {len(zero_needs)} item(s) "
        f"({', '.join(zero_needs) or 'none'}), all coverage none"
    )
    print(
        f"    cited ids < covered (the 3-id cap): {len(short)} row(s), "
        "e.g. "
        + ", ".join(
            f"{item_id} {level} covered {covered}/{needs}, {count} ids"
            for item_id, level, covered, needs, count in short[:3]
        )
    )
    return cov, {
        "cited_cards": sorted(cited),
        "short": short,
        "zero_needs": zero_needs,
    }


def read_decks(exams: list[str], cards: list[str],
               cell_by_card: dict[str, tuple[str, str]], seeds: list[int],
               total_copies: int, per_card: int) -> dict[str, dict[str, dict[str, int]]]:
    """Read the 6 deck files and check every deck against the plan's rules."""
    deck_names = NAMED_DECKS + [f"placebo_{seed}" for seed in seeds]
    expected_header = ["card_id", "cell"] + deck_names
    decks: dict[str, dict[str, dict[str, int]]] = {}
    problems: list[str] = []
    for exam in exams:
        path = DECKS_DIR / f"round_{exam}.csv"
        if not path.is_file():
            raise InputError(
                [f"missing input: {display_path(path)} (run src/05_decks.py first)"]
            )
        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            header = list(reader.fieldnames or [])
            rows = list(reader)
        if header != expected_header:
            problems.append(
                f"round_{exam}.csv: header has {len(header)} columns, expected "
                f"{len(expected_header)} in the 05 order"
            )
            continue
        if len(rows) != len(cards):
            problems.append(
                f"round_{exam}.csv: {len(rows)} rows, expected {len(cards)}"
            )
        if [row["card_id"] for row in rows] != cards:
            problems.append(
                f"round_{exam}.csv: card ids are not the {len(cards)} cards "
                "in sorted order"
            )
        by_deck: dict[str, dict[str, int]] = {}
        for name in deck_names:
            deck: dict[str, int] = {}
            for row in rows:
                card = row["card_id"]
                try:
                    copies = int((row[name] or "").strip())
                except ValueError:
                    problems.append(
                        f"round_{exam}.csv {name} {card}: bad copy count"
                    )
                    continue
                if copies < 0:
                    problems.append(
                        f"round_{exam}.csv {name} {card}: negative copies"
                    )
                deck[card] = copies
                if row["cell"] != f"{cell_by_card[card][0]}/{cell_by_card[card][1]}":
                    problems.append(
                        f"round_{exam}.csv {card}: cell {row['cell']!r} does not "
                        "match labels.csv"
                    )
            if len(deck) != len(cards):
                problems.append(
                    f"round_{exam}.csv {name}: {len(deck)} cards, expected "
                    f"{len(cards)}"
                )
            if sum(deck.values()) != total_copies:
                problems.append(
                    f"round_{exam}.csv {name}: {sum(deck.values())} copies, "
                    f"expected {total_copies}"
                )
            if name != "weighted_nofloor" and min(deck.values()) < FLOOR_COPIES:
                problems.append(
                    f"round_{exam}.csv {name}: a card has fewer than "
                    f"{FLOOR_COPIES} copy"
                )
            by_deck[name] = deck
        if len(by_deck.get("unweighted", {})) == len(cards):
            bad = [c for c, v in by_deck["unweighted"].items() if v != per_card]
            if bad:
                problems.append(
                    f"round_{exam}.csv unweighted: {len(bad)} card(s) not at "
                    f"{per_card} copies"
                )
        decks[exam] = by_deck
    if problems:
        raise InputError(problems)
    print(
        f"  deck files: {len(exams)} read, {len(deck_names)} decks each "
        f"({len(NAMED_DECKS)} named + {len(seeds)} placebo), "
        f"{len(cards)} cards, {total_copies} copies, all checked"
    )
    return decks


def check_plan_bars() -> bool:
    """Stop if a bar quoted in decisions.md is not in plan.md word for word.

    Return True when plan.md holds the in-sample line, so the note about it in
    decisions.md is written only while the plan is missing that line.
    """
    if not PLAN_PATH.is_file():
        raise InputError([f"missing input: {display_path(PLAN_PATH)}"])
    text = PLAN_PATH.read_text(encoding="utf-8")
    missing = [bar for bar in BARS if bar not in text]
    if missing:
        raise InputError(
            ["plan.md no longer holds this bar word for word: " + bar
             for bar in missing]
        )
    # The in-sample addition was requested on 12/02/2026; if the plan line
    # is not there yet, say so instead of silently pretending it was.
    in_sample = "in-sample" in text or "in sample" in text
    found = "found" if in_sample else "not found (requested 12/02, reported below)"
    print(
        f"  plan.md: {len(BARS)} decision bar(s) found word for word; "
        f"in-sample line {found}"
    )
    return in_sample


def card_p(copies: int, r: float) -> float:
    """Probability a card with `copies` copies is remembered: 1-(1-r)^m."""
    return 1.0 - (1.0 - r) ** copies


def item_prob(level: str, needs: int, covered: int, ids: list[str],
              p_by_card: dict[str, float], run: str) -> float:
    """The plan's item probability for one coverage row."""
    if level == "none":
        return 0.0
    if level == "partial" and run == "partial_as_none":
        return 0.0
    product = 1.0
    for card in ids:
        product *= p_by_card[card]
    if level == "full":
        return product
    return (covered / needs) * product


def delta_pp(e_deck: float, e_unweighted: float, total_points: float) -> float:
    """Delta in percentage points of the exam's total points."""
    if total_points <= 0:
        raise ValueError("delta_pp needs a positive total")
    return 100.0 * (e_deck - e_unweighted) / total_points


def rank_of(value: float, values: list[float]) -> tuple[int, int, int]:
    """(rank, number above, number below); rank 1 = highest, ties share it."""
    above = sum(1 for other in values if other > value + TOL)
    below = sum(1 for other in values if other < value - TOL)
    return 1 + above, above, below


def nearest_rank_percentile(sorted_values: list[float], q: float) -> float:
    """Nearest-rank percentile: the ceil(q*n)-th smallest value."""
    n = len(sorted_values)
    if n == 0:
        raise ValueError("percentile needs at least one value")
    k = max(1, min(n, math.ceil(q * n)))
    return sorted_values[k - 1]


def self_test() -> None:
    """Hand-computed values; stop the run if any number is off."""
    checks: list[str] = []

    def expect(name: str, got, want) -> None:
        if got != want:
            raise SelfTestError(f"self-test {name}: got {got!r}, expected {want!r}")
        checks.append(name)

    def expect_close(name: str, got: float, want: float) -> None:
        if abs(got - want) > 1e-12:
            raise SelfTestError(f"self-test {name}: got {got!r}, expected {want!r}")
        checks.append(name)

    expect_close("p m=1 r=0.6", card_p(1, 0.6), 0.6)
    expect_close("p m=2 r=0.6", card_p(2, 0.6), 0.84)
    expect_close("p m=3 r=0.6", card_p(3, 0.6), 0.936)
    expect_close("p m=0 r=0.6", card_p(0, 0.6), 0.0)
    expect_close("p m=1 r=0.3", card_p(1, 0.3), 0.3)

    p = {"a": 0.84, "b": 0.6}
    expect_close(
        "full product", item_prob("full", 2, 2, ["a", "b"], p, "headline"), 0.504
    )
    expect_close(
        "partial 1/4", item_prob("partial", 4, 1, ["a"], p, "headline"), 0.21
    )
    expect_close(
        "partial as none",
        item_prob("partial", 4, 1, ["a"], p, "partial_as_none"),
        0.0,
    )
    expect("none", item_prob("none", 0, 0, [], p, "headline"), 0.0)
    expect_close("delta pp", delta_pp(10.0, 9.0, 50.0), 2.0)

    expect("rank mid", rank_of(2.0, [1.0, 2.0, 3.0]), (2, 1, 1))
    expect("rank top", rank_of(3.0, [1.0, 2.0, 3.0]), (1, 0, 2))
    expect("rank tie shares", rank_of(2.0, [1.0, 2.0, 2.0, 3.0]), (2, 1, 1))
    expect(
        "p95 nearest rank of 1..100",
        nearest_rank_percentile([float(i) for i in range(1, 101)], 0.95),
        95.0,
    )

    print(
        f"self-test: {len(checks)} checks pass (p, full/partial/none, "
        "partial as none, delta, rank, p95)"
    )


def summary(values: list[float]) -> dict[str, float]:
    """Mean, sample sd, min, max and count > 0."""
    return {
        "mean": statistics.fmean(values),
        "sd": statistics.stdev(values) if len(values) > 1 else 0.0,
        "min": min(values),
        "max": max(values),
        "pos": sum(1 for v in values if v > TOL),
        "n": len(values),
    }


def sign_of(value: float) -> int:
    """-1, 0 or +1; a value inside the tolerance is a zero, not a sign."""
    if value > TOL:
        return 1
    if value < -TOL:
        return -1
    return 0


def fmt(value: float, digits: int = 3) -> str:
    """A signed number for decisions.md; no -0.000."""
    if abs(value) < 0.5 * 10 ** (-digits):
        value = 0.0
    return f"{value:+.{digits}f}"


def count_word(n: int) -> str:
    """A small count as a word, so prose keeps its form; digits above 10."""
    words = ["zero", "one", "two", "three", "four", "five", "six", "seven",
             "eight", "nine", "ten"]
    return words[n] if 0 <= n < len(words) else str(n)


def md_table(header: list[str], rows: list[list[str]]) -> str:
    """A GitHub markdown table."""
    lines = ["| " + " | ".join(header) + " |",
             "|" + "|".join("---" for _ in header) + "|"]
    for row in rows:
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines)


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    try:
        self_test()
    except SelfTestError as exc:
        print(f"ERROR: {exc}; nothing written", file=sys.stderr)
        return 1

    try:
        cfg = read_config()
        exams: list[str] = list(cfg["exam_ids"])
        per_card: int = int(cfg["copies_per_card_unweighted"])
        seeds: list[int] = list(cfg["placebo_seeds"])
        rates = {
            "base": (float(cfg["memory_rates"]["base"][0]),
                     float(cfg["memory_rates"]["base"][1])),
            "high": (float(cfg["memory_rates"]["high"][0]),
                     float(cfg["memory_rates"]["high"][1])),
            "low": (float(cfg["memory_rates"]["low"][0]),
                    float(cfg["memory_rates"]["low"][1])),
            "flat": (float(cfg["flat_r"]), float(cfg["flat_r"])),
        }
        cards, difficulty_by_card, cell_by_card, needs_figure = read_labels()
        total_copies: int = per_card * len(cards)
        print(
            f"  config.json: {len(exams)} exams ({', '.join(exams)}), "
            f"{total_copies} copies, {per_card} per card unweighted, "
            f"{len(seeds)} placebo seeds {seeds[0]}-{seeds[-1]}"
        )
        items, items_by_exam, points_by_exam = read_items(exams)
        coverage, cov_notes = read_coverage(items_by_exam, set(cards))
        decks = read_decks(
            exams, cards, cell_by_card, seeds, total_copies, per_card
        )
        plan_has_in_sample = check_plan_bars()
    except InputError as exc:
        print(f"ERROR: {len(exc.messages)} problem(s); nothing written",
              file=sys.stderr)
        for problem in exc.messages:
            print(f"  - {problem}", file=sys.stderr)
        return 1

    deck_names = NAMED_DECKS + [f"placebo_{seed}" for seed in seeds]

    # --- rounds, item sets and totals ------------------------------------
    rounds: list[dict] = []
    for index, held_out in enumerate(exams, start=1):
        building = [exam for exam in exams if exam != held_out]
        rounds.append({
            "index": index,
            "held_out": held_out,
            "building": building,
            "items": {
                "held_out": items_by_exam[held_out],
                "in_sample": [item for exam in building
                              for item in items_by_exam[exam]],
            },
        })
    totals: dict[tuple[int, str, str], float] = {}
    item_set: dict[tuple[int, str, str], list[tuple[str, float]]] = {}
    for rnd in rounds:
        for sample in SAMPLES:
            base_items = rnd["items"][sample]
            for run in RUNS:
                if run == "drop_figure":
                    selected = [it for it in base_items
                                if needs_figure.get(it[0]) != "yes"]
                else:
                    selected = list(base_items)
                key = (rnd["index"], sample, run)
                item_set[key] = selected
                totals[key] = sum(points for _, points in selected)
    held_counts = [len(item_set[(r["index"], "held_out", "headline")])
                   for r in rounds]
    sample_counts = [len(item_set[(r["index"], "in_sample", "headline")])
                     for r in rounds]
    print(
        f"  rounds: {len(rounds)}; held-out items "
        f"{min(held_counts)}-{max(held_counts)}, in-sample items "
        f"{min(sample_counts)}-{max(sample_counts)} per round"
    )
    for rnd in rounds:
        line = []
        for sample in SAMPLES:
            line.append(
                f"{sample} {len(item_set[(rnd['index'], sample, 'headline')])} "
                f"items/{totals[(rnd['index'], sample, 'headline')]:.1f} pts"
            )
        print(f"    round {rnd['index']} {rnd['held_out']}: " + "; ".join(line))

    # --- score every deck -------------------------------------------------
    scores: dict[tuple[str, str, str, str, str], dict] = {}
    for rnd in rounds:
        held_out = rnd["held_out"]
        for rate_set in RATE_SETS:
            r_basic, r_advanced = rates[rate_set]
            for deck_name in deck_names:
                deck = decks[held_out][deck_name]
                p_by_card = {
                    card: card_p(copies, r_advanced
                                 if difficulty_by_card[card] == "advanced"
                                 else r_basic)
                    for card, copies in deck.items()
                }
                for sample in SAMPLES:
                    for run in RUNS:
                        rows_here = item_set[(rnd["index"], sample, run)]
                        e = 0.0
                        for item_id, points in rows_here:
                            row = coverage[item_id]
                            prob = item_prob(
                                row["level"], row["needs"], row["covered"],
                                row["ids"], p_by_card, run,
                            )
                            if prob:
                                e += points * prob
                        total = totals[(rnd["index"], sample, run)]
                        scores[(held_out, sample, deck_name, rate_set, run)] = {
                            "E": e,
                            "total": total,
                            "n": len(rows_here),
                        }
        print(
            f"    round {rnd['index']}/{len(rounds)} {held_out}: "
            f"{len(deck_names)} decks x {len(RATE_SETS)} rate sets x "
            f"{len(RUNS)} runs x {len(SAMPLES)} samples scored"
        )
    print(
        f"  scores: {len(scores)} deck-scores = {len(rounds)} rounds x "
        f"{len(SAMPLES)} samples x {len(RATE_SETS)} rate sets x "
        f"{len(RUNS)} runs x {len(deck_names)} decks"
    )

    # --- deltas -----------------------------------------------------------
    records: dict[tuple[str, str, str, str, str], dict] = {}
    for key, rec in scores.items():
        held_out, sample, deck_name, rate_set, run = key
        base = scores[(held_out, sample, "unweighted", rate_set, run)]
        rec["delta"] = delta_pp(rec["E"], base["E"], rec["total"])
        records[key] = rec

    def rec(held_out: str, sample: str, deck: str,
            rate_set: str = "base", run: str = "headline") -> dict:
        return records[(held_out, sample, deck, rate_set, run)]

    # --- print the headline table ---------------------------------------
    print("\nheadline: weighted vs unweighted, rate set base, held-out exam")
    print("  round  held-out  E(weighted)  E(unweighted)  total   delta_pp")
    headline_rows: list[list[str]] = []
    for rnd in rounds:
        held_out = rnd["held_out"]
        weighted = rec(held_out, "held_out", "weighted")
        base = rec(held_out, "held_out", "unweighted")
        print(
            f"  {rnd['index']:>5}  {held_out:<8} {weighted['E']:>12.3f} "
            f"{base['E']:>13.3f} {weighted['total']:>7.1f} "
            f"{fmt(weighted['delta']):>10}"
        )
        headline_rows.append([
            str(rnd["index"]), held_out, f"{weighted['E']:.3f}",
            f"{base['E']:.3f}", f"{weighted['total']:.1f}",
            fmt(weighted["delta"]),
        ])
    headline_deltas = [rec(r["held_out"], "held_out", "weighted")["delta"]
                       for r in rounds]
    headline_stats = summary(headline_deltas)
    print(
        f"  mean {fmt(headline_stats['mean'])} sd {headline_stats['sd']:.3f} "
        f"min {fmt(headline_stats['min'])} max {fmt(headline_stats['max'])} "
        f"positive {headline_stats['pos']}/{headline_stats['n']}"
    )

    # --- R1 ---------------------------------------------------------------
    r1_bar = math.ceil(2 / 3 * len(rounds))
    r1_met = headline_stats["mean"] > 0 and headline_stats["pos"] >= r1_bar
    print(
        f"\nR1: mean held-out delta {fmt(headline_stats['mean'])} pp; "
        f"positive in {headline_stats['pos']}/{len(rounds)} rounds -> "
        f"{'MET' if r1_met else 'NOT MET'}"
    )

    # --- R2 ---------------------------------------------------------------
    rate_means = {
        rate_set: summary([rec(r["held_out"], "held_out", "weighted", rate_set)
                           ["delta"] for r in rounds])
        for rate_set in R2_SETS
    }
    base_sign = sign_of(rate_means["base"]["mean"])
    agreeing = [
        rate_set for rate_set in R2_SETS
        if base_sign != 0 and sign_of(rate_means[rate_set]["mean"]) == base_sign
    ]
    r2_met = len(agreeing) >= math.ceil(2 / 3 * len(R2_SETS))
    print("\nR2: mean held-out delta per memory setting")
    for rate_set in R2_SETS:
        stats = rate_means[rate_set]
        print(
            f"  {rate_set:<4} r={rates[rate_set][0]:.1f}/{rates[rate_set][1]:.1f} "
            f"mean {fmt(stats['mean'])} sd {stats['sd']:.3f} "
            f"min {fmt(stats['min'])} max {fmt(stats['max'])} "
            f"positive {stats['pos']}/{len(rounds)}"
        )
    print(
        f"  same sign as base: {len(agreeing)}/{len(R2_SETS)} "
        f"({', '.join(agreeing)}) "
        f"-> {'MET' if r2_met else 'NOT MET'}"
    )

    # --- R2.b -------------------------------------------------------------
    placebo_rounds: dict[int, dict] = {}
    for rnd in rounds:
        held_out = rnd["held_out"]
        weighted_delta = rec(held_out, "held_out", "weighted")["delta"]
        placebo_deltas = [
            rec(held_out, "held_out", f"placebo_{seed}")["delta"] for seed in seeds
        ]
        rank, above, below = rank_of(weighted_delta, placebo_deltas)
        placebo_rounds[rnd["index"]] = {
            "held_out": held_out,
            "weighted": weighted_delta,
            "placebos": placebo_deltas,
            "rank": rank,
            "above": above,
            "below": below,
            "median": statistics.median(placebo_deltas),
            "min": min(placebo_deltas),
            "max": max(placebo_deltas),
        }
    weighted_mean = statistics.fmean(
        [placebo_rounds[r["index"]]["weighted"] for r in rounds]
    )
    placebo_means = [
        statistics.fmean([placebo_rounds[r["index"]]["placebos"][i]
                          for r in rounds])
        for i in range(len(seeds))
    ]
    placebo_means_sorted = sorted(placebo_means)
    beats = sum(1 for m in placebo_means if m < weighted_mean - TOL)
    placebo_above = sum(1 for m in placebo_means if m > weighted_mean + TOL)
    p95 = nearest_rank_percentile(placebo_means_sorted, 0.95)
    r2b_bar = math.ceil(0.95 * len(seeds))
    r2b_met = beats >= r2b_bar
    print(
        f"\nR2.b: weighted delta against the {len(seeds)} placebo decks, "
        "per round"
    )
    print("  round  held-out  weighted   rank  above  below   placebo median")
    for rnd in rounds:
        row = placebo_rounds[rnd["index"]]
        print(
            f"  {rnd['index']:>5}  {row['held_out']:<8} "
            f"{fmt(row['weighted']):>9} {row['rank']:>5} {row['above']:>6} "
            f"{row['below']:>6} {fmt(row['median']):>15}"
        )
    print(
        f"  {len(rounds)}-round means: weighted {fmt(weighted_mean)}; placebos "
        f"min {fmt(placebo_means_sorted[0])} median "
        f"{fmt(statistics.median(placebo_means))} p95 {fmt(p95)} "
        f"max {fmt(placebo_means_sorted[-1])}"
    )
    print(
        f"  weighted beats {beats}/{len(seeds)} placebos "
        f"({placebo_above} above it) -> {'MET' if r2b_met else 'NOT MET'}"
    )

    # --- held-out vs in-sample -------------------------------------------
    compare_decks = ["weighted", "weighted_type", "weighted_nofloor"]
    compare: dict[str, dict] = {}
    for deck_name in compare_decks:
        held_out_stats = summary(
            [rec(r["held_out"], "held_out", deck_name)["delta"] for r in rounds]
        )
        in_sample_stats = summary(
            [rec(r["held_out"], "in_sample", deck_name)["delta"] for r in rounds]
        )
        compare[deck_name] = {"held_out": held_out_stats,
                              "in_sample": in_sample_stats}
    print("\nheld-out vs in-sample (rate set base, headline)")
    print("  deck              held_out mean  in_sample mean  difference")
    for deck_name in compare_decks:
        h = compare[deck_name]["held_out"]["mean"]
        i = compare[deck_name]["in_sample"]["mean"]
        print(
            f"  {deck_name:<17} {fmt(h):>13} {fmt(i):>15} {fmt(i - h):>12}"
        )

    # --- extra runs -------------------------------------------------------
    extra_runs = [
        ("headline", "weighted", "base", "headline"),
        ("(a) partial as none", "weighted", "base", "partial_as_none"),
        ("(b) needs_figure removed", "weighted", "base", "drop_figure"),
        ("(c) r = 0.6 every card", "weighted", "flat", "headline"),
        ("(d) weighted by type", "weighted_type", "base", "headline"),
        ("(e) no 1-copy floor", "weighted_nofloor", "base", "headline"),
    ]
    extra: dict[str, dict] = {}
    for label, deck_name, rate_set, run in extra_runs:
        held_out_stats = summary(
            [rec(r["held_out"], "held_out", deck_name, rate_set, run)["delta"]
             for r in rounds]
        )
        in_sample_stats = summary(
            [rec(r["held_out"], "in_sample", deck_name, rate_set, run)["delta"]
             for r in rounds]
        )
        extra[label] = {
            "deck": deck_name, "rate_set": rate_set, "run": run,
            "held_out": held_out_stats, "in_sample": in_sample_stats,
        }
    headline_mean = extra["headline"]["held_out"]["mean"]
    print("\nextra runs (rate set base unless noted; held-out delta)")
    for label, _, _, _ in extra_runs:
        stats = extra[label]["held_out"]
        print(
            f"  {label:<26} mean {fmt(stats['mean'])} sd {stats['sd']:.3f} "
            f"min {fmt(stats['min'])} max {fmt(stats['max'])} "
            f"positive {stats['pos']}/{len(rounds)}  vs headline "
            f"{fmt(stats['mean'] - headline_mean)}"
        )

    # --- ceiling per exam -------------------------------------------------
    ceiling: dict[str, dict] = {}
    for exam in exams:
        reachable = 0.0
        for item_id, points in items_by_exam[exam]:
            row = coverage[item_id]
            if row["level"] == "none":
                continue
            if row["level"] == "full":
                prob = 1.0
            else:
                prob = row["covered"] / row["needs"]
            reachable += points * prob
        ceiling[exam] = {
            "points": reachable,
            "total": points_by_exam[exam],
            "pct": 100.0 * reachable / points_by_exam[exam],
        }
    print("\nceiling per exam (every card remembered, p = 1)")
    for exam in exams:
        c = ceiling[exam]
        print(
            f"  {exam:<5} {c['points']:>7.1f} of {c['total']:>7.1f} points "
            f"({c['pct']:>5.1f}%)"
        )

    # --- copy-share diagnostic -------------------------------------------
    diagnostic: dict[int, dict] = {}
    for rnd in rounds:
        held_out = rnd["held_out"]
        cited = sorted({card for item_id, _ in items_by_exam[held_out]
                        for card in coverage[item_id]["ids"]})
        row = {"cited": cited, "decks": {}}
        for deck_name in NAMED_DECKS:
            deck = decks[held_out][deck_name]
            on_cited = sum(deck[card] for card in cited)
            empty = sum(1 for card in cited if deck[card] == 0)
            row["decks"][deck_name] = {
                "share": 100.0 * on_cited / total_copies,
                "copies": on_cited,
                "empty": empty,
            }
        diagnostic[rnd["index"]] = row

    advanced_cards = [card for card in cards
                      if difficulty_by_card[card] == "advanced"]
    cited_count = {card: 0 for card in advanced_cards}
    for item_id, row in coverage.items():
        for card in row["ids"]:
            if card in cited_count:
                cited_count[card] += 1
    advanced_per_round = {
        r["index"]: {card: sum(1 for item_id, _ in items_by_exam[r["held_out"]]
                               if card in coverage[item_id]["ids"])
                     for card in cited_count}
        for r in rounds
    }
    print("\ncopy share on cards cited by at least one held-out item")
    print("  round  held-out  cited  unweighted  weighted  weighted_type  nofloor")
    for rnd in rounds:
        row = diagnostic[rnd["index"]]
        shares = "  ".join(
            f"{row['decks'][name]['share']:>6.1f}%" for name in NAMED_DECKS
        )
        print(
            f"  {rnd['index']:>5}  {rnd['held_out']:<8} {len(row['cited']):>5}  "
            f"{shares}"
        )
    print(
        f"  advanced cards cited by any of the {len(items)} items: "
        + ", ".join(f"{card} {count}" for card, count in cited_count.items())
    )

    # --- rows -------------------------------------------------------------
    columns = [
        "round_index", "held_out", "sample", "deck", "deck_kind",
        "placebo_seed", "rate_set", "run", "n_items", "total_points",
        "E_points", "E_pct", "E_unweighted", "delta_pp",
    ]
    table: list[list[str]] = []
    for rnd in rounds:
        held_out = rnd["held_out"]
        for sample in SAMPLES:
            for deck_name in deck_names:
                if deck_name.startswith("placebo_"):
                    deck_kind = "placebo"
                    seed = deck_name.split("_")[1]
                else:
                    deck_kind = deck_name
                    seed = ""
                for rate_set in RATE_SETS:
                    for run in RUNS:
                        r = records[(held_out, sample, deck_name, rate_set, run)]
                        base = records[(held_out, sample, "unweighted",
                                        rate_set, run)]
                        table.append([
                            str(rnd["index"]),
                            held_out,
                            sample,
                            deck_name,
                            deck_kind,
                            seed,
                            rate_set,
                            run,
                            str(r["n"]),
                            f"{r['total']:.1f}",
                            f"{r['E']:.6f}",
                            f"{100.0 * r['E'] / r['total']:.6f}",
                            f"{base['E']:.6f}",
                            f"{r['delta']:.6f}",
                        ])
    expected_rows = (len(rounds) * len(SAMPLES) * len(deck_names)
                     * len(RATE_SETS) * len(RUNS))
    if len(table) != expected_rows:
        print(
            f"ERROR: {len(table)} rows, expected {expected_rows}; nothing "
            "written",
            file=sys.stderr,
        )
        return 1
    print(
        f"\n  scores.csv rows: {len(table)} = {len(rounds)} rounds x "
        f"{len(SAMPLES)} samples x {len(deck_names)} decks x "
        f"{len(RATE_SETS)} rate sets x {len(RUNS)} runs"
    )

    # --- decisions.md -----------------------------------------------------
    lines: list[str] = []
    lines.append("# Decisions (06)")
    lines.append("")
    lines.append(
        "Made by `src/06_score.py` from `results/scores.csv`; every number "
        "below is computed by that script, and no number is typed by hand. "
        "Verdicts R1, R2 and R2.b use the held-out sample only."
    )
    lines.append("")

    lines.append("## Inputs")
    lines.append("")
    lines.append(md_table(
        ["File", "Rows used", "Note"],
        [
            ["`config.json`", f"{len(exams)} exams", "rates, flat_r, seeds"],
            ["`derived/labels.csv`", f"{len(cards)} cards + "
             f"{len(needs_figure)} items", "difficulty, needs_figure"],
            ["`derived/items.csv`", f"{len(items)} items",
             f"{sum(points_by_exam.values()):.1f} points"],
            ["`derived/coverage.csv`", f"{len(coverage)} items",
             f"none {sum(1 for r in coverage.values() if r['level'] == 'none')}, "
             f"partial {sum(1 for r in coverage.values() if r['level'] == 'partial')}, "
             f"full {sum(1 for r in coverage.values() if r['level'] == 'full')}"],
            ["`results/decks/round_*.csv`", f"{len(deck_names)} decks x "
             f"{len(exams)} rounds", f"{total_copies} copies each"],
        ],
    ))
    lines.append("")

    lines.append("## Headline")
    lines.append("")
    lines.append(
        "Weighted deck against the unweighted deck, rate set base, held-out "
        "exam, Δ in pp of the exam's points."
    )
    lines.append("")
    lines.append(md_table(
        ["Round", "Held out", "E(weighted)", "E(unweighted)", "Total points",
         "Δ (pp)"],
        headline_rows,
    ))
    lines.append("")
    lines.append(
        f"Mean Δ {fmt(headline_stats['mean'])} pp (sd {headline_stats['sd']:.3f}, "
        f"min {fmt(headline_stats['min'])}, max {fmt(headline_stats['max'])}), "
        f"positive in {headline_stats['pos']} of {headline_stats['n']} rounds."
    )
    lines.append("")

    lines.append("## R1")
    lines.append("")
    lines.append(f"Bar, quoted from `plan.md`: \"{BAR_R1}\"")
    lines.append("")
    lines.append(
        f"Mean held-out Δ = {fmt(headline_stats['mean'])} pp; Δ > 0 in "
        f"{headline_stats['pos']} of {len(rounds)} rounds. "
        f"**R1: {'met' if r1_met else 'not met'}.**"
    )
    lines.append("")

    lines.append("## R2")
    lines.append("")
    lines.append(f"Bar, quoted from `plan.md`: \"{BAR_R2}\"")
    lines.append("")
    lines.append(md_table(
        ["Rate set", "r basic/advanced", "Mean Δ (pp)", "sd", "Min", "Max",
         "Rounds > 0"],
        [
            [rate_set, f"{rates[rate_set][0]:.1f}/{rates[rate_set][1]:.1f}",
             fmt(rate_means[rate_set]["mean"]),
             f"{rate_means[rate_set]['sd']:.3f}",
             fmt(rate_means[rate_set]["min"]),
             fmt(rate_means[rate_set]["max"]),
             str(rate_means[rate_set]["pos"])]
            for rate_set in R2_SETS
        ],
    ))
    lines.append("")
    lines.append(
        f"Base sign {'positive' if base_sign > 0 else 'negative' if base_sign < 0 else 'zero'}; "
        f"{len(agreeing)} of {len(R2_SETS)} settings share it "
        f"({', '.join(agreeing) if agreeing else 'none'}). "
        f"**R2: {'met' if r2_met else 'not met'}.**"
    )
    lines.append("")
    lines.append(
        "R2 asks only whether the sign is stable across the three settings, "
        "not whether it is positive: here the shared sign is "
        f"{'positive' if base_sign > 0 else 'negative' if base_sign < 0 else 'zero'}"
        ", so no learning speed reverses the headline result. The direction "
        "itself is R1's question."
    )
    lines.append("")

    lines.append("## R2.b")
    lines.append("")
    lines.append(f"Bar, quoted from `plan.md`: \"{BAR_R2B}\"")
    lines.append("")
    lines.append(f"The test's own refutation line: \"{BAR_T2B}\"")
    lines.append("")
    lines.append(md_table(
        ["Round", "Held out", "Weighted Δ", "Rank", "Placebos above",
         "Placebos below", "Placebo median Δ"],
        [
            [str(rnd["index"]), placebo_rounds[rnd["index"]]["held_out"],
             fmt(placebo_rounds[rnd["index"]]["weighted"]),
             str(placebo_rounds[rnd["index"]]["rank"]),
             str(placebo_rounds[rnd["index"]]["above"]),
             str(placebo_rounds[rnd["index"]]["below"]),
             fmt(placebo_rounds[rnd["index"]]["median"])]
            for rnd in rounds
        ],
    ))
    lines.append("")
    lines.append(
        f"{count_word(len(rounds)).capitalize()}-round means: weighted "
        f"{fmt(weighted_mean)} pp; placebos min "
        f"{fmt(placebo_means_sorted[0])}, median "
        f"{fmt(statistics.median(placebo_means))}, 95th percentile (nearest "
        f"rank) {fmt(p95)}, max {fmt(placebo_means_sorted[-1])}. The weighted "
        f"deck beats {beats} of {len(seeds)} placebos; {placebo_above} "
        f"placebo means sit above it."
    )
    lines.append("")
    lines.append(
        f"**R2.b: {'met' if r2b_met else 'not met'}** (needs at least "
        f"{r2b_bar} of {len(seeds)}; the weighted mean is "
        f"{'above' if weighted_mean > p95 else 'not above'} "
        "the 95th percentile)."
    )
    lines.append("")

    lines.append("## Held-out against in-sample")
    lines.append("")
    lines.append(
        "The in-sample score puts each round's decks on the five building "
        "exams; the in-sample Δ is in pp of those exams' points (in run (b) "
        "the denominator is the points that remain after the drop). Rate set "
        "base, headline run, Δ against the unweighted deck of the same "
        "sample. These rows are descriptive: no verdict uses them."
    )
    lines.append("")
    lines.append(md_table(
        ["Deck", "Held-out mean Δ", "sd", "Rounds > 0", "In-sample mean Δ",
         "sd", "Rounds > 0", "In-sample − held-out"],
        [
            [deck_name,
             fmt(compare[deck_name]["held_out"]["mean"]),
             f"{compare[deck_name]['held_out']['sd']:.3f}",
             str(compare[deck_name]["held_out"]["pos"]),
             fmt(compare[deck_name]["in_sample"]["mean"]),
             f"{compare[deck_name]['in_sample']['sd']:.3f}",
             str(compare[deck_name]["in_sample"]["pos"]),
             fmt(compare[deck_name]["in_sample"]["mean"]
                 - compare[deck_name]["held_out"]["mean"])]
            for deck_name in compare_decks
        ],
    ))
    lines.append("")
    lines.append(md_table(
        ["Round", "Held out"]
        + [f"{deck_name} held-out" for deck_name in compare_decks]
        + [f"{deck_name} in-sample" for deck_name in compare_decks],
        [
            [str(rnd["index"]), rnd["held_out"]]
            + [fmt(rec(rnd["held_out"], "held_out", deck_name)["delta"])
               for deck_name in compare_decks]
            + [fmt(rec(rnd["held_out"], "in_sample", deck_name)["delta"])
               for deck_name in compare_decks]
            for rnd in rounds
        ],
    ))
    lines.append("")

    lines.append("## Extra runs")
    lines.append("")
    lines.append(
        "None of these replaces the headline. Run (a) counts partial as none, "
        "(b) removes the items whose `needs_figure` is yes (the denominator "
        "drops to those items' points), (c) sets r = 0.6 for every card, "
        "(d) is the deck weighted by type only, (e) is the deck without the "
        "1-copy floor."
    )
    lines.append("")
    lines.append(md_table(
        ["Run", "Deck", "Rate set", "Held-out mean Δ", "sd", "Min", "Max",
         "Rounds > 0", "vs headline", "In-sample mean Δ"],
        [
            [label, extra[label]["deck"], extra[label]["rate_set"],
             fmt(extra[label]["held_out"]["mean"]),
             f"{extra[label]['held_out']['sd']:.3f}",
             fmt(extra[label]["held_out"]["min"]),
             fmt(extra[label]["held_out"]["max"]),
             str(extra[label]["held_out"]["pos"]),
             fmt(extra[label]["held_out"]["mean"] - headline_mean),
             fmt(extra[label]["in_sample"]["mean"])]
            for label, _, _, _ in extra_runs
        ],
    ))
    lines.append("")

    lines.append("## Ceiling per exam")
    lines.append("")
    lines.append(
        "The score with every card remembered (p = 1): a full item counts in "
        "full, a partial item at covered / needs, a none item at 0. It shows "
        "how much of each exam no deck can reach."
    )
    lines.append("")
    lines.append(md_table(
        ["Exam", "Reachable points", "Exam points", "Share reachable"],
        [
            [exam, f"{ceiling[exam]['points']:.1f}",
             f"{ceiling[exam]['total']:.1f}", f"{ceiling[exam]['pct']:.1f}%"]
            for exam in exams
        ],
    ))
    lines.append("")

    lines.append("## Where the copies sit")
    lines.append("")
    lines.append(
        f"Descriptive, no verdict: the share of each deck's {total_copies:,} "
        "copies that sit on cards cited by at least one item of that round's "
        "held-out exam. The last column counts cited cards left with 0 copies."
    )
    lines.append("")
    diag_rows: list[list[str]] = []
    for rnd in rounds:
        row = diagnostic[rnd["index"]]
        diag_rows.append(
            [str(rnd["index"]), rnd["held_out"], str(len(row["cited"]))]
            + [f"{row['decks'][name]['share']:.1f}%"
               for name in NAMED_DECKS]
            + [str(row["decks"]["weighted_nofloor"]["empty"])]
        )
    lines.append(md_table(
        ["Round", "Held out", "Cited cards"]
        + [f"{name} share" for name in NAMED_DECKS]
        + ["0-copy cited cards (nofloor)"],
        diag_rows,
    ))
    lines.append("")
    lines.append(
        f"Advanced-card citations over all {len(items)} items: "
        + ", ".join(f"`{card}` {count}" for card, count in cited_count.items())
        + ". Per round, cited by held-out items: "
        + "; ".join(
            f"round {rnd['index']} "
            + ", ".join(f"{card} {advanced_per_round[rnd['index']][card]}"
                        for card in cited_count)
            for rnd in rounds
        )
        + "."
    )
    lines.append("")

    lines.append("## Data notes and limits")
    lines.append("")
    notes = [
        f"Cited card ids: {len(cov_notes['cited_cards'])} distinct, all cards "
        "in `labels.csv` and all present in every deck file; no cited id is "
        "missing, and no full or partial item has an empty card list.",
        f"`needs` = 0: {len(cov_notes['zero_needs'])} item(s) "
        f"({', '.join(cov_notes['zero_needs'])}), each coverage none with "
        "0 points, so no division is made and they add nothing.",
        f"`covered` > `needs`: 0 rows; duplicate cited ids: 0 rows.",
        f"The examiner writes at most 3 card ids, so {len(cov_notes['short'])} "
        "full or partial items cite fewer cards than `covered` (e.g. "
        + ", ".join(
            f"{item_id} {level}, covered {covered} of {needs}, {count} ids"
            for item_id, level, covered, needs, count
            in cov_notes["short"][:3]
        )
        + "). Their probability is the product over the cited cards only, so "
        "it is larger than a product over all covered parts would be; the "
        "rules are followed as written and this is not corrected.",
        f"Only {count_word(len(advanced_cards))} cards are labelled advanced ("
        + ", ".join(f"`{card}`" for card in advanced_cards)
        + "), which is why run (c) and the no-floor deck (e) are reported.",
        f"Items with `needs_figure` = yes: {sum(1 for v in needs_figure.values() if v == 'yes')}, "
        "removed only in run (b).",
    ]
    for note in notes:
        lines.append(f"- {note}")
    lines.append("")
    if not plan_has_in_sample:
        lines.append(
            "The in-sample scoring was requested on 12/02/2026. As of this run "
            "`plan.md` does not yet hold that line; `src/06_score.py` reports it "
            "and does not edit the plan."
        )
        lines.append("")
    lines.append(
        "This is a simulated expected score, not real students; no claim is "
        "made about how people learn. Rounding: Δ to 3 decimals in this "
        "file, full precision in `results/scores.csv`."
    )
    lines.append("")

    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with OUT_CSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(columns)
        writer.writerows(table)
    print(f"Wrote {display_path(OUT_CSV)} ({len(table)} rows x "
          f"{len(columns)} columns)")

    OUT_MD.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {display_path(OUT_MD)} ({len(lines)} lines)")

    print(
        f"\nverdicts: R1 {'met' if r1_met else 'not met'}; "
        f"R2 {'met' if r2_met else 'not met'}; "
        f"R2.b {'met' if r2b_met else 'not met'}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
