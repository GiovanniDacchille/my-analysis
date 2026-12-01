#!/usr/bin/env python
"""Decks per round: unweighted, weighted, type-only weighted, no-floor and placebos.

Run from the repository root with:

    uv run python src/04_target_mix.py      # writes results/target_mix.csv
    uv run python src/05_decks.py

Reads (never modified)
----------------------
config.json
    exam_ids, total_copies, copies_per_card_unweighted, memory_rates,
    flat_r, placebo_count, placebo_seeds.
results/target_mix.csv
    Made by src/04_target_mix.py: the pool of the 5 building exams' point
    shares, per round, scope=cell (8 cells) and scope=type (4 types).
data/derived/labels.csv
    id, kind, type, difficulty, ...: the labeller's rows; only kind=card
    is used here.

Writes
------
results/decks/round_<exam>.csv
    One row per card (779), columns:
        card_id, cell, unweighted, weighted, weighted_type, weighted_nofloor,
        placebo_1001 ... placebo_1100
    cell is "type/difficulty".  Rows are sorted by card_id.  Every deck
    column is an integer copy count.

Decks (per round; plan.md, "Analysis design", fixed 12/01/2026, plus the
12/02/2026 1-copy floor change)
---------------------------------------------------------------------
All decks total 1,558 copies = 2 x 779.
- unweighted: 2 copies of every card.
- weighted: every card first gets 1 copy (779); the other 779 copies are
  shared out by cell: copies per cell = target share x 779, largest
  remainder to whole numbers, then split equally over the cards of that
  cell.  A cell with target share > 0 but no cards gives its share of the
  extra pool to the other cells in proportion to their shares; cards in a
  cell with target share 0 get no extra copies.
- weighted_type: the same rule with cells = type only (extra run d).
- weighted_nofloor: the 05 rule as first written, kept as extra run (e):
  no floor, copies per cell = target share x 1,558, same cell split.
- placebo_<seed>: 100 decks, seeds 1001-1100; shares drawn from
  Dirichlet(1,...,1) over the cells that have cards, one random.Random
  stream per seed, same allocation rule as weighted.

Allocation details
------------------
- Cell level: quota = share / (sum of the contributing shares) * pool;
  floors, then the remaining copies go to the largest fractional parts.
  Cells with share 0, and cells without cards, do not contribute; this is
  how an empty cell's copies are passed on.
- Card level: inside a cell every card has the same quota, so every
  remainder is tied.  Ties are broken by giving the extras to cards at
  evenly spaced positions in card_id order (plan.md, 12/02/2026), not to
  the first cards alphabetically, which would favour the early lectures.
- Only the standard library is used, and only random.Random for the
  placebos; no numpy.

Stops without writing any file if config.json, labels.csv or
target_mix.csv is missing or inconsistent, a label is outside
codebook.md section 6, the share sums are not 1, a card is missing, or
any deck does not total 1,558.

A self-test with hand-computed allocations runs first on every execution.
"""

from __future__ import annotations

import csv
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "config.json"
MIX_PATH = ROOT / "results" / "target_mix.csv"
LABELS_PATH = ROOT / "data" / "derived" / "labels.csv"
OUT_DIR = ROOT / "results" / "decks"

# codebook.md section 6, "Allowed labels"; the codebook is frozen at v1.
TYPES = ["recall", "compute", "code", "other/unclear"]
DIFFICULTIES = ["basic", "advanced"]
CELLS = [(t, d) for t in TYPES for d in DIFFICULTIES]

FLOOR_COPIES = 1  # the 12/02/2026 change: one copy to every card first
CARDS_EXPECTED = 779
LABEL_ROWS_EXPECTED = 1082
EXAMS_EXPECTED = 6
SUMS_TOL = 1e-6

NAMED_DECKS = ["unweighted", "weighted", "weighted_type", "weighted_nofloor"]
CELL_ABBR = {
    ("recall", "basic"): "r/b",
    ("recall", "advanced"): "r/a",
    ("compute", "basic"): "c/b",
    ("compute", "advanced"): "c/a",
    ("code", "basic"): "k/b",
    ("code", "advanced"): "k/a",
    ("other/unclear", "basic"): "o/b",
    ("other/unclear", "advanced"): "o/a",
}


class InputError(Exception):
    """One or more problems with the inputs; nothing may be written."""

    def __init__(self, messages: list[str]) -> None:
        super().__init__("; ".join(messages))
        self.messages = messages


class SelfTestError(Exception):
    """A hand-computed example no longer matches the implementation."""


def display_path(path: Path) -> str:
    """Show a repo-relative path when possible, else the absolute path."""
    try:
        return path.relative_to(ROOT).as_posix()
    except ValueError:
        return str(path)


def cell_name(cell: tuple[str, str]) -> str:
    return f"{cell[0]}/{cell[1]}"


def read_config() -> dict:
    """Read config.json and check every key 05 and 06 rely on."""
    if not CONFIG_PATH.is_file():
        raise InputError([f"missing input: {display_path(CONFIG_PATH)}"])
    try:
        cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise InputError([f"config.json: not valid JSON: {exc}"]) from exc

    problems: list[str] = []
    exams = cfg.get("exam_ids")
    if (
        not isinstance(exams, list)
        or len(exams) != EXAMS_EXPECTED
        or not all(isinstance(e, str) and e for e in exams)
        or len(set(exams)) != len(exams)
    ):
        problems.append(
            f"config.json: exam_ids must be {EXAMS_EXPECTED} unique "
            "non-empty strings"
        )
    total = cfg.get("total_copies")
    if not isinstance(total, int) or total <= 0:
        problems.append("config.json: total_copies must be a positive integer")
    per_card = cfg.get("copies_per_card_unweighted")
    if not isinstance(per_card, int) or per_card <= 0:
        problems.append(
            "config.json: copies_per_card_unweighted must be a positive integer"
        )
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
    rates = cfg.get("memory_rates")
    if not isinstance(rates, dict) or set(rates) != {"base", "high", "low"}:
        problems.append("config.json: memory_rates must hold base, high and low")
    if not isinstance(cfg.get("flat_r"), (int, float)):
        problems.append("config.json: flat_r must be a number")

    if problems:
        raise InputError(problems)
    return cfg


def read_cards() -> tuple[list[str], dict[str, tuple[str, str]]]:
    """Read labels.csv, keep kind=card, and return (sorted ids, cell by id)."""
    if not LABELS_PATH.is_file():
        raise InputError([f"missing input: {display_path(LABELS_PATH)}"])
    with LABELS_PATH.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        header = list(reader.fieldnames or [])
        rows = list(reader)
    required = ["id", "kind", "type", "difficulty"]
    missing = [column for column in required if column not in header]
    if missing:
        raise InputError(
            [f"labels.csv: missing column(s): {', '.join(missing)}"]
        )

    problems: list[str] = []
    if len(rows) != LABEL_ROWS_EXPECTED:
        problems.append(
            f"labels.csv: {len(rows)} rows, expected {LABEL_ROWS_EXPECTED}"
        )
    cell_by_card: dict[str, tuple[str, str]] = {}
    seen: set[str] = set()
    skipped = 0
    for row in rows:
        row_id = (row.get("id") or "").strip()
        kind = (row.get("kind") or "").strip()
        label_type = (row.get("type") or "").strip()
        difficulty = (row.get("difficulty") or "").strip()
        if not row_id:
            problems.append("labels.csv: a row has an empty id")
            continue
        if row_id in seen:
            problems.append(f"labels.csv: duplicate id: {row_id}")
            continue
        seen.add(row_id)
        if label_type not in TYPES:
            problems.append(
                f"labels.csv {row_id}: type {label_type!r} not in codebook.md"
            )
        if difficulty not in DIFFICULTIES:
            problems.append(
                f"labels.csv {row_id}: difficulty {difficulty!r} not in codebook.md"
            )
        if kind == "card":
            cell_by_card[row_id] = (label_type, difficulty)
        elif kind == "exam_item":
            skipped += 1
        else:
            problems.append(f"labels.csv {row_id}: kind {kind!r} not allowed")
    if problems:
        raise InputError(problems)
    if len(cell_by_card) != CARDS_EXPECTED:
        raise InputError(
            [
                f"labels.csv: {len(cell_by_card)} cards, expected "
                f"{CARDS_EXPECTED}"
            ]
        )
    cards = sorted(cell_by_card)
    print(
        f"  labels.csv: {len(rows)} rows read, {len(cards)} cards kept, "
        f"{skipped} exam items skipped by kind"
    )
    return cards, cell_by_card


def load_mix(exams: list[str]) -> dict[str, dict[str, dict[tuple[str, str], float]]]:
    """Read target_mix.csv into mix[held_out][scope][key] = share, checked."""
    if not MIX_PATH.is_file():
        raise InputError(
            [
                f"missing input: {display_path(MIX_PATH)} "
                "(run src/04_target_mix.py first)"
            ]
        )
    required = [
        "round_index",
        "held_out",
        "building_exams",
        "scope",
        "type",
        "difficulty",
        "points",
        "total_points",
        "share",
    ]
    with MIX_PATH.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        header = list(reader.fieldnames or [])
        rows = list(reader)
    missing = [column for column in required if column not in header]
    if missing:
        raise InputError(
            [f"target_mix.csv: missing column(s): {', '.join(missing)}"]
        )

    problems: list[str] = []
    mix: dict[str, dict[str, dict[tuple[str, str], float]]] = {}
    round_of: dict[str, int] = {}
    building_of: dict[str, str] = {}
    for row in rows:
        held_out = (row.get("held_out") or "").strip()
        scope = (row.get("scope") or "").strip()
        label_type = (row.get("type") or "").strip()
        difficulty = (row.get("difficulty") or "").strip()
        if held_out not in exams:
            problems.append(
                f"target_mix.csv: held_out {held_out!r} not in config.json"
            )
            continue
        if scope == "cell":
            key = (label_type, difficulty)
            if key not in CELLS:
                problems.append(
                    f"target_mix.csv: cell {cell_name(key)} not in the grid"
                )
                continue
        elif scope == "type":
            if label_type not in TYPES or difficulty:
                problems.append(
                    f"target_mix.csv: bad type row {label_type!r}/{difficulty!r}"
                )
                continue
            key = (label_type, "")
        else:
            problems.append(f"target_mix.csv: scope {scope!r} not allowed")
            continue
        try:
            share = float((row.get("share") or "").strip())
            total_points = float((row.get("total_points") or "").strip())
            points = float((row.get("points") or "").strip())
            round_index = int((row.get("round_index") or "").strip())
        except ValueError:
            problems.append(f"target_mix.csv: non-numeric value in {held_out}")
            continue
        if not 0.0 <= share <= 1.0:
            problems.append(
                f"target_mix.csv {held_out} {scope} {key}: share {share!r}"
            )
        if total_points <= 0 or points < 0:
            problems.append(
                f"target_mix.csv {held_out}: points {points}, total {total_points}"
            )
        mix.setdefault(held_out, {"cell": {}, "type": {}})[scope][key] = share
        round_of[held_out] = round_index
        building_of[held_out] = (row.get("building_exams") or "").strip()

    if problems:
        raise InputError(problems)

    if sorted(mix) != sorted(exams):
        raise InputError(
            [
                "target_mix.csv: rounds "
                + ", ".join(sorted(mix))
                + " do not match config.json exam_ids"
            ]
        )
    for held_out in exams:
        expected_round = exams.index(held_out) + 1
        if round_of.get(held_out) != expected_round:
            raise InputError(
                [
                    f"target_mix.csv: {held_out} has round_index "
                    f"{round_of.get(held_out)}, expected {expected_round}"
                ]
            )
        expected_building = ";".join(e for e in exams if e != held_out)
        if building_of.get(held_out) != expected_building:
            raise InputError(
                [
                    f"target_mix.csv: {held_out} building_exams "
                    f"{building_of.get(held_out)!r}, expected "
                    f"{expected_building!r}"
                ]
            )
        for scope, grid in (
            ("cell", CELLS),
            ("type", [(t, "") for t in TYPES]),
        ):
            group = mix[held_out][scope]
            if set(group) != set(grid):
                raise InputError(
                    [
                        f"target_mix.csv: {held_out} scope {scope} has "
                        f"{len(group)} groups, expected {len(grid)}"
                    ]
                )
            sum_shares = sum(group.values())
            if abs(sum_shares - 1.0) > SUMS_TOL:
                raise InputError(
                    [
                        f"target_mix.csv: {held_out} scope {scope} shares sum "
                        f"to {sum_shares!r}, not 1"
                    ]
                )

    print(
        f"  target_mix.csv: {len(rows)} rows read, {len(mix)} rounds kept "
        f"({len(CELLS)} cells + {len(TYPES)} types each), 0 dropped"
    )
    return mix


def largest_remainder(weights: list[float], total: int) -> list[int]:
    """Split `total` whole copies over the weights by largest remainder.

    quota_i = w_i / sum(w) * total; each gets its floor, then the copies
    still left go to the largest fractional parts.  Exact ties are broken
    by position, so the result only depends on the input order.
    """
    n = len(weights)
    if n == 0:
        raise ValueError("largest_remainder needs at least one weight")
    weight_sum = sum(weights)
    if weight_sum <= 0:
        raise ValueError("largest_remainder needs a positive weight sum")
    quota = [w / weight_sum * total for w in weights]
    base = [int(q) for q in quota]
    remaining = total - sum(base)
    if not 0 <= remaining <= n:
        raise ValueError(
            f"largest_remainder: {remaining} copies left for {n} weights"
        )
    order = sorted(range(n), key=lambda i: (-(quota[i] - base[i]), i))
    for index in order[:remaining]:
        base[index] += 1
    return base


def split_even(total: int, n: int) -> list[int]:
    """Split `total` equal quotas over n cards, extras at evenly spaced spots.

    Every card gets total // n.  The total % n extras go to cards at
    positions floor(j * n / r), j = 0..r-1, in the cell's card_id order:
    the tie-break fixed in plan.md on 12/02/2026.
    """
    if n <= 0:
        raise ValueError("split_even needs at least one card")
    base, extra = divmod(total, n)
    out = [base] * n
    for j in range(extra):
        out[(j * n) // extra] += 1
    return out


def allocate(
    shares: dict[tuple[str, str], float],
    cards_by_cell: dict[tuple[str, str], list[str]],
    cell_order: list[tuple[str, str]],
    extra_total: int,
    floor_each: int,
) -> tuple[dict[str, int], dict[tuple[str, str], int]]:
    """Build one deck: a floor copy per card plus extras shared out by cell."""
    n_cards = sum(len(cards) for cards in cards_by_cell.values())
    contributing = [
        cell
        for cell in cell_order
        if shares.get(cell, 0.0) > 0.0 and cards_by_cell.get(cell)
    ]
    extras_by_cell: dict[tuple[str, str], int] = {cell: 0 for cell in cell_order}
    if extra_total:
        if not contributing:
            raise ValueError("no cell with cards has a positive share")
        weights = [shares[cell] for cell in contributing]
        for cell, extra in zip(contributing, largest_remainder(weights, extra_total)):
            extras_by_cell[cell] = extra

    deck: dict[str, int] = {}
    for cell in cell_order:
        cards = cards_by_cell.get(cell, [])
        if not cards:
            continue
        for card, extra in zip(cards, split_even(extras_by_cell[cell], len(cards))):
            deck[card] = floor_each + extra
    if len(deck) != n_cards:
        raise ValueError(f"deck holds {len(deck)} cards, expected {n_cards}")
    expected = floor_each * n_cards + extra_total
    if sum(deck.values()) != expected:
        raise ValueError(
            f"deck totals {sum(deck.values())}, expected {expected}"
        )
    return deck, extras_by_cell


def dirichlet(seed: int, cells: list[tuple[str, str]]) -> dict[tuple[str, str], float]:
    """Dirichlet(1,...,1) shares over `cells`, one random.Random(seed) stream."""
    rng = random.Random(seed)
    draws = [rng.gammavariate(1.0, 1.0) for _ in cells]
    draw_sum = sum(draws)
    return {cell: draw / draw_sum for cell, draw in zip(cells, draws)}


def self_test() -> None:
    """Hand-computed allocations; stop the run if any number is off."""
    checks: list[str] = []

    def expect(name: str, got, want) -> None:
        if got != want:
            raise SelfTestError(f"self-test {name}: got {got!r}, expected {want!r}")
        checks.append(name)

    def expect_close(name: str, got: float, want: float) -> None:
        if abs(got - want) > 1e-12:
            raise SelfTestError(f"self-test {name}: got {got!r}, expected {want!r}")
        checks.append(name)

    # 1. largest remainder, hand-computed
    expect("lr 5/3/2 of 10", largest_remainder([0.5, 0.3, 0.2], 10), [5, 3, 2])
    expect("lr thirds of 10", largest_remainder([1 / 3] * 3, 10), [4, 3, 3])
    expect(
        "lr code/advanced passed on",
        largest_remainder([0.5, 0.3, 0.2], 10),
        [5, 3, 2],
    )

    # 2. even split
    expect("split 0 of 4", split_even(0, 4), [0, 0, 0, 0])
    expect("split 4 of 3", split_even(4, 3), [2, 1, 1])
    expect("split 5 of 3", split_even(5, 3), [2, 2, 1])
    many = split_even(259, 709)
    expect("split 259 of 709 sum", sum(many), 259)
    expect("split 259 of 709 ones", many.count(1), 259)
    expect("split 259 of 709 spread to the end", many[706:], [1, 0, 0])

    # 3. a cell with share but no cards passes its copies on
    deck, by_cell = allocate(
        {("a", "basic"): 0.5, ("b", "basic"): 0.3, ("c", "basic"): 0.2},
        {("a", "basic"): ["a1", "a2"], ("c", "basic"): ["c1"]},
        [("a", "basic"), ("b", "basic"), ("c", "basic")],
        extra_total=10,
        floor_each=0,
    )
    expect("redistributed total", sum(deck.values()), 10)
    expect("empty cell gets nothing", by_cell[("b", "basic")], 0)
    expect("cell a copies", deck["a1"] + deck["a2"], 7)
    expect("cell c copies", deck["c1"], 3)

    # 4. the 1-copy floor: 3 cards, floor 1, 2 extras, shares 0.5/0.5
    deck, _ = allocate(
        {("a", "basic"): 0.5, ("b", "basic"): 0.5},
        {("a", "basic"): ["x1", "x2"], ("b", "basic"): ["y1"]},
        [("a", "basic"), ("b", "basic")],
        extra_total=2,
        floor_each=1,
    )
    expect("floor deck total", sum(deck.values()), 5)
    expect("floor never 0", min(deck.values()), 1)
    expect("floor + extra", sorted(deck.values()), [1, 2, 2])

    # 5. no floor: same cells, no floor copy at all
    deck, _ = allocate(
        {("a", "basic"): 1.0},
        {("a", "basic"): ["x1", "x2", "x3"]},
        [("a", "basic")],
        extra_total=4,
        floor_each=0,
    )
    expect("nofloor total", sum(deck.values()), 4)
    expect("nofloor split", sorted(deck.values()), [1, 1, 2])

    # 6. Dirichlet: reproducible per seed, positive, sums to 1
    cells = list(CELLS)
    first = dirichlet(1001, cells)
    again = dirichlet(1001, cells)
    other = dirichlet(1002, cells)
    expect("dirichlet same seed", [first[c] for c in cells], [again[c] for c in cells])
    expect("dirichlet sums to 1", round(sum(first.values()), 12), 1.0)
    expect("dirichlet positive", min(first.values()) > 0, True)
    expect("dirichlet seeds differ", first != other, True)
    expect("dirichlet cell count", len(first), len(cells))

    print(
        f"self-test: {len(checks)} checks pass (largest remainder, even split, "
        "empty-cell pass-on, 1-copy floor, no-floor, Dirichlet)"
    )


def deck_cell_totals(
    deck: dict[str, int], cell_by_card: dict[str, tuple[str, str]]
) -> dict[tuple[str, str], int]:
    totals: dict[tuple[str, str], int] = {cell: 0 for cell in CELLS}
    for card, copies in deck.items():
        totals[cell_by_card[card]] += copies
    return totals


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
        total_copies: int = int(cfg["total_copies"])
        per_card: int = int(cfg["copies_per_card_unweighted"])
        seeds: list[int] = list(cfg["placebo_seeds"])
        print(
            f"  config.json: {len(exams)} exams ({', '.join(exams)}), "
            f"{total_copies} total copies, {per_card} per card unweighted, "
            f"{len(seeds)} placebo seeds {seeds[0]}-{seeds[-1]}"
        )
        cards, cell_by_card = read_cards()
        mix = load_mix(exams)
    except InputError as exc:
        print(f"ERROR: {len(exc.messages)} problem(s); nothing written",
              file=sys.stderr)
        for problem in exc.messages:
            print(f"  - {problem}", file=sys.stderr)
        return 1

    # --- checks that need both files -------------------------------------
    problems: list[str] = []
    if total_copies != per_card * len(cards):
        problems.append(
            f"config.json: total_copies {total_copies} != "
            f"copies_per_card_unweighted {per_card} x {len(cards)} cards"
        )
    if FLOOR_COPIES * len(cards) > total_copies:
        problems.append(
            f"the 1-copy floor ({FLOOR_COPIES} x {len(cards)} cards) exceeds "
            f"total_copies {total_copies}"
        )
    cards_by_cell: dict[tuple[str, str], list[str]] = {}
    for cell in CELLS:
        cards_by_cell[cell] = [card for card in cards if cell_by_card[card] == cell]
    cards_by_type: dict[tuple[str, str], list[str]] = {}
    for label_type in TYPES:
        cards_by_type[(label_type, "")] = [
            card for card in cards if cell_by_card[card][0] == label_type
        ]
    empty_cells = [
        cell for cell in CELLS if cards_by_cell[cell] == []
    ]
    contributing_cells = [cell for cell in CELLS if cards_by_cell[cell]]
    print(
        "  cells: "
        + ", ".join(
            f"{cell_name(cell)} {len(cards_by_cell[cell])}"
            for cell in CELLS
        )
    )
    print(
        f"  cells with cards: {len(contributing_cells)}; "
        f"empty cell(s): "
        + (", ".join(CELL_ABBR[cell] for cell in empty_cells) or "none")
    )

    # --- decks -------------------------------------------------------------
    extra_total = total_copies - FLOOR_COPIES * len(cards)
    deck_names = NAMED_DECKS + [f"placebo_{seed}" for seed in seeds]
    floor_decks = [name for name in deck_names if name != "weighted_nofloor"]
    results: dict[str, dict[str, dict[str, int]]] = {}
    extras_log: dict[str, dict[str, dict[tuple[str, str], int]]] = {}
    for held_out in exams:
        shares_cell = mix[held_out]["cell"]
        shares_type = mix[held_out]["type"]

        unweighted = {card: per_card for card in cards}
        weighted, extras_cell = allocate(
            shares_cell, cards_by_cell, CELLS, extra_total, FLOOR_COPIES
        )
        weighted_type, extras_type = allocate(
            shares_type, cards_by_type, [(t, "") for t in TYPES],
            extra_total, FLOOR_COPIES,
        )
        nofloor, extras_nofloor = allocate(
            shares_cell, cards_by_cell, CELLS, total_copies, 0
        )
        decks: dict[str, dict[str, int]] = {
            "unweighted": unweighted,
            "weighted": weighted,
            "weighted_type": weighted_type,
            "weighted_nofloor": nofloor,
        }
        extras_by_deck: dict[str, dict[tuple[str, str], int]] = {
            "weighted": extras_cell,
            "weighted_type": extras_type,
            "weighted_nofloor": extras_nofloor,
        }
        for seed in seeds:
            placebo_shares = dirichlet(
                seed, [cell for cell in CELLS if cards_by_cell[cell]]
            )
            deck, extras = allocate(
                placebo_shares, cards_by_cell, CELLS, extra_total, FLOOR_COPIES
            )
            decks[f"placebo_{seed}"] = deck
            extras_by_deck[f"placebo_{seed}"] = extras

        # every deck must hold exactly total_copies
        for name in deck_names:
            deck = decks[name]
            if len(deck) != len(cards):
                problems.append(f"{held_out} {name}: {len(deck)} cards")
            if set(deck) != set(cards):
                problems.append(f"{held_out} {name}: card set differs")
            if any(not isinstance(copies, int) or copies < 0
                   for copies in deck.values()):
                problems.append(f"{held_out} {name}: bad copy count")
            if sum(deck.values()) != total_copies:
                problems.append(
                    f"{held_out} {name}: {sum(deck.values())} copies, "
                    f"expected {total_copies}"
                )
            if name in floor_decks and min(deck.values()) < FLOOR_COPIES:
                problems.append(
                    f"{held_out} {name}: a card has fewer than "
                    f"{FLOOR_COPIES} copy"
                )
        if problems:
            print(f"ERROR: {len(problems)} problem(s); nothing written",
                  file=sys.stderr)
            for problem in problems:
                print(f"  - {problem}", file=sys.stderr)
            return 1
        results[held_out] = decks
        extras_log[held_out] = extras_by_deck

    print(f"  decks: {len(deck_names)} per round x {len(exams)} rounds = "
          f"{len(deck_names) * len(exams)} decks, all checked at "
          f"{total_copies} copies")

    # --- print the per-round table ---------------------------------------
    print(
        "\nlegend: r=recall c=compute k=code o=other/unclear; "
        "b=basic a=advanced; zero = cards with 0 copies"
    )
    for held_out in exams:
        building = [exam for exam in exams if exam != held_out]
        round_index = exams.index(held_out) + 1
        print(
            f"\nround {round_index}/{len(exams)}  held out {held_out}  "
            f"building: {', '.join(building)}"
        )
        empty = [
            cell for cell in CELLS
            if cards_by_cell[cell] == []
            and mix[held_out]["cell"].get(cell, 0.0) > 0
        ]
        for cell in empty:
            share = mix[held_out]["cell"][cell]
            print(
                f"  empty cell {cell_name(cell)}: share {share:.4f} -> "
                f"{share * extra_total:.1f} of the {extra_total} extra copies "
                f"and {share * total_copies:.1f} of the {total_copies} "
                "no-floor copies passed to the other cells"
            )
        header = "  deck            " + "".join(
            f"{CELL_ABBR[cell]:>6}" for cell in CELLS
        ) + f"{'total':>7}{'zero':>6}"
        print(header)
        for name in deck_names:
            deck = results[held_out][name]
            totals = deck_cell_totals(deck, cell_by_card)
            zeros = sum(1 for copies in deck.values() if copies == 0)
            print(
                f"  {name:<15}"
                + "".join(f"{totals[cell]:>6}" for cell in CELLS)
                + f"{sum(deck.values()):>7}{zeros:>6}"
            )
        floor_min = min(
            min(results[held_out][name].values()) for name in floor_decks
        )
        print(
            f"  checks: {len(deck_names)} decks, each "
            f"{sum(results[held_out]['unweighted'].values())} copies; "
            f"floor decks min {floor_min} copy; nofloor 0-copy cards "
            f"{sum(1 for c in results[held_out]['weighted_nofloor'].values() if c == 0)}"
        )

    # --- write one file per round ----------------------------------------
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    header = ["card_id", "cell"] + deck_names
    for held_out in exams:
        path = OUT_DIR / f"round_{held_out}.csv"
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(header)
            decks = results[held_out]
            for card in cards:
                writer.writerow(
                    [card, cell_name(cell_by_card[card])]
                    + [decks[name][card] for name in deck_names]
                )
        print(f"Wrote {display_path(path)} ({len(cards)} rows x {len(header)} columns)")

    print(
        f"\nsummary: {len(exams)} files, {len(deck_names)} decks each, "
        f"{len(cards)} cards per deck, {total_copies} copies per deck"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
