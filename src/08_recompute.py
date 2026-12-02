"""08_recompute.py - independent check of the headline result.

Written by Claude (chat), not by the OpenCode agent; it shares no code with
src/04_target_mix.py, src/05_decks.py or src/06_score.py.

Reads:  config.json, derived/labels.csv, derived/items.csv,
        derived/coverage.csv, results/decks/round_<exam>.csv
Writes: results/headline_check.csv

Checks, per round (held-out exam = one of the exams, building exams = the
others):
 1. Deck rule: the weighted deck in 05's file follows plan.md - every card has
    >= 1 copy, each cell's total equals (cards in cell + its quota of the
    extra copies), quotas from pooled building-exam point shares with the
    card-less cells passed on in proportion, largest remainder; inside a cell
    copies differ by at most 1. Unweighted = the configured copies per card.
    Every deck = that same total.
 2. Score: E and delta for weighted vs unweighted, base rates, held-out exam,
    recomputed here from the deck file and coverage.csv.
 3. R1 (mean delta > 0 and > 0 in enough rounds) and R2.b (weighted mean
    beats enough placebo means), recomputed.
 4. Compares the deltas with the values 06 wrote to results/scores.csv,
    rounded to 3 decimals; tolerance 0.001 pp.
Standard library only.
"""
import csv
import json
import math
import sys
from pathlib import Path

from course_paths import ROOT, course_root, load_config
COURSE_NAME, COURSE_ROOT = course_root()
TOL = 0.001
SCORES_CSV = COURSE_ROOT / "results" / "scores.csv"

problems = []


def fail(msg):
    problems.append(msg)
    print("  PROBLEM:", msg)


def first_fields(path, n, encoding="utf-8-sig"):
    """Read a CSV keeping only the first n fields of each row (later free-text
    fields may contain unquoted commas; the fields used here come first)."""
    with open(path, newline="", encoding=encoding) as f:
        rows = list(csv.reader(f))
    header = [h.strip() for h in rows[0][:n]]
    return header, [r[:n] for r in rows[1:] if r]


def read_06(scores_path):
    """06's base/held-out/headline deltas and its placebo-beat count."""
    with open(scores_path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise SystemExit(f"{scores_path}: no rows")
    reported, weighted, placebo = {}, {}, {}
    for row in rows:
        if (row["sample"] != "held_out" or row["rate_set"] != "base"
                or row["run"] != "headline"):
            continue
        delta = float(row["delta_pp"])
        if row["deck"] == "weighted":
            reported[row["held_out"]] = round(delta, 3)
            weighted[row["held_out"]] = delta
        elif row["deck"].startswith("placebo_"):
            placebo.setdefault(row["deck"], []).append(delta)
    if not reported:
        raise SystemExit(f"{scores_path}: no weighted held-out rows")
    means = [sum(v) / len(v) for v in placebo.values()]
    weighted_mean = sum(weighted.values()) / len(weighted)
    beats = sum(1 for m in means if m < weighted_mean - 1e-12)
    return reported, beats


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    cfg = load_config(COURSE_ROOT)
    exams = cfg.get("exam_ids") or list(cfg["course"]["exams"])
    per_card = cfg["copies_per_card_unweighted"]
    r_basic, r_adv = cfg["memory_rates"]["base"]
    REPORTED_06, REPORTED_06_BEATS = read_06(SCORES_CSV)

    # labels: id, kind, type, difficulty are the first 4 columns
    h, rows = first_fields(COURSE_ROOT / "derived/labels.csv", 4)
    assert h == ["id", "kind", "type", "difficulty"], h
    card_cell, item_cell = {}, {}
    for i, k, t, d in rows:
        (card_cell if k == "card" else item_cell)[i] = (t, d)
    print(f"labels: {len(rows)} rows, {len(card_cell)} cards, {len(item_cell)} exam items")

    # items: item_id, exam, points
    with open(COURSE_ROOT / "derived/items.csv", newline="", encoding="utf-8-sig") as f:
        items = {r["item_id"]: (r["exam"], float(r["points"])) for r in csv.DictReader(f)}
    print(f"items: {len(items)} rows, {sum(p for _, p in items.values())} points")
    assert set(items) == set(item_cell), "items.csv and labels.csv items differ"

    # coverage: item_id, coverage, needs, covered, card_ids (first 5 columns)
    h, rows = first_fields(COURSE_ROOT / "derived/coverage.csv", 5)
    assert h == ["item_id", "coverage", "needs", "covered", "card_ids"], h
    cov = {}
    for iid, level, needs, covered, ids in rows:
        cards = [c.strip() for c in ids.split(";") if c.strip()]
        cov[iid] = (level, int(needs), int(covered), cards)
    assert set(cov) == set(items), "coverage.csv and items.csv items differ"
    print(f"coverage: {len(cov)} rows")

    cells = sorted({c for c in card_cell.values()})
    n_in = {c: sum(1 for v in card_cell.values() if v == c) for c in cells}
    print("cards per cell:", {f"{t}/{d}": n for (t, d), n in n_in.items()})
    n_cards = len(card_cell)
    total_copies = per_card * n_cards
    extra = total_copies - n_cards
    print(f"config: exams {exams}, {total_copies} copies, base r {r_basic}/{r_adv}")

    def prob(iid, deck):
        level, needs, covered, cards = cov[iid]
        if level == "none":
            return 0.0
        p = 1.0
        for c in cards:
            r = r_adv if card_cell[c][1] == "advanced" else r_basic
            p *= 1 - (1 - r) ** deck[c]
        return p if level == "full" else (covered / needs) * p

    out, deltas, placebo_deltas = [], [], {}
    for exam in exams:
        print(f"\nround: held out {exam}")
        # 1. deck file
        with open(COURSE_ROOT / f"results/decks/round_{exam}.csv", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            deck_names = [c for c in reader.fieldnames if c not in ("card_id", "cell")]
            decks = {d: {} for d in deck_names}
            for row in reader:
                for d in deck_names:
                    decks[d][row["card_id"]] = int(row[d])
        if set(decks["weighted"]) != set(card_cell):
            fail(f"{exam}: deck cards differ from labels.csv cards")
        for d, dk in decks.items():
            if sum(dk.values()) != total_copies:
                fail(f"{exam}: deck {d} totals {sum(dk.values())}")
        if any(v != per_card for v in decks["unweighted"].values()):
            fail(f"{exam}: unweighted deck is not {per_card} copies per card")

        # weighted deck rule, from my own target shares
        pts = {}
        for iid, (ex, p) in items.items():
            if ex != exam:
                pts[item_cell[iid]] = pts.get(item_cell[iid], 0.0) + p
        share = {c: pts.get(c, 0.0) for c in cells}  # cells that have cards
        s = sum(share.values())
        raw = {c: share[c] / s * extra for c in cells}
        quota = {c: math.floor(v) for c, v in raw.items()}
        left = extra - sum(quota.values())
        for c in sorted(cells, key=lambda c: -(raw[c] - quota[c]))[:left]:
            quota[c] += 1
        w = decks["weighted"]
        for c in cells:
            got = [w[k] for k, v in card_cell.items() if v == c]
            want_total = n_in[c] + quota[c]
            ok = sum(got) == want_total and min(got) >= 1 and max(got) - min(got) <= 1
            print(f"  {c[0]}/{c[1]}: file {sum(got)}, mine {want_total}, "
                  f"copies per card {min(got)}-{max(got)}  {'ok' if ok else 'MISMATCH'}")
            if not ok:
                fail(f"{exam}: weighted cell {c} differs from the plan rule")

        # 2. score
        held = [i for i, (ex, _) in items.items() if ex == exam]
        tot = sum(items[i][1] for i in held)
        E = {d: sum(items[i][1] * prob(i, decks[d]) for i in held) for d in deck_names}
        delta = 100 * (E["weighted"] - E["unweighted"]) / tot
        deltas.append(delta)
        for d in deck_names:
            if d.startswith("placebo_"):
                placebo_deltas.setdefault(d, []).append(100 * (E[d] - E["unweighted"]) / tot)
        diff = delta - REPORTED_06[exam]
        print(f"  E weighted {E['weighted']:.3f}, unweighted {E['unweighted']:.3f}, "
              f"total {tot}, delta {delta:.3f} pp (06: {REPORTED_06[exam]:.3f}, diff {diff:+.4f})")
        if abs(diff) > TOL:
            fail(f"{exam}: delta {delta:.3f} vs 06 {REPORTED_06[exam]:.3f}")
        out.append([exam, f"{E['weighted']:.6f}", f"{E['unweighted']:.6f}", tot,
                    f"{delta:.6f}", REPORTED_06[exam], f"{diff:.6f}"])

    # 3. verdicts
    mean = sum(deltas) / len(deltas)
    pos = sum(1 for d in deltas if d > 0)
    r1 = mean > 0 and pos >= math.ceil(2 / 3 * len(exams))
    pmeans = [sum(v) / len(v) for v in placebo_deltas.values()]
    beats = sum(1 for m in pmeans if m < mean)
    r2b = beats >= math.ceil(0.95 * len(pmeans))
    print(
        f"\nmean delta {mean:.3f} pp, positive {pos}/{len(exams)} -> "
        f"R1 {'MET' if r1 else 'NOT MET'}"
    )
    print(f"weighted beats {beats}/{len(pmeans)} placebo means -> R2.b {'MET' if r2b else 'NOT MET'}"
          f" (06: {REPORTED_06_BEATS})")
    if beats != REPORTED_06_BEATS:
        fail(f"beats {beats} vs 06 {REPORTED_06_BEATS}")

    with open(COURSE_ROOT / "results/headline_check.csv", "w", newline="", encoding="utf-8") as f:
        wr = csv.writer(f, lineterminator="\n")
        wr.writerow(["held_out", "E_weighted", "E_unweighted", "total_points",
                     "delta_pp_08", "delta_pp_06", "diff"])
        wr.writerows(out)
        wr.writerow(["mean", "", "", "", f"{mean:.6f}", "", ""])
        wr.writerow(["R1", "", "", "", "MET" if r1 else "NOT MET", "", ""])
        wr.writerow(["R2.b beats", "", "", "", beats, REPORTED_06_BEATS, ""])
    print("Wrote results/headline_check.csv")
    print(f"\n08 RESULT: {'PASS - 06 reproduced' if not problems else f'FAIL - {len(problems)} problem(s)'}")
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
