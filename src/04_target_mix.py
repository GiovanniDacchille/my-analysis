#!/usr/bin/env python
"""Target mix per round: point shares per type x difficulty cell and per type.

Run from the repository root with:

    uv run python src/04_target_mix.py

Reads (never modified)
----------------------
config.json
    exam_ids, total_copies, copies_per_card_unweighted, memory_rates,
    flat_r, placebo_count, placebo_seeds.  Only exam_ids is used here; the
    other keys are checked so a broken config stops the pipeline at its
    first step rather than in 05 or 06.
data/derived/items.csv
    item_id, exam, points, ...: 303 part-level exam items.  Read with
    utf-8-sig because this file carries a BOM.
data/derived/labels.csv
    id, kind, type, difficulty, ...: the labeller's rows for 779 cards and
    303 exam items.

Writes
------
results/target_mix.csv
    One row per round x group, columns:
        round_index, held_out, building_exams, scope, type, difficulty,
        points, total_points, share
    scope = cell (type x difficulty, 8 rows per round) or type (4 rows per
    round, empty difficulty).  building_exams joins the 5 building exam
    ids with ";" in config.json order.  Rounds follow config.json's
    exam_ids order; in each round one exam is held out and the other 5
    build the mix.

Definitions
-----------
- Points are pooled over the 5 building exams: a group's share is the sum
  of all its points in those 5 exams divided by the sum of all points of
  those 5 exams.  This is not the mean of the 5 exams' own shares, so a
  50-point exam and a 129-point exam count by their points (plan.md,
  "Analysis design", fixed 12/01/2026).
- The grid is the full codebook grid: 4 types (recall, compute, code,
  other/unclear) x 2 difficulties (basic, advanced).  Zero rows are kept
  so the file has the same 12 rows per round whatever the data contain.
- No row is filtered out: all 303 items are used, including the items
  that need a figure (those are removed only in 06, extra run (b)).

Stops without writing the file if config.json or a data file is missing
or malformed, an id is duplicated, an exam has no items, an exam item has
no label, a label is outside codebook.md section 6, or a round's cell or
type shares do not sum to 1.

A self-test with hand-computed shares runs first on every execution.
No model calls and no randomness.
"""

from __future__ import annotations

import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "config.json"
ITEMS_PATH = ROOT / "data" / "derived" / "items.csv"
LABELS_PATH = ROOT / "data" / "derived" / "labels.csv"
OUT_CSV = ROOT / "results" / "target_mix.csv"

# codebook.md section 6, "Allowed labels"; the codebook is frozen at v1.
TYPES = ["recall", "compute", "code", "other/unclear"]
DIFFICULTIES = ["basic", "advanced"]
CELLS = [(t, d) for t in TYPES for d in DIFFICULTIES]

ITEMS_EXPECTED = 303
LABEL_ROWS_EXPECTED = 1082
KINDS = {"card", "exam_item"}
N_EXAMS = 6
SUMS_TOL = 1e-9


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


def read_config() -> dict:
    """Read config.json and check every key 04-06 rely on."""
    if not CONFIG_PATH.is_file():
        raise InputError([f"missing input: {display_path(CONFIG_PATH)}"])
    try:
        cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise InputError([f"config.json: not valid JSON: {exc}"]) from exc

    problems: list[str] = []
    exams = cfg.get("exam_ids")
    if not isinstance(exams, list) or not all(isinstance(e, str) and e for e in exams):
        problems.append("config.json: exam_ids must be a list of non-empty strings")
    elif len(exams) != N_EXAMS or len(set(exams)) != N_EXAMS:
        problems.append(
            f"config.json: exam_ids must hold {N_EXAMS} unique ids, "
            f"found {len(exams)} ({len(set(exams))} unique)"
        )

    total = cfg.get("total_copies")
    if not isinstance(total, int) or total <= 0:
        problems.append("config.json: total_copies must be a positive integer")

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
                or not all(isinstance(v, (int, float)) and 0 <= v <= 1 for v in pair)
            ):
                problems.append(
                    f"config.json: memory_rates.{name} must be two numbers in [0, 1]"
                )

    flat = cfg.get("flat_r")
    if not isinstance(flat, (int, float)) or not 0 <= flat <= 1:
        problems.append("config.json: flat_r must be a number in [0, 1]")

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


def read_items(exams: list[str]) -> list[dict[str, str]]:
    """Read items.csv, check ids, exams and points."""
    if not ITEMS_PATH.is_file():
        raise InputError([f"missing input: {display_path(ITEMS_PATH)}"])
    with ITEMS_PATH.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        header = list(reader.fieldnames or [])
        rows = list(reader)
    required = ["item_id", "exam", "points"]
    missing = [column for column in required if column not in header]
    if missing:
        raise InputError(
            [f"items.csv: missing column(s): {', '.join(missing)}"]
        )

    problems: list[str] = []
    if len(rows) != ITEMS_EXPECTED:
        problems.append(f"items.csv: {len(rows)} rows, expected {ITEMS_EXPECTED}")
    seen: set[str] = set()
    clean: list[dict[str, str]] = []
    counts: Counter[str] = Counter()
    points_by_exam: dict[str, float] = defaultdict(float)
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
        counts[exam] += 1
        points_by_exam[exam] += points
        clean.append(row)
    missing_exams = [exam for exam in exams if counts[exam] == 0]
    if missing_exams:
        problems.append(
            "items.csv: no items for exam(s): " + ", ".join(missing_exams)
        )
    if problems:
        raise InputError(problems)

    print(
        f"  items.csv: {len(rows)} rows read, {len(clean)} kept, "
        f"{len(rows) - len(clean)} dropped"
    )
    for exam in exams:
        print(
            f"    {exam:<5} {counts[exam]:>4} items  "
            f"{points_by_exam[exam]:>7.1f} points"
        )
    print(
        f"    total  {len(clean):>4} items  "
        f"{sum(points_by_exam.values()):>7.1f} points"
    )
    return clean


def read_labels() -> dict[str, dict[str, str]]:
    """Read labels.csv, check every row, and return id -> row."""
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
    by_id: dict[str, dict[str, str]] = {}
    for row in rows:
        row_id = (row.get("id") or "").strip()
        kind = (row.get("kind") or "").strip()
        label_type = (row.get("type") or "").strip()
        difficulty = (row.get("difficulty") or "").strip()
        if not row_id:
            problems.append("labels.csv: a row has an empty id")
            continue
        if row_id in by_id:
            problems.append(f"labels.csv: duplicate id: {row_id}")
            continue
        if kind not in KINDS:
            problems.append(f"labels.csv {row_id}: kind {kind!r} not allowed")
            continue
        if label_type not in TYPES:
            problems.append(
                f"labels.csv {row_id}: type {label_type!r} not in codebook.md"
            )
        if difficulty not in DIFFICULTIES:
            problems.append(
                f"labels.csv {row_id}: difficulty {difficulty!r} not in codebook.md"
            )
        by_id[row_id] = row
    if problems:
        raise InputError(problems)

    print(
        f"  labels.csv: {len(rows)} rows read, {len(by_id)} unique ids, "
        f"{len(rows) - len(by_id)} duplicate(s)"
    )
    return by_id


def pooled_shares(
    items: list[dict[str, str]],
    labels: dict[str, dict[str, str]],
    scope: str,
) -> tuple[dict[tuple[str, str], float], float]:
    """Return (points by group, total points) for one scope over these items.

    scope = "cell" groups by (type, difficulty), scope = "type" by
    (type, ""); every group of the full grid is present, zeros included.
    """
    grid = CELLS if scope == "cell" else [(t, "") for t in TYPES]
    points: dict[tuple[str, str], float] = {key: 0.0 for key in grid}
    for row in items:
        label = labels[row["item_id"].strip()]
        key = (
            (label["type"].strip(), label["difficulty"].strip())
            if scope == "cell"
            else (label["type"].strip(), "")
        )
        points[key] += float(row["points"])
    total = sum(points.values())
    return points, total


def shares_of(
    points: dict[tuple[str, str], float], total: float
) -> dict[tuple[str, str], float]:
    """Divide every group's points by the total; 0.0 when the total is 0."""
    if total <= 0:
        raise InputError(["items: the building total is 0, no shares can be made"])
    return {key: value / total for key, value in points.items()}


def self_test() -> None:
    """Two hand-computed pooling cases; stop the run if either is off."""
    checks: list[str] = []

    def expect(name: str, got: float, want: float) -> None:
        if abs(got - want) > 1e-12:
            raise SelfTestError(f"self-test {name}: got {got!r}, expected {want!r}")
        checks.append(name)

    # 1. one exam, three items: 2 + 1 points in recall/basic, 1 in
    #    compute/advanced -> cell shares 0.75 / 0.25; type shares the same.
    items = [
        {"item_id": "a", "points": "2"},
        {"item_id": "b", "points": "1"},
        {"item_id": "c", "points": "1"},
    ]
    labels = {
        "a": {"type": "recall", "difficulty": "basic"},
        "b": {"type": "recall", "difficulty": "basic"},
        "c": {"type": "compute", "difficulty": "advanced"},
    }
    points, total = pooled_shares(items, labels, "cell")
    expect("cell total", total, 4.0)
    expect("cell recall/basic", points[("recall", "basic")], 3.0)
    expect("cell compute/advanced", points[("compute", "advanced")], 1.0)
    expect("cell code/basic (empty)", points[("code", "basic")], 0.0)
    cell_shares = shares_of(points, total)
    expect("cell share recall/basic", cell_shares[("recall", "basic")], 0.75)
    expect("cell share compute/advanced",
           cell_shares[("compute", "advanced")], 0.25)
    expect("cell shares sum", sum(cell_shares.values()), 1.0)

    type_points, type_total = pooled_shares(items, labels, "type")
    type_shares = shares_of(type_points, type_total)
    expect("type share recall", type_shares[("recall", "")], 0.75)
    expect("type share other/unclear", type_shares[("other/unclear", "")], 0.0)

    # 2. pool, not mean: exam A has 1 point in recall/basic and 1 in
    #    code/basic; exam B has 6 points in code/basic.  Pooled shares are
    #    0.125 / 0.875; the mean of the two exams' shares would be different
    #    (0.25 / 0.75), so this case pins down the choice made in the plan.
    items = [
        {"item_id": "a1", "points": "1"},
        {"item_id": "a2", "points": "1"},
        {"item_id": "b1", "points": "6"},
    ]
    labels = {
        "a1": {"type": "recall", "difficulty": "basic"},
        "a2": {"type": "code", "difficulty": "basic"},
        "b1": {"type": "code", "difficulty": "basic"},
    }
    points, total = pooled_shares(items, labels, "cell")
    cell_shares = shares_of(points, total)
    expect("pooled recall/basic", cell_shares[("recall", "basic")], 0.125)
    expect("pooled code/basic", cell_shares[("code", "basic")], 0.875)

    print(f"self-test: {len(checks)} checks pass (pooling, shares sum to 1)")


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
        print(
            f"  config.json: {len(exams)} exams ({', '.join(exams)}), "
            f"{cfg['total_copies']} total copies, "
            f"{cfg['copies_per_card_unweighted']} per card unweighted, "
            f"{cfg['placebo_count']} placebo seeds"
        )
        items = read_items(exams)
        labels = read_labels()
    except InputError as exc:
        print(f"ERROR: {len(exc.messages)} problem(s); nothing written",
              file=sys.stderr)
        for problem in exc.messages:
            print(f"  - {problem}", file=sys.stderr)
        return 1

    # --- join items to labels, printing rows kept and dropped -------------
    problems: list[str] = []
    joined: list[dict[str, str]] = []
    missing_label: list[str] = []
    wrong_kind: list[str] = []
    for row in items:
        item_id = row["item_id"].strip()
        label = labels.get(item_id)
        if label is None:
            missing_label.append(item_id)
            continue
        if label["kind"].strip() != "exam_item":
            wrong_kind.append(item_id)
            continue
        joined.append(row)
    if missing_label:
        problems.append(
            f"labels.csv: {len(missing_label)} exam item(s) without a label: "
            + ", ".join(missing_label[:5])
        )
    if wrong_kind:
        problems.append(
            f"labels.csv: {len(wrong_kind)} item(s) labelled with another kind: "
            + ", ".join(wrong_kind[:5])
        )
    card_rows = sum(1 for row in labels.values() if row["kind"] == "card")
    if problems:
        print(f"ERROR: {len(problems)} problem(s); nothing written",
              file=sys.stderr)
        for problem in problems:
            print(f"  - {problem}", file=sys.stderr)
        return 1
    print(
        f"  join items x labels: {len(joined)} of {len(items)} items kept "
        f"(0 dropped), {len(items) - len(joined)} without a label; "
        f"{card_rows} card rows skipped by kind"
    )

    # --- per round: building exams, rows, shares -------------------------
    scores: dict[int, dict] = {}
    out_rows: list[list[str]] = []
    for index, held_out in enumerate(exams, start=1):
        building = [exam for exam in exams if exam != held_out]
        rows = [row for row in joined if row["exam"].strip() in building]
        dropped = len(joined) - len(rows)
        print(
            f"  round {index}/{len(exams)}: held out {held_out}; building "
            + ", ".join(building)
        )
        print(
            f"    items: {len(rows)} kept of {len(joined)}, {dropped} dropped "
            f"(held-out exam), 0 other drops"
        )
        if not rows:
            print(f"ERROR: round {index} has no items; nothing written",
                  file=sys.stderr)
            return 1

        for scope in ("cell", "type"):
            points, total = pooled_shares(rows, labels, scope)
            share = shares_of(points, total)
            if abs(sum(share.values()) - 1.0) > SUMS_TOL:
                print(
                    f"ERROR: round {index} scope {scope}: shares sum to "
                    f"{sum(share.values())!r}, not 1; nothing written",
                    file=sys.stderr,
                )
                return 1
            if scope == "cell":
                print(f"    cells (points pooled over the 5 building exams)")
                print(f"      {'type':<13} {'difficulty':<10} {'points':>8} {'share':>10}")
                for key in CELLS:
                    print(
                        f"      {key[0]:<13} {key[1]:<10} "
                        f"{points[key]:>8.1f} {share[key]:>10.6f}"
                    )
                print(
                    f"      {'total':<24} {total:>8.1f} {1.0:>10.6f}"
                )
            else:
                print(f"    types (same rule, cells = type only)")
                print(f"      {'type':<13} {'points':>8} {'share':>10}")
                for key in [t for t in TYPES]:
                    print(
                        f"      {key:<13} {points[(key, '')]:>8.1f} "
                        f"{share[(key, '')]:>10.6f}"
                    )
                print(f"      {'total':<13} {total:>8.1f} {1.0:>10.6f}")
            scores[(index, scope)] = {
                "held_out": held_out,
                "building": building,
                "points": points,
                "total": total,
                "share": share,
            }
            for key in (CELLS if scope == "cell" else [(t, "") for t in TYPES]):
                out_rows.append(
                    [
                        str(index),
                        held_out,
                        ";".join(building),
                        scope,
                        key[0],
                        key[1],
                        f"{points[key]:.1f}",
                        f"{total:.1f}",
                        f"{share[key]:.10f}",
                    ]
                )

    # --- write ------------------------------------------------------------
    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    header = [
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
    with OUT_CSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(header)
        writer.writerows(out_rows)

    # --- checks after writing --------------------------------------------
    cell_rows = sum(1 for row in out_rows if row[3] == "cell")
    type_rows = sum(1 for row in out_rows if row[3] == "type")
    print(
        f"  rows written: {len(out_rows)} = {len(exams)} rounds x "
        f"({cell_rows // len(exams)} cells + {type_rows // len(exams)} types)"
    )
    print(f"Wrote {display_path(OUT_CSV)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
