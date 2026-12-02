#!/usr/bin/env python
"""R4: coverage agreement, the examiner's levels vs my blind judgements.

Run from the repository root with:

    uv run python src/07b_coverage_agreement.py
    uv run python src/07b_coverage_agreement.py --if-available

--if-available prints SKIP and exits 0 when the hand coverage file is missing.

Reads (never modified)
----------------------
derived/coverage.csv
    item_id, coverage, needs, covered, card_ids, evidence, batch, evidence_ok:
    the examiner's merged coverage for all exam items, made by
    src/03i_validate_coverage.py.
hand/hand_coverage_items_me.csv
    item_id, question, answer, coverage, card_ids, comment: my blind
    coverage judgements, made before any examiner run (plan.md, row 03h and
    "Examiner"), with the rules of coverage.md v1.

Writes
------
results/coverage_agreement.csv
    One row per item, sorted by item_id: item_id, my_level, examiner_level,
    agree, my_card_ids, examiner_card_ids, jaccard, needs, covered, evidence,
    evidence_ok, batch.
results/coverage_agreement.md
    The R4 numbers and verdict, the level counts of both sides, the 3x3
    confusion matrix, the card_ids Jaccard overlap on the items both call
    full or partial, every disagreement with the examiner's needs, covered
    and evidence, and what the file does not tell you.

Definitions
-----------
- Exact level agreement: my level and the examiner's level are the same
  string, counted over all hand-judged items.
- Cohen's kappa = (po - pe) / (1 - pe), nominal, unweighted.  pe is the sum,
  over the three levels, of (my share of the level) * (the examiner's share
  of the level).  If 1 - pe is 0, there is no kappa: it is recorded as 0.0
  and marked undefined, so the verdict is NOT PASS.
- 95% bootstrap interval: resample the hand-judged items with replacement
  the configured number of times and take the 2.5th and 97.5th percentiles
  of the resampled kappa (linear interpolation between ranks).  One
  random.Random seeded from config.json for the whole run.
  A resample in which both sides use a single class has no kappa; it is
  recorded as 0.0 and counted in the undefined replicates.
- card_ids overlap: Jaccard = |both| / |either| of the two cited card id sets.
  Reported, not graded, and only on the items where both levels are full or
  partial.  If both sets are empty the Jaccard is undefined and left blank.

R4 verdict (plan.md, "Examiner", R4, fixed 12/01/2026)
-----------------------------------------------------
    PASS      enough items with the same level AND kappa >= 0.5
    NOT PASS  otherwise
When R4 is not passed, plan.md says coverage is still used but the headline
is also recomputed with "partial" counted as "none"; that recomputation
belongs to the 04-06 design and is not computed here.

Stops without writing either file if coverage.csv is missing, does not
match items.csv or has 8 columns, an item_id is empty or duplicated, a
coverage level is missing or outside full/partial/none, the hand file does
not match its configured size or has a duplicate id, a hand level is
outside the three, or a hand item is missing from coverage.csv.

A self-test with hand-computed values runs first on every execution; the run
stops if any check fails.

No model calls and no randomness outside the fixed seed, so the same inputs
give the same two files.
"""

from __future__ import annotations

import csv
import json
import math
import random
import sys
from pathlib import Path

from course_paths import ROOT, course_root, load_config
COURSE_NAME, COURSE_ROOT = course_root()
DATA_DIR = COURSE_ROOT / "derived"
HAND_DIR = COURSE_ROOT / "hand"
COVERAGE_PATH = DATA_DIR / "coverage.csv"
HAND_PATH = HAND_DIR / "hand_coverage_items_me.csv"
OUT_CSV = COURSE_ROOT / "results" / "coverage_agreement.csv"
OUT_MD = COURSE_ROOT / "results" / "coverage_agreement.md"

COVERAGE_COLUMNS = [
    "item_id",
    "coverage",
    "needs",
    "covered",
    "card_ids",
    "evidence",
    "batch",
    "evidence_ok",
]
HAND_COLUMNS = ["item_id", "coverage", "card_ids"]
LEVELS = ["full", "partial", "none"]
CITED_LEVELS = ("full", "partial")

CONFIG = load_config(COURSE_ROOT)
ITEMS_PATH = DATA_DIR / "items.csv"

HAND_ROWS_EXPECTED = CONFIG["samples"]["coverage"]
BOOT_REPS = CONFIG["bootstrap_reps"]
BOOT_SEED = CONFIG["seeds"]["bootstrap_coverage"]  # plan.md, "R4 details"
R4_MIN_AGREE = math.ceil(0.7 * HAND_ROWS_EXPECTED)
R4_MIN_KAPPA = 0.5


def _count_items() -> int:
    """Number of exam items in items.csv, the source of truth."""
    if not ITEMS_PATH.is_file():
        raise RuntimeError(f"missing input: {ITEMS_PATH}")
    with ITEMS_PATH.open("r", encoding="utf-8-sig", newline="") as handle:
        return sum(1 for _ in csv.DictReader(handle))


COVERAGE_ROWS_EXPECTED = _count_items()

CSV_COLUMNS = [
    "item_id",
    "my_level",
    "examiner_level",
    "agree",
    "my_card_ids",
    "examiner_card_ids",
    "jaccard",
    "needs",
    "covered",
    "evidence",
    "evidence_ok",
    "batch",
]


class InputError(Exception):
    """One or more problems with the input files; nothing may be compared."""

    def __init__(self, messages: list[str]) -> None:
        super().__init__("; ".join(messages))
        self.messages = messages


class SelfTestError(Exception):
    """The hand-computed example no longer matches the implementation."""


def display_path(path: Path) -> str:
    """Show a repo-relative path when possible, else the absolute path."""
    for base in (COURSE_ROOT, ROOT):
        try:
            return path.relative_to(base).as_posix()
        except ValueError:
            pass
    return str(path)


def fmt(value: float, digits: int = 4) -> str:
    return f"{value:.{digits}f}"


def pct(agreements: int, rows: int) -> str:
    return f"{agreements}/{rows} ({100 * agreements / rows:.1f}%)"


def escape(text: str) -> str:
    """Keep a pipe inside one markdown table cell."""
    return text.replace("|", "\\|")


def read_table(path: Path, required: list[str]) -> list[dict[str, str]]:
    """Read one CSV with utf-8-sig and check that its columns exist."""
    if not path.is_file():
        raise InputError(
            [
                f"missing input: {display_path(path)}"
                + (
                    " (run src/03i_validate_coverage.py first)"
                    if path == COVERAGE_PATH
                    else ""
                )
            ]
        )
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        header = list(reader.fieldnames or [])
        rows = list(reader)
    missing = [column for column in required if column not in header]
    if missing:
        raise InputError([f"{path.name}: missing column(s): {', '.join(missing)}"])
    if not rows:
        raise InputError([f"{path.name}: no data rows"])
    return rows


def load_coverage() -> dict[str, dict[str, str]]:
    """Read coverage.csv into item_id -> row, checked."""
    rows = read_table(COVERAGE_PATH, COVERAGE_COLUMNS)
    print(f"read {display_path(COVERAGE_PATH)}: {len(rows)} rows")
    problems: list[str] = []
    if len(rows) != COVERAGE_ROWS_EXPECTED:
        problems.append(
            f"{COVERAGE_PATH.name}: {len(rows)} rows, expected {COVERAGE_ROWS_EXPECTED}"
        )
    by_id: dict[str, dict[str, str]] = {}
    for row in rows:
        item_id = (row.get("item_id") or "").strip()
        if not item_id:
            problems.append(f"{COVERAGE_PATH.name}: a row has an empty item_id")
            continue
        if item_id in by_id:
            problems.append(f"{COVERAGE_PATH.name}: duplicate item_id: {item_id}")
            continue
        by_id[item_id] = row
        level = (row.get("coverage") or "").strip()
        if level not in LEVELS:
            problems.append(
                f"{COVERAGE_PATH.name} {item_id}: coverage={level!r}, "
                "not full, partial or none"
            )
    if problems:
        raise InputError(problems)
    counts = {level: sum(1 for row in by_id.values() if row["coverage"].strip() == level)
              for level in LEVELS}
    print(
        "  examiner levels: "
        + ", ".join(f"{level} {counts[level]}" for level in LEVELS)
    )
    return by_id


def load_hand() -> list[tuple[str, dict[str, str]]]:
    """Read the blind judgements into a list of (item_id, row), checked."""
    rows = read_table(HAND_PATH, HAND_COLUMNS)
    print(f"read {display_path(HAND_PATH)}: {len(rows)} rows")
    problems: list[str] = []
    if len(rows) != HAND_ROWS_EXPECTED:
        problems.append(f"{HAND_PATH.name}: {len(rows)} rows, expected {HAND_ROWS_EXPECTED}")
    seen: set[str] = set()
    out: list[tuple[str, dict[str, str]]] = []
    for row in rows:
        item_id = (row.get("item_id") or "").strip()
        if not item_id:
            problems.append(f"{HAND_PATH.name}: a row has an empty item_id")
            continue
        if item_id in seen:
            problems.append(f"{HAND_PATH.name}: duplicate item_id: {item_id}")
            continue
        seen.add(item_id)
        level = (row.get("coverage") or "").strip()
        if level not in LEVELS:
            problems.append(
                f"{HAND_PATH.name} {item_id}: coverage={level!r}, "
                "not full, partial or none"
            )
        out.append((item_id, row))
    if problems:
        raise InputError(problems)
    counts = {level: sum(1 for _, row in out if row["coverage"].strip() == level)
              for level in LEVELS}
    print("  my levels: " + ", ".join(f"{level} {counts[level]}" for level in LEVELS))
    return out


def check_join(
    hand: list[tuple[str, dict[str, str]]],
    coverage: dict[str, dict[str, str]],
) -> None:
    """Stop if a hand-labelled item is missing from coverage.csv."""
    missing = [item_id for item_id, _ in hand if item_id not in coverage]
    print(
        f"join: {len(hand) - len(missing)} of {len(hand)} ids found in coverage.csv "
        f"({len(missing)} missing); 0 rows dropped"
    )
    if missing:
        raise InputError(
            [
                f"{len(missing)} hand-labelled item(s) missing from coverage.csv: "
                + ", ".join(missing[:5])
            ]
        )


def confusion(
    mine: list[str], theirs: list[str]
) -> dict[str, dict[str, int]]:
    """Count level pairs: my level -> examiner level -> items."""
    matrix = {a: {b: 0 for b in LEVELS} for a in LEVELS}
    for a, b in zip(mine, theirs):
        matrix[a][b] += 1
    return matrix


def cohen_kappa(mine: list[str], theirs: list[str]) -> tuple[float, float, float | None]:
    """Return (po, pe, kappa) for two equal-length nominal lists.

    kappa is None when 1 - pe is 0: both sides used a single class, so there
    is no chance-corrected agreement to compute.
    """
    n = len(mine)
    if n == 0 or n != len(theirs):
        raise ValueError("kappa needs two non-empty lists of the same length")
    agree = sum(1 for a, b in zip(mine, theirs) if a == b)
    po = agree / n
    pe = sum(
        (mine.count(level) / n) * (theirs.count(level) / n) for level in LEVELS
    )
    if 1.0 - pe <= 1e-12:
        return po, pe, None
    return po, pe, (po - pe) / (1.0 - pe)


def percentile(sorted_values: list[float], q: float) -> float:
    """Percentile with linear interpolation between the two nearest ranks."""
    n = len(sorted_values)
    if n == 1:
        return sorted_values[0]
    position = (n - 1) * (q / 100.0)
    low = math.floor(position)
    high = math.ceil(position)
    if low == high:
        return sorted_values[low]
    fraction = position - low
    return sorted_values[low] + (
        sorted_values[high] - sorted_values[low]
    ) * fraction


def bootstrap_kappa(
    mine: list[str], theirs: list[str], reps: int, seed: int
) -> tuple[float, float, int]:
    """Return (lo, hi, undefined) for the 95% percentile bootstrap of kappa."""
    n = len(mine)
    rng = random.Random(seed)
    values: list[float] = []
    undefined = 0
    for _ in range(reps):
        index = [rng.randrange(n) for _ in range(n)]
        _, _, kappa = cohen_kappa([mine[i] for i in index], [theirs[i] for i in index])
        if kappa is None:
            undefined += 1
            values.append(0.0)
        else:
            values.append(kappa)
    values.sort()
    return percentile(values, 2.5), percentile(values, 97.5), undefined


def card_set(card_ids: str) -> set[str]:
    """Read one card_ids cell as a set; the separator is ';'."""
    return {card for card in card_ids.split(";") if card}


def jaccard(mine: str, theirs: str) -> float | None:
    """Jaccard overlap of two card id sets; None when both are empty."""
    set_mine = card_set(mine)
    set_theirs = card_set(theirs)
    union = set_mine | set_theirs
    if not union:
        return None
    return len(set_mine & set_theirs) / len(union)


def verdict(agreements: int, kappa: float) -> str:
    """R4 verdict, exactly as plan.md words it."""
    if agreements >= R4_MIN_AGREE and kappa >= R4_MIN_KAPPA:
        return "PASS"
    return "NOT PASS"


def compute(
    hand: list[tuple[str, dict[str, str]]],
    coverage: dict[str, dict[str, str]],
) -> dict:
    """Compute every number R4 needs."""
    items = [
        (
            item_id,
            (row.get("coverage") or "").strip(),
            (row.get("card_ids") or "").strip(),
            coverage[item_id],
        )
        for item_id, row in hand
    ]
    mine = [my_level for _, my_level, _, _ in items]
    theirs = [(row.get("coverage") or "").strip() for _, _, _, row in items]
    n = len(items)

    po, pe, kappa = cohen_kappa(mine, theirs)
    kappa_value = 0.0 if kappa is None else kappa
    lo, hi, undefined = bootstrap_kappa(mine, theirs, BOOT_REPS, BOOT_SEED)
    agreements = sum(1 for a, b in zip(mine, theirs) if a == b)

    pairs: list[dict] = []
    for item_id, my_level, my_cards, row in items:
        level = (row.get("coverage") or "").strip()
        value = (
            jaccard(my_cards, row["card_ids"])
            if my_level in CITED_LEVELS and level in CITED_LEVELS
            else None
        )
        pairs.append(
            {
                "item_id": item_id,
                "my_level": my_level,
                "examiner_level": level,
                "agree": my_level == level,
                "my_card_ids": my_cards,
                "examiner_card_ids": row["card_ids"],
                "jaccard": value,
                "needs": row["needs"],
                "covered": row["covered"],
                "evidence": (row["evidence"] or "").strip(),
                "evidence_ok": (row["evidence_ok"] or "").strip(),
                "batch": (row["batch"] or "").strip(),
            }
        )

    eligible = [pair for pair in pairs if pair["jaccard"] is not None
                or (pair["my_level"] in CITED_LEVELS
                    and pair["examiner_level"] in CITED_LEVELS)]
    defined = [pair for pair in eligible if pair["jaccard"] is not None]
    return {
        "n": n,
        "agreements": agreements,
        "percent": 100.0 * agreements / n,
        "po": po,
        "pe": pe,
        "kappa": kappa_value,
        "kappa_undefined": kappa is None,
        "ci_lo": lo,
        "ci_hi": hi,
        "boot_undefined": undefined,
        "matrix": confusion(mine, theirs),
        "pairs": pairs,
        "eligible": eligible,
        "defined": defined,
        "jaccard_mean": (
            sum(pair["jaccard"] for pair in defined) / len(defined)
            if defined
            else None
        ),
        "verdict": verdict(agreements, kappa_value),
        "disagreements": [pair for pair in pairs if not pair["agree"]],
    }


def render(result: dict) -> str:
    """Build results/coverage_agreement.md."""
    lines: list[str] = []
    lines.append("# Coverage agreement: the examiner vs my blind judgements")
    lines.append("")
    lines.append(
        "Made by `src/07b_coverage_agreement.py` from `derived/coverage.csv` "
        "(the examiner's merged coverage, made by `src/03i_validate_coverage.py`) "
        "and `hand/hand_coverage_items_me.csv` (my "
        f"{HAND_ROWS_EXPECTED} blind judgements). "
        "Bars and measures: `plan.md`, \"Examiner\", R4 and \"R4 details\". "
        "Kappa is unweighted Cohen's kappa over the three levels; the interval "
        f"is a 95% percentile bootstrap over items ({BOOT_REPS} resamples, seed "
        f"{BOOT_SEED})."
    )
    lines.append("")

    lines.append("## R4 verdict")
    lines.append("")
    lines.append(
        f"Bars (`plan.md`, R4): PASS needs at least {R4_MIN_AGREE} of {result['n']} "
        f"items with the same level **and** kappa >= {R4_MIN_KAPPA}; otherwise "
        "NOT PASS."
    )
    lines.append("")
    lines.append(
        f"- **R4: {result['verdict']}** — {pct(result['agreements'], result['n'])} "
        f"levels agree; kappa {fmt(result['kappa'])} "
        f"(95% CI {fmt(result['ci_lo'])}–{fmt(result['ci_hi'])})."
    )
    failed = []
    if result["agreements"] < R4_MIN_AGREE:
        failed.append(
            f"agreement {result['agreements']}/{result['n']} is below "
            f"{R4_MIN_AGREE}"
        )
    if result["kappa"] < R4_MIN_KAPPA:
        failed.append(f"kappa {fmt(result['kappa'])} is below {R4_MIN_KAPPA}")
    if failed:
        lines.append("- Bar(s) not met: " + "; ".join(failed) + ".")
    lines.append("")
    lines.append(
        "When R4 is not passed, `plan.md` says coverage is still used but the "
        "headline is also recomputed with \"partial\" counted as \"none\". That "
        "recomputation belongs to the 04-06 design and is not computed here."
    )
    lines.append("")

    lines.append("## Numbers")
    lines.append("")
    lines.append(
        "| items | agreements | percent | kappa | 95% CI | undefined resamples |"
    )
    lines.append("|---|---|---|---|---|---|")
    lines.append(
        f"| {result['n']} | {result['agreements']} | "
        f"{result['percent']:.1f}% | {fmt(result['kappa'])} | "
        f"{fmt(result['ci_lo'])}–{fmt(result['ci_hi'])} | "
        f"{result['boot_undefined']} of {BOOT_REPS} |"
    )
    lines.append("")
    if result["kappa_undefined"]:
        lines.append(
            "The observed kappa is undefined: both sides used a single class, so "
            "there is no chance-corrected agreement to compute. It is recorded as "
            "0.0 and the verdict is NOT PASS."
        )
        lines.append("")
    if result["boot_undefined"]:
        lines.append(
            f"{result['boot_undefined']} of {BOOT_REPS} bootstrap resamples held a "
            "single class on both sides (no kappa); each was recorded as 0.0."
        )
        lines.append("")

    lines.append("## Levels on each side")
    lines.append("")
    lines.append("| level | my labels | examiner |")
    lines.append("|---|---|---|")
    for level in LEVELS:
        lines.append(
            f"| `{level}` | "
            f"{sum(1 for pair in result['pairs'] if pair['my_level'] == level)} | "
            f"{sum(1 for pair in result['pairs'] if pair['examiner_level'] == level)} |"
        )
    lines.append("")

    lines.append("## Confusion matrix")
    lines.append("")
    lines.append(
        "Rows are my levels, columns are the examiner's levels; every cell is a "
        "count of items out of " + str(result["n"]) + "."
    )
    lines.append("")
    lines.append("| mine \\ examiner | `full` | `partial` | `none` | total |")
    lines.append("|---|---|---|---|---|")
    matrix = result["matrix"]
    for mine in LEVELS:
        cells = [str(matrix[mine][other]) for other in LEVELS]
        lines.append(
            f"| `{mine}` | " + " | ".join(cells)
            + f" | {sum(matrix[mine].values())} |"
        )
    lines.append(
        "| **total** | "
        + " | ".join(str(sum(matrix[mine][other] for mine in LEVELS)) for other in LEVELS)
        + f" | {result['n']} |"
    )
    lines.append("")

    lines.append("## `card_ids` overlap (reported, not graded)")
    lines.append("")
    lines.append(
        "Jaccard = |both cite| / |either cites|, on the items where my level and "
        "the examiner's are both full or partial. `evidence` and the counts are "
        "the examiner's; my file has no `needs`, `covered` or evidence column."
    )
    lines.append("")
    defined = result["defined"]
    lines.append(
        f"Items both full or partial: {len(result['eligible'])}, of which "
        f"{len(defined)} have a defined Jaccard; mean "
        + (fmt(result["jaccard_mean"]) if result["jaccard_mean"] is not None else "—")
        + "."
    )
    lines.append("")
    if result["eligible"]:
        lines.append("| id | my level | examiner level | my cards | examiner cards | Jaccard |")
        lines.append("|---|---|---|---|---|---|")
        for pair in sorted(result["eligible"], key=lambda item: item["item_id"]):
            value = "— (both empty)" if pair["jaccard"] is None else fmt(pair["jaccard"])
            lines.append(
                f"| `{pair['item_id']}` | `{pair['my_level']}` | "
                f"`{pair['examiner_level']}` | `{pair['my_card_ids']}` | "
                f"`{pair['examiner_card_ids']}` | {value} |"
            )
        lines.append("")

    lines.append("## Disagreements")
    lines.append("")
    lines.append(
        f"{len(result['disagreements'])} of {result['n']} item(s) disagree on the "
        "level, with the examiner's `needs`, `covered` and evidence copied from "
        "`derived/coverage.csv`. A `*` marks `evidence_ok = no`."
    )
    lines.append("")
    if result["disagreements"]:
        lines.append(
            "| id | my level | examiner level | needs | covered | examiner evidence |"
        )
        lines.append("|---|---|---|---|---|---|")
        for pair in result["disagreements"]:
            mark = " *" if pair["evidence_ok"] != "yes" else ""
            lines.append(
                f"| `{pair['item_id']}`{mark} | `{pair['my_level']}` | "
                f"`{pair['examiner_level']}` | {pair['needs']} | {pair['covered']} | "
                f"{escape(pair['evidence'])} |"
            )
        if any(pair["evidence_ok"] != "yes" for pair in result["disagreements"]):
            lines.append("")
            lines.append(
                "* `evidence_ok = no` in `coverage.csv`: the evidence did not "
                "pass the soft checks in `src/03i_validate_coverage.py`; see "
                "`results/coverage_validation.csv`. The row is kept as the "
                "examiner wrote it."
            )
    else:
        lines.append("None: the two sides agree on all " + str(result["n"]) + " items.")
    lines.append("")

    lines.append("## How this file was made")
    lines.append("")
    lines.append(
        "`src/07b_coverage_agreement.py` reads both files with `utf-8-sig`, "
        "matches items by `item_id` (never by position), requires every one of "
        f"my {HAND_ROWS_EXPECTED} items in `coverage.csv` and every level to be "
        "full, partial or none, and writes this file and "
        "`results/coverage_agreement.csv` only when every check passes. Kappa "
        "is computed from counts, by hand; the only randomness is the "
        f"bootstrap, seeded {BOOT_SEED}. A self-test with "
        "hand-computed values runs before the real computation. No model calls."
    )
    lines.append("")
    lines.append("## What this file does not tell you")
    lines.append("")
    lines.append(
        "- **This is agreement, not accuracy.** There is no third judge, so a "
        "shared mistake counts as agreement; my "
        f"{HAND_ROWS_EXPECTED} labels are one reading of `coverage.md` v1, "
        "made blind."
    )
    lines.append(
        "- **The examiner saw only 15 cards per item.** If the right card was "
        "not shortlisted, the item counts as not covered for the examiner but "
        "not for me; `plan.md` reports this limit separately."
    )
    lines.append(
        "- **`needs` and `covered` have no counterpart in my file.** The "
        "disagreement table shows the examiner's working; my judgement records "
        "only the level and the cards, so a level match can hide different "
        "reasoning."
    )
    lines.append(
        f"- **{HAND_ROWS_EXPECTED} items give a wide interval.** The bootstrap "
        "interval above is "
        "the honest width of this estimate; a single item moves the agreement "
        "by 3.3 points."
    )
    lines.append(
        "- **No causal claim.** These are two sets of judgements about cards and "
        "items, not a measure of how well anyone learns."
    )
    lines.append("")
    return "\n".join(lines)


def write_csv(result: dict) -> None:
    """Write one row per item, sorted by item_id."""
    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with OUT_CSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(CSV_COLUMNS)
        for pair in sorted(result["pairs"], key=lambda item: item["item_id"]):
            writer.writerow(
                [
                    pair["item_id"],
                    pair["my_level"],
                    pair["examiner_level"],
                    "yes" if pair["agree"] else "no",
                    pair["my_card_ids"],
                    pair["examiner_card_ids"],
                    "" if pair["jaccard"] is None else f"{pair['jaccard']:.4f}",
                    pair["needs"],
                    pair["covered"],
                    pair["evidence"],
                    pair["evidence_ok"],
                    pair["batch"],
                ]
            )


def self_test() -> None:
    """Hand-computed cases; stop the run if any number is off."""
    checks: list[str] = []

    def expect(name: str, got: float, want: float, places: int = 6) -> None:
        if abs(got - want) > 10 ** (-places):
            raise SelfTestError(f"self-test {name}: got {got!r}, expected {want!r}")
        checks.append(name)

    # 1. three levels, worked by hand: mine 4/4/2, examiner 3/4/3,
    #    table [[3,1,0],[0,3,1],[0,0,2]] -> po 0.8, pe 0.34, kappa 0.46/0.66
    mine = ["full"] * 4 + ["partial"] * 4 + ["none"] * 2
    theirs = (
        ["full"] * 3 + ["partial"] + ["partial"] * 3 + ["none"]
        + ["none"] * 2
    )
    po, pe, kappa = cohen_kappa(mine, theirs)
    expect("three-level po", po, 0.8)
    expect("three-level pe", pe, 0.34)
    expect("three-level kappa", kappa if kappa is not None else float("nan"),
           0.696969696969697)
    matrix = confusion(mine, theirs)
    expect("matrix full/full", matrix["full"]["full"], 3)
    expect("matrix partial/none", matrix["partial"]["none"], 1)
    expect("matrix none/none", matrix["none"]["none"], 2)

    # 2. reversed two-item example: po 0, pe 0.5, kappa -1
    po, pe, kappa = cohen_kappa(["full", "none"], ["none", "full"])
    expect("reversed po", po, 0.0)
    expect("reversed pe", pe, 0.5)
    expect("reversed kappa", kappa if kappa is not None else float("nan"), -1.0)

    # 3. both sides single class: no kappa, recorded as 0.0
    _, _, kappa = cohen_kappa(["full", "full"], ["full", "full"])
    if kappa is not None:
        raise SelfTestError(f"self-test degenerate kappa: got {kappa!r}, expected None")
    checks.append("degenerate kappa")

    # 4. Jaccard: one shared of three, and the both-empty case
    expect("jaccard one of three", jaccard("A;B", "B;C") or 0.0, 1 / 3)
    if jaccard("", "") is not None:
        raise SelfTestError("self-test jaccard both empty: expected None")
    checks.append("jaccard both empty")

    # 5. percentile with linear interpolation
    expect("percentile 50", percentile([1.0, 2.0, 3.0, 4.0], 50.0), 2.5)
    expect("percentile 2.5", percentile([1.0, 2.0, 3.0, 4.0], 2.5), 1.075)

    # 6. the R4 bars, exactly as plan.md spells them
    if verdict(R4_MIN_AGREE, 0.5) != "PASS" \
            or verdict(R4_MIN_AGREE - 1, 0.9) != "NOT PASS" \
            or verdict(HAND_ROWS_EXPECTED - 1, 0.4999) != "NOT PASS":
        raise SelfTestError("self-test verdict boundaries: the R4 bars are wrong")
    checks.append("verdict boundaries")

    print(
        f"self-test: {len(checks)} checks pass "
        "(three-level kappa 0.6970, reversed kappa -1.0000, "
        "degenerate kappa, Jaccard, percentile, R4 bars)"
    )


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if "--if-available" in sys.argv[1:] and not HAND_PATH.is_file():
        print(f"SKIP: hand coverage judgements not found: {HAND_PATH.name}")
        return 0
    try:
        self_test()
    except SelfTestError as exc:
        print(f"ERROR: {exc}; nothing written", file=sys.stderr)
        return 1

    try:
        coverage = load_coverage()
        hand = load_hand()
        check_join(hand, coverage)
    except InputError as exc:
        print(f"ERROR: {len(exc.messages)} problem(s); no file written", file=sys.stderr)
        for problem in exc.messages:
            print(f"  - {problem}", file=sys.stderr)
        return 1

    result = compute(hand, coverage)

    print()
    print(
        f"  R4 {result['verdict']}: "
        f"{pct(result['agreements'], result['n'])} agree, "
        f"kappa {fmt(result['kappa'])} "
        f"[{fmt(result['ci_lo'])}-{fmt(result['ci_hi'])}], "
        f"{result['boot_undefined']} undefined resample(s)"
    )
    print(
        f"  card_ids Jaccard: {len(result['defined'])} of "
        f"{len(result['eligible'])} eligible items, mean "
        + (fmt(result["jaccard_mean"]) if result["jaccard_mean"] is not None else "-")
    )
    print(f"  disagreements: {len(result['disagreements'])} of {result['n']}")
    print()

    write_csv(result)
    print(f"Wrote {display_path(OUT_CSV)} ({len(result['pairs'])} rows)")
    OUT_MD.write_text(render(result), encoding="utf-8", newline="\n")
    print(f"Wrote {display_path(OUT_MD)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
