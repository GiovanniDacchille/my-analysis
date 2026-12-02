#!/usr/bin/env python
"""Kappa, F1 and the R3 verdict: model labels vs my hand labels.

Run from the repository root with:

    uv run python src/07_agreement.py
    uv run python src/07_agreement.py --if-available

--if-available prints SKIP and exits 0 when one of the hand files is missing;
with all files present the checks are the same.

Reads (never modified)
----------------------
derived/labels.csv
    id, kind, type, difficulty, steps, needs_figure, evidence, batch,
    evidence_ok: the labeller's labels for all cards and exam items, made
    by src/03_validate.py.
hand/hand_labels_exam.csv       (item_id, the exam hand sample)
hand/hand_labels_cards_me.csv   (card_id, the card hand sample)
hand/check_items_me.csv         (item_id, the check sample)
    My labels, written blind before any model label was seen, in the same
    row as the item text; the label columns are type, difficulty and
    needs_figure.

Writes
------
results/agreement.csv
    One row per set x field: n, agreements, percent agreement, Cohen's
    kappa, its 95% bootstrap interval (a fixed number of resamples and a
    fixed seed, both from config.json), macro-F1,
    the number of classes, the number of undefined resamples, and the R3
    verdict for all200.
results/agreement_details.md
    The four sets side by side for type and difficulty, the R3 verdict, a
    summary, one confusion matrix and one per-class table per set x field,
    every disagreement on all200 with the model's evidence, and the
    degenerate cases.

Sets (plan.md, "R3 details", fixed 12/01/2026)
---------------------------------------------
all200  = exam120 + cards80, the hand-labelled items
exam120 and cards80: the two halves, reported on their own
check20: the codebook check items, a separate set (labelled by me with
codebook v0; the model labels come from the v1 labeller)

Definitions
-----------
- percent agreement = agreements / n * 100.
- Cohen's kappa = (po - pe) / (1 - pe), nominal, unweighted.  pe is the
  sum, over the union of the two labellers' classes, of (my share of the
  class) * (the model's share of the class).
- macro-F1 = mean of the one-vs-rest F1 over the classes that appear in
  either labeller's labels.  A class that one labeller never uses has
  precision or recall 0 and therefore F1 0; it still counts in the mean.
- 95% bootstrap interval: resample the set's n rows with replacement the
  configured number of times, and take the 2.5th and 97.5th percentiles of
  the resampled kappa (linear interpolation between ranks).  One
  random.Random seeded from config.json per set, and the same draws are
  used for all three fields of that set, so the numbers do not depend on
  loop order.
- A resample in which both labellers use a single class has 1 - pe = 0 and
  no kappa; it is recorded as 0.0 and counted in boot_undefined.

R3 verdict (plan.md, fixed 12/01/2026; F1 clause added 12/01/2026)
-----------------------------------------------------------------
On all200 only, for type and difficulty separately:
    PASS     kappa >= 0.6 and macro-F1 >= 0.7
    PARTIAL  kappa 0.4-0.6, or kappa >= 0.6 with macro-F1 < 0.7
    FAIL     kappa < 0.4
needs_figure is reported (agreement and kappa) but gets no verdict.
Overall R3 is the worse of the two: FAIL if either field fails, else
PARTIAL if either is partial, else PASS.

Stops without writing either file if a file or column is missing, a label
is empty or outside codebook.md section 6, an id is duplicated or belongs
to two hand sets, a hand-labelled id is missing from labels.csv, a row
count is not the expected one, or a hand id has the wrong kind.

A self-test with hand-computed values runs first on every execution; the
run stops if any of its five checks fails.

No model calls and no randomness outside the fixed seed, so the same
inputs give the same two files.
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
LABELS_PATH = DATA_DIR / "labels.csv"
OUT_CSV = COURSE_ROOT / "results" / "agreement.csv"
OUT_MD = COURSE_ROOT / "results" / "agreement_details.md"

# codebook.md section 6, "Allowed labels"; the codebook is frozen at v1.
FIELDS = ["type", "difficulty", "needs_figure"]
ALLOWED = {
    "type": {"recall", "compute", "code", "other/unclear"},
    "difficulty": {"basic", "advanced"},
    "needs_figure": {"yes", "no"},
}

CONFIG = load_config(COURSE_ROOT)

# plan.md, "R3 details": the hand-labelled items, split into exam and card
# halves plus a separate codebook check set.
HAND_SETS = [
    # name, file, id column, expected kind, expected rows, what it is
    ("exam120", "hand_labels_exam.csv", "item_id", "exam_item",
     CONFIG["samples"]["hand_exam"], "hand-labelled exam items"),
    ("cards80", "hand_labels_cards_me.csv", "card_id", "card",
     CONFIG["samples"]["hand_cards"], "hand-labelled cards"),
    ("check20", "check_items_me.csv", "item_id", "exam_item",
     CONFIG["samples"]["check"], "codebook check items"),
]
ALL200_ROWS = CONFIG["samples"]["hand_exam"] + CONFIG["samples"]["hand_cards"]
SET_ORDER = ["all200", "exam120", "cards80", "check20"]
SET_COMPOSITION = {
    "all200": (
        f"{CONFIG['samples']['hand_exam']} exam items + "
        f"{CONFIG['samples']['hand_cards']} cards"
    ),
    "exam120": f"{CONFIG['samples']['hand_exam']} exam items",
    "cards80": f"{CONFIG['samples']['hand_cards']} cards",
    "check20": f"{CONFIG['samples']['check']} codebook check items",
}

BOOT_REPS = CONFIG["bootstrap_reps"]
BOOT_SEED = CONFIG["seeds"]["bootstrap_labels"]  # plan.md, "R3 details"
R3_SET = "all200"
VERDICT_ORDER = {"FAIL": 0, "PARTIAL": 1, "PASS": 2}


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


def fmt(value: float, digits: int = 3) -> str:
    return f"{value:.{digits}f}"


def pct(agreements: int, rows: int) -> str:
    return f"{agreements}/{rows} ({100 * agreements / rows:.1f}%)"


def read_table(path: Path, required: list[str]) -> tuple[list[str], list[dict[str, str]]]:
    """Read one CSV with utf-8-sig and check that its columns exist."""
    if not path.is_file():
        raise InputError([f"missing input: {display_path(path)}"])
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        header = list(reader.fieldnames or [])
        rows = list(reader)
    missing = [column for column in required if column not in header]
    if missing:
        raise InputError(
            [f"{path.name}: missing column(s): {', '.join(missing)}"]
        )
    if not rows:
        raise InputError([f"{path.name}: no data rows"])
    return header, rows


def check_labels(path_name: str, row_id: str, row: dict[str, str]) -> list[str]:
    """Return every problem with one row's three label values."""
    problems: list[str] = []
    for field in FIELDS:
        value = (row.get(field) or "").strip()
        if not value:
            problems.append(f"{path_name} {row_id}: {field} is empty")
        elif value not in ALLOWED[field]:
            problems.append(
                f"{path_name} {row_id}: {field}={value!r}, not an allowed value"
            )
    return problems


def load_model(path: Path) -> tuple[dict[str, dict[str, str]], list[str]]:
    """Read labels.csv into id -> row and return (rows, headers)."""
    header, rows = read_table(
        path,
        ["id", "kind", "type", "difficulty", "needs_figure", "evidence"],
    )
    print(f"read {display_path(path)}: {len(rows)} rows")
    problems: list[str] = []
    if not rows:
        problems.append(f"{path.name}: no rows")
    by_id: dict[str, dict[str, str]] = {}
    for row in rows:
        row_id = (row.get("id") or "").strip()
        if not row_id:
            problems.append(f"{path.name}: a row has an empty id")
            continue
        if row_id in by_id:
            problems.append(f"{path.name}: duplicate id: {row_id}")
            continue
        by_id[row_id] = row
        problems.extend(check_labels(path.name, row_id, row))
        if not (row.get("evidence") or "").strip():
            problems.append(f"{path.name} {row_id}: evidence is empty")
    if problems:
        raise InputError(problems)
    return by_id, header


def load_hand(name: str, file_name: str, id_column: str,
              expected_kind: str, expected_rows: int) -> list[tuple[str, dict[str, str]]]:
    """Read one hand-label file into a list of (id, row), checked."""
    path = HAND_DIR / file_name
    _, rows = read_table(path, [id_column] + FIELDS)
    print(f"read {display_path(path)}: {len(rows)} rows")
    problems: list[str] = []
    if len(rows) != expected_rows:
        problems.append(f"{path.name}: {len(rows)} rows, expected {expected_rows}")
    seen: set[str] = set()
    out: list[tuple[str, dict[str, str]]] = []
    for row in rows:
        row_id = (row.get(id_column) or "").strip()
        if not row_id:
            problems.append(f"{path.name}: a row has an empty {id_column}")
            continue
        if row_id in seen:
            problems.append(f"{path.name}: duplicate id: {row_id}")
            continue
        seen.add(row_id)
        problems.extend(check_labels(path.name, row_id, row))
        out.append((row_id, row))
    if problems:
        raise InputError(problems)
    return out


def build_sets(
    model: dict[str, dict[str, str]],
    hand: dict[str, list[tuple[str, dict[str, str]]]],
) -> dict[str, list[tuple[str, dict[str, str]]]]:
    """Join every hand set on id and assemble all200, checking each join."""
    problems: list[str] = []
    for name, _, _, expected_kind, _, _ in HAND_SETS:
        rows = hand[name]
        missing = [row_id for row_id, _ in rows if row_id not in model]
        wrong_kind = [
            row_id
            for row_id, _ in rows
            if row_id in model and (model[row_id].get("kind") or "").strip() != expected_kind
        ]
        matched = len(rows) - len(missing)
        print(
            f"join {name}: {matched} of {len(rows)} ids found in labels.csv "
            f"({len(missing)} missing, {len(wrong_kind)} wrong kind); "
            f"0 rows dropped"
        )
        if missing:
            problems.append(
                f"{name}: {len(missing)} hand-labelled id(s) missing from "
                "labels.csv: " + ", ".join(missing[:5])
            )
        if wrong_kind:
            problems.append(
                f"{name}: {len(wrong_kind)} id(s) not of kind {expected_kind}: "
                + ", ".join(wrong_kind[:5])
            )

    overlaps = [
        ("exam120", "cards80"),
        ("exam120", "check20"),
        ("cards80", "check20"),
    ]
    for first, second in overlaps:
        shared = sorted(
            {row_id for row_id, _ in hand[first]}
            & {row_id for row_id, _ in hand[second]}
        )
        if shared:
            problems.append(
                f"{first} and {second} share {len(shared)} id(s): "
                + ", ".join(shared[:5])
            )
    if problems:
        raise InputError(problems)

    sets = {
        "exam120": hand["exam120"],
        "cards80": hand["cards80"],
        "check20": hand["check20"],
        "all200": hand["exam120"] + hand["cards80"],
    }
    print(
        f"set all200: {len(sets['all200'])} rows "
        f"({len(hand['exam120'])} exam120 + {len(hand['cards80'])} cards80), "
        "0 dropped"
    )
    if len(sets["all200"]) != ALL200_ROWS:
        raise InputError(
            [f"all200 has {len(sets['all200'])} rows, expected {ALL200_ROWS}"]
        )
    return sets


def cohen_kappa(
    mine: list[str], model: list[str]
) -> tuple[float, float, float | None]:
    """Return (po, pe, kappa) for two equal-length nominal lists.

    kappa is None when 1 - pe is 0: both labellers used a single class, so
    there is no chance-corrected agreement to compute.
    """
    n = len(mine)
    if n == 0 or n != len(model):
        raise ValueError("kappa needs two non-empty lists of the same length")
    classes = sorted(set(mine) | set(model))
    agree = sum(1 for a, b in zip(mine, model) if a == b)
    po = agree / n
    pe = sum(
        (mine.count(label) / n) * (model.count(label) / n) for label in classes
    )
    if 1.0 - pe <= 1e-12:
        return po, pe, None
    return po, pe, (po - pe) / (1.0 - pe)


def per_class(
    mine: list[str], model: list[str]
) -> list[dict[str, float | int | str]]:
    """One-vs-rest precision, recall and F1 for every class in either list."""
    classes = sorted(set(mine) | set(model))
    out: list[dict[str, float | int | str]] = []
    for label in classes:
        tp = sum(1 for a, b in zip(mine, model) if a == label and b == label)
        fp = sum(1 for a, b in zip(mine, model) if a != label and b == label)
        fn = sum(1 for a, b in zip(mine, model) if a == label and b != label)
        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        f1 = (
            2 * precision * recall / (precision + recall)
            if precision + recall
            else 0.0
        )
        out.append(
            {
                "label": label,
                "support": mine.count(label),
                "predicted": model.count(label),
                "precision": precision,
                "recall": recall,
                "f1": f1,
            }
        )
    return out


def macro_f1(rows: list[dict[str, float | int | str]]) -> float:
    return sum(float(row["f1"]) for row in rows) / len(rows)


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


def bootstrap_set(
    truth: dict[str, list[str]],
    predicted: dict[str, list[str]],
    reps: int,
    seed: int,
) -> dict[str, tuple[float, float, int]]:
    """Bootstrap the kappa of every field of one set with the same draws."""
    n = len(next(iter(truth.values())))
    rng = random.Random(seed)
    draws = [[rng.randrange(n) for _ in range(n)] for _ in range(reps)]
    out: dict[str, tuple[float, float, int]] = {}
    for field in FIELDS:
        mine = truth[field]
        model = predicted[field]
        values: list[float] = []
        undefined = 0
        for index in draws:
            sample_mine = [mine[i] for i in index]
            sample_model = [model[i] for i in index]
            _, _, kappa = cohen_kappa(sample_mine, sample_model)
            if kappa is None:
                undefined += 1
                values.append(0.0)
            else:
                values.append(kappa)
        values.sort()
        out[field] = (
            percentile(values, 2.5),
            percentile(values, 97.5),
            undefined,
        )
    return out


def verdict(field: str, kappa: float, f1: float) -> str:
    """R3 verdict for one field on all200; empty for needs_figure."""
    if field == "needs_figure":
        return ""
    if kappa >= 0.6 and f1 >= 0.7:
        return "PASS"
    if kappa >= 0.6 or kappa >= 0.4:
        # kappa >= 0.6 with F1 < 0.7 is PARTIAL (plan.md, 12/01/2026);
        # 0.4 <= kappa < 0.6 is PARTIAL as fixed on 12/01/2026.
        return "PARTIAL"
    return "FAIL"


def overall_verdict(results: dict[str, dict[str, dict]]) -> str:
    verdicts = [
        results[R3_SET][field]["verdict"]
        for field in ("type", "difficulty")
    ]
    worst = min(verdicts, key=lambda value: VERDICT_ORDER[value])
    return worst


def compute(
    sets: dict[str, list[tuple[str, dict[str, str]]]],
    model: dict[str, dict[str, str]],
) -> dict[str, dict[str, dict]]:
    """Compute every number for every set and field."""
    results: dict[str, dict[str, dict]] = {}
    for set_name in SET_ORDER:
        rows = sets[set_name]
        truth = {
            field: [row[field].strip() for _, row in rows] for field in FIELDS
        }
        predicted = {
            field: [model[row_id][field].strip() for row_id, _ in rows]
            for field in FIELDS
        }
        intervals = bootstrap_set(truth, predicted, BOOT_REPS, BOOT_SEED)
        results[set_name] = {}
        for field in FIELDS:
            mine = truth[field]
            theirs = predicted[field]
            po, _, kappa = cohen_kappa(mine, theirs)
            classes = per_class(mine, theirs)
            f1 = macro_f1(classes)
            kappa_value = 0.0 if kappa is None else kappa
            lo, hi, undefined = intervals[field]
            agreements = sum(1 for a, b in zip(mine, theirs) if a == b)
            results[set_name][field] = {
                "n": len(rows),
                "agreements": agreements,
                "pct_agreement": 100.0 * agreements / len(rows),
                "po": po,
                "kappa": kappa_value,
                "kappa_undefined": kappa is None,
                "ci_lo": lo,
                "ci_hi": hi,
                "boot_undefined": undefined,
                "macro_f1": f1,
                "classes": classes,
                "verdict": (
                    verdict(field, kappa_value, f1)
                    if set_name == R3_SET
                    else ""
                ),
                "mine_single_class": len({row[field] for _, row in rows}) == 1,
                "model_single_class": len(set(theirs)) == 1,
            }
    return results


def render(
    results: dict[str, dict[str, dict]],
    sets: dict[str, list[tuple[str, dict[str, str]]]],
    model: dict[str, dict[str, str]],
) -> str:
    """Build results/agreement_details.md."""
    lines: list[str] = []
    lines.append("# Agreement: model labels vs my hand labels")
    lines.append("")
    lines.append(
        "Made by `src/07_agreement.py` from `derived/labels.csv` and the "
        "three hand-label files. Sets and measures: `plan.md`, \"R3 details\", "
        "fixed 12/01/2026. Kappa is unweighted Cohen's kappa; the interval is "
        f"a 95% percentile bootstrap over items ({BOOT_REPS:,} resamples, "
        f"seed {BOOT_SEED}); macro-F1 is over the classes that appear in "
        "either labeller's labels."
    )
    lines.append("")

    # --- the short section the plan asks for: four sets side by side -----
    lines.append("## The four sets side by side")
    lines.append("")
    lines.append(
        "R3 is decided on `all200` only; the other three sets are reported so "
        "that a pass does not hide where it comes from."
    )
    lines.append("")
    for field in ("type", "difficulty"):
        lines.append(f"### `{field}`")
        lines.append("")
        lines.append(
            f"| set | items | agreement | kappa | 95% CI | macro-F1 | "
            f"R3 verdict (all200 only) |"
        )
        lines.append("|---|---|---|---|---|---|---|")
        for set_name in SET_ORDER:
            row = results[set_name][field]
            shown = row["verdict"] if row["verdict"] else "— (not assessed)"
            lines.append(
                f"| `{set_name}` | {row['n']} | "
                f"{pct(row['agreements'], row['n'])} | "
                f"{fmt(row['kappa'])} | "
                f"{fmt(row['ci_lo'])}–{fmt(row['ci_hi'])} | "
                f"{fmt(row['macro_f1'])} | {shown} |"
            )
        lines.append("")

    # --- R3 verdict ------------------------------------------------------
    overall = overall_verdict(results)
    lines.append("## R3 verdict")
    lines.append("")
    lines.append(
        "Bars (`plan.md`, R3 and \"R3 details\", fixed 12/01/2026): PASS needs "
        "kappa ≥ 0.6 **and** macro-F1 ≥ 0.7; PARTIAL is kappa 0.4–0.6, or "
        "kappa ≥ 0.6 with macro-F1 < 0.7 (clause added 12/01/2026); FAIL is "
        "kappa < 0.4. `needs_figure` gets no verdict."
    )
    lines.append("")
    for field in ("type", "difficulty"):
        row = results[R3_SET][field]
        lines.append(
            f"- **`{field}`: {row['verdict']}** — kappa {fmt(row['kappa'])} "
            f"(95% CI {fmt(row['ci_lo'])}–{fmt(row['ci_hi'])}), macro-F1 "
            f"{fmt(row['macro_f1'])}, agreement "
            f"{pct(row['agreements'], row['n'])}."
        )
    lines.append(
        f"- **Overall R3: {overall}** (the worse of the two fields)."
    )
    lines.append("")
    lines.append(
        "What the verdict is based on: `all200` mixes "
        f"{CONFIG['samples']['hand_exam']} exam items with "
        f"{CONFIG['samples']['hand_cards']} cards, and the two halves are not "
        "equally hard for the labeller. See `exam120` and `cards80` above "
        "before reading the verdict as \"the labeller is as good as I am\"."
    )
    lines.append("")

    # --- all numbers -----------------------------------------------------
    lines.append("## All numbers")
    lines.append("")
    lines.append(
        "| set | items | field | agreements | kappa | 95% CI | "
        "macro-F1 | classes | verdict |"
    )
    lines.append("|---|---|---|---|---|---|---|---|---|")
    for set_name in SET_ORDER:
        for field in FIELDS:
            row = results[set_name][field]
            shown = row["verdict"] if row["verdict"] else "—"
            lines.append(
                f"| `{set_name}` | {row['n']} | `{field}` | "
                f"{pct(row['agreements'], row['n'])} | {fmt(row['kappa'])} | "
                f"{fmt(row['ci_lo'])}–{fmt(row['ci_hi'])} | "
                f"{fmt(row['macro_f1'])} | {len(row['classes'])} | {shown} |"
            )
    lines.append("")

    # --- confusion matrices and per-class scores -------------------------
    lines.append("## Confusion matrices and per-class scores")
    lines.append("")
    lines.append(
        "Rows are my labels, columns are the model's labels; every cell is a "
        "count of items. The per-class table below each matrix uses that class "
        "as the positive class, so precision = TP / (TP + FP) and recall = "
        "TP / (TP + FN); \"support\" is the number of items I gave the class, "
        "\"predicted\" the number the model gave it. A class one labeller "
        "never used has F1 0 and still counts in macro-F1."
    )
    lines.append("")
    for set_name in SET_ORDER:
        rows = sets[set_name]
        lines.append(f"### `{set_name}` ({SET_COMPOSITION[set_name]})")
        lines.append("")
        for field in FIELDS:
            row = results[set_name][field]
            mine = [hand_row[field].strip() for _, hand_row in rows]
            theirs = [model[row_id][field].strip() for row_id, _ in rows]
            classes = [str(item["label"]) for item in row["classes"]]
            lines.append(
                f"#### `{field}` — kappa {fmt(row['kappa'])}, macro-F1 "
                f"{fmt(row['macro_f1'])}"
            )
            lines.append("")
            header = " | ".join(f"`{label}`" for label in classes)
            lines.append(f"| mine \\ model | {header} | total |")
            lines.append("|" + "---|" * (len(classes) + 2))
            for mine_label in classes:
                cells = [
                    str(
                        sum(
                            1
                            for a, b in zip(mine, theirs)
                            if a == mine_label and b == model_label
                        )
                    )
                    for model_label in classes
                ]
                lines.append(
                    f"| `{mine_label}` | " + " | ".join(cells)
                    + f" | {mine.count(mine_label)} |"
                )
            lines.append(
                "| **total** | "
                + " | ".join(str(theirs.count(label)) for label in classes)
                + f" | {len(mine)} |"
            )
            lines.append("")
            lines.append(
                "| class | support | predicted | precision | recall | F1 |"
            )
            lines.append("|---|---|---|---|---|---|")
            for item in row["classes"]:
                lines.append(
                    f"| `{item['label']}` | {item['support']} | "
                    f"{item['predicted']} | {fmt(float(item['precision']))} | "
                    f"{fmt(float(item['recall']))} | {fmt(float(item['f1']))} |"
                )
            lines.append("")

    # --- every disagreement on all200 ------------------------------------
    lines.append("## Disagreements on `all200`")
    lines.append("")
    disagreements: list[tuple[str, str, str, str, str, str]] = []
    for row_id, hand_row in sets["all200"]:
        model_row = model[row_id]
        for field in FIELDS:
            mine = hand_row[field].strip()
            theirs = model_row[field].strip()
            if mine != theirs:
                disagreements.append(
                    (
                        row_id,
                        field,
                        mine,
                        theirs,
                        (model_row.get("evidence") or "").strip(),
                        (model_row.get("evidence_ok") or "").strip(),
                    )
                )
    lines.append(
        f"{len(disagreements)} disagreement(s) across the three fields, with "
        "the model's `evidence` copied from `derived/labels.csv`. Pipes "
        "inside evidence are escaped so the table holds; nothing else is "
        "changed."
    )
    lines.append("")
    if disagreements:
        lines.append("| id | field | my label | model label | model evidence |")
        lines.append("|---|---|---|---|---|")
        for row_id, field, mine, theirs, evidence, evidence_ok in disagreements:
            escaped = evidence.replace("|", "\\|")
            mark = " *" if evidence_ok != "yes" else ""
            lines.append(
                f"| `{row_id}`{mark} | `{field}` | `{mine}` | `{theirs}` | "
                f"{escaped} |"
            )
        if any(item[5] != "yes" for item in disagreements):
            lines.append("")
            lines.append(
                "* `evidence_ok = no` in `labels.csv`: the evidence did not "
                "appear verbatim in the item. The row is kept as it was "
                "labelled; see `results/validation_report.csv`."
            )
    else:
        lines.append("None: the two labellers agree on all three fields.")
    lines.append("")

    # --- degenerate cases ------------------------------------------------
    lines.append("## Degenerate cases and resamples")
    lines.append("")
    notes = 0
    for set_name in SET_ORDER:
        for field in FIELDS:
            row = results[set_name][field]
            if row["mine_single_class"] or row["model_single_class"]:
                who = []
                if row["mine_single_class"]:
                    who.append("my labels")
                if row["model_single_class"]:
                    who.append("the model's labels")
                lines.append(
                    f"- `{set_name}` / `{field}`: "
                    + " and ".join(who)
                    + " use a single class, so kappa is 0.0 by construction "
                    "(chance agreement is already at the observed level)."
                )
                notes += 1
            if row["boot_undefined"]:
                lines.append(
                    f"- `{set_name}` / `{field}`: {row['boot_undefined']} of "
                    f"{BOOT_REPS} bootstrap resamples held one class on both "
                    "sides (no kappa); each was recorded as 0.0."
                )
                notes += 1
    if not notes:
        lines.append("None.")
    lines.append("")

    # --- method ----------------------------------------------------------
    lines.append("## How this file was made")
    lines.append("")
    lines.append(
        "`src/07_agreement.py` reads the four files with `utf-8-sig`, matches "
        "rows by id (never by position), requires every hand-labelled id in "
        "`labels.csv` with the right `kind`, rejects empty or illegal label "
        "values, and writes this file and `results/agreement.csv` only when "
        "every check passes. Kappa and F1 are computed from counts, by hand; "
        f"the only randomness is the bootstrap, seeded {BOOT_SEED}, one "
        "stream per set. "
        "A self-test with six hand-computed cases runs before the real "
        "computation. No model calls."
    )
    lines.append("")
    lines.append("## What this file does not tell you")
    lines.append("")
    lines.append(
        "- **The verdict is on `all200`, not on the halves.** The mix is "
        f"{round(100 * CONFIG['samples']['hand_exam'] / ALL200_ROWS)}% exam "
        f"items and {round(100 * CONFIG['samples']['hand_cards'] / ALL200_ROWS)}% "
        "cards; the per-set rows show whether the pass survives on each kind."
    )
    lines.append(
        f"- **`check20` is not a second test of v1.** I labelled those "
        f"{CONFIG['samples']['check']} with "
        "codebook v0; the model labels in `labels.csv` come from the v1 "
        "labeller, so the difference mixes my labels, the model's labels and "
        "the codebook change. `plan.md` keeps it as a separate set for that "
        "reason."
    )
    lines.append(
        "- **`needs_figure` kappa is unstable.** The hand-labelled cards are "
        "all `no` and `check20` has one `yes`, so a kappa near 0 there means "
        "\"almost no variation\", not \"no skill\". `plan.md` excludes the "
        "field from R3."
    )
    lines.append(
        "- **This is agreement, not accuracy.** There is no third labeller, so "
        "a shared mistake counts as agreement. The codebook's own §7 note "
        "that one of my check labels was wrong is one example; my label is "
        "kept frozen there on purpose."
    )
    lines.append(
        "- **No causal claim.** These are two sets of labels, not a measure "
        "of how well anyone learns."
    )
    lines.append("")
    return "\n".join(lines)


def write_csv(results: dict[str, dict[str, dict]]) -> None:
    columns = [
        "set",
        "n",
        "field",
        "agreements",
        "pct_agreement",
        "kappa",
        "kappa_ci_lo",
        "kappa_ci_hi",
        "boot_reps",
        "boot_seed",
        "boot_undefined",
        "macro_f1",
        "n_classes",
        "verdict",
    ]
    with OUT_CSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(columns)
        for set_name in SET_ORDER:
            for field in FIELDS:
                row = results[set_name][field]
                writer.writerow(
                    [
                        set_name,
                        row["n"],
                        field,
                        row["agreements"],
                        f"{row['pct_agreement']:.1f}",
                        f"{row['kappa']:.4f}",
                        f"{row['ci_lo']:.4f}",
                        f"{row['ci_hi']:.4f}",
                        BOOT_REPS,
                        BOOT_SEED,
                        row["boot_undefined"],
                        f"{row['macro_f1']:.4f}",
                        len(row["classes"]),
                        row["verdict"],
                    ]
                )


def self_test() -> None:
    """Five hand-computed cases; stop the run if any number is off."""
    checks: list[str] = []

    def expect(name: str, got: float, want: float, places: int = 6) -> None:
        if abs(got - want) > 10 ** (-places):
            raise SelfTestError(
                f"self-test {name}: got {got!r}, expected {want!r}"
            )
        checks.append(name)

    # 1. binary, known by hand: po 0.7, pe 0.5, kappa 0.4
    mine = ["A"] * 6 + ["B"] * 4
    theirs = ["A"] * 4 + ["B"] * 2 + ["A"] * 1 + ["B"] * 3
    po, pe, kappa = cohen_kappa(mine, theirs)
    expect("binary po", po, 0.7)
    expect("binary pe", pe, 0.5)
    expect("binary kappa", kappa if kappa is not None else float("nan"), 0.4)
    classes = per_class(mine, theirs)
    expect("binary macro-F1", macro_f1(classes), 0.696969696969697)
    expect("binary F1 A", float(classes[0]["f1"]), 0.7272727272727273)
    expect("binary F1 B", float(classes[1]["f1"]), 0.6666666666666666)

    # 2. three classes: po 0.6, pe 0.32, kappa 0.28/0.68
    mine = ["A", "A", "B", "B", "C"]
    theirs = ["A", "B", "B", "C", "C"]
    po, pe, kappa = cohen_kappa(mine, theirs)
    expect("three-class po", po, 0.6)
    expect("three-class pe", pe, 0.32)
    expect("three-class kappa", kappa if kappa is not None else float("nan"),
           0.4117647058823529)
    expect("three-class macro-F1", macro_f1(per_class(mine, theirs)),
           0.6111111111111112)

    # 3. a class only the model uses (the shape of cards80 / needs_figure):
    #    kappa 0 because pe = po, and the unused class contributes F1 0
    mine = ["no", "no", "no", "no"]
    theirs = ["no", "no", "no", "yes"]
    po, pe, kappa = cohen_kappa(mine, theirs)
    expect("one-sided class po", po, 0.75)
    expect("one-sided class pe", pe, 0.75)
    expect("one-sided class kappa",
           kappa if kappa is not None else float("nan"), 0.0)
    expect("one-sided class macro-F1", macro_f1(per_class(mine, theirs)),
           0.4285714285714286)

    # 4. reversed marginals: po 0, pe 0.5, kappa -1, both F1 0
    mine = ["A", "A", "B", "B"]
    theirs = ["B", "B", "A", "A"]
    po, pe, kappa = cohen_kappa(mine, theirs)
    expect("negative kappa po", po, 0.0)
    expect("negative kappa pe", pe, 0.5)
    expect("negative kappa", kappa if kappa is not None else float("nan"), -1.0)
    expect("negative kappa macro-F1", macro_f1(per_class(mine, theirs)), 0.0)

    # 5. both labellers single-class: no kappa, recorded as 0.0
    _, _, kappa = cohen_kappa(["A", "A"], ["A", "A"])
    if kappa is not None:
        raise SelfTestError(f"self-test degenerate kappa: got {kappa!r}, expected None")
    checks.append("degenerate kappa")

    # 6. percentile with linear interpolation
    expect("percentile 50", percentile([1.0, 2.0, 3.0, 4.0], 50.0), 2.5)
    expect("percentile 2.5", percentile([1.0, 2.0, 3.0, 4.0], 2.5), 1.075)

    print(
        f"self-test: {len(checks)} checks pass "
        "(binary kappa 0.4000, three-class kappa 0.4118, "
        "one-sided-class macro-F1 0.4286, negative kappa -1.0000, "
        "degenerate kappa, percentile)"
    )


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if "--if-available" in sys.argv[1:]:
        missing = [
            file_name
            for _, file_name, _, _, _, _ in HAND_SETS
            if not (HAND_DIR / file_name).is_file()
        ]
        if missing:
            print(f"SKIP: hand labels not complete: {', '.join(missing)}")
            return 0
    try:
        self_test()
    except SelfTestError as exc:
        print(f"ERROR: {exc}; nothing written", file=sys.stderr)
        return 1

    problems: list[str] = []
    try:
        model, _ = load_model(LABELS_PATH)
        hand: dict[str, list[tuple[str, dict[str, str]]]] = {}
        for name, file_name, id_column, kind, rows, _ in HAND_SETS:
            hand[name] = load_hand(name, file_name, id_column, kind, rows)
        sets = build_sets(model, hand)
    except InputError as exc:
        problems = exc.messages
    if problems:
        print(f"ERROR: {len(problems)} problem(s); no file written", file=sys.stderr)
        for problem in problems:
            print(f"  - {problem}", file=sys.stderr)
        return 1

    results = compute(sets, model)

    print()
    for set_name in SET_ORDER:
        for field in FIELDS:
            row = results[set_name][field]
            shown = row["verdict"] or "-"
            print(
                f"  {set_name:<7} {field:<13} n={row['n']:<4} "
                f"{pct(row['agreements'], row['n']):<18} "
                f"kappa {fmt(row['kappa'])} "
                f"[{fmt(row['ci_lo'])}-{fmt(row['ci_hi'])}] "
                f"macro-F1 {fmt(row['macro_f1'])}  {shown}"
            )
    print()
    overall = overall_verdict(results)
    print(
        "R3 all200: "
        + ", ".join(
            f"{field} {results[R3_SET][field]['verdict']}"
            for field in ("type", "difficulty")
        )
        + f" -> {overall}"
    )
    undefined = sum(
        results[set_name][field]["boot_undefined"]
        for set_name in SET_ORDER
        for field in FIELDS
    )
    print(f"bootstrap: {BOOT_REPS} resamples per set, seed {BOOT_SEED}, "
          f"{undefined} undefined replicate(s) in total")
    print()

    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    write_csv(results)
    print(f"Wrote {display_path(OUT_CSV)}")
    OUT_MD.write_text(render(results, sets, model), encoding="utf-8", newline="\n")
    print(f"Wrote {display_path(OUT_MD)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
