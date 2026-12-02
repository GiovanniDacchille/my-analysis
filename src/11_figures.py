"""11_figures.py - the figures for the write-up.

Added on 12/02/2026, after the results were known; it only draws what the
results files already hold. Written by Claude (chat), not by an OpenCode agent.

Reads:
  results/scores.csv              delta per round, deck, rate set, run, sample (06)
  results/type_mix.csv            cards and exam points by type (10)
  hand/hand_labels_cards_me.csv
                                  my type labels on the random card sample (optional;
                                  without it fig3 has two series)
  derived/coverage.csv, derived/items.csv
                                  for the ceiling per exam (same rule as 06)
Writes (results/):
  fig1_delta_by_round.png         held-out delta per round: weighted, type-only, no-floor,
                                  and the range of the random decks
  fig2_placebo_means.png          the random decks' mean delta over the rounds, weighted marked
  fig3_cards_vs_exam_types.png    share of cards vs share of exam points by type
  fig4_score_and_ceiling.png      expected score per exam: unweighted, weighted, ceiling
All on the base memory rates (0.6 / 0.3), headline run, held-out exam.
Every title is neutral or computed from the data ("k of n" counts); no fixed
claim about which deck or label wins.
"""
import csv
import math
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from course_paths import ROOT, course_root, load_config
COURSE_NAME, COURSE_ROOT = course_root()
OUT = COURSE_ROOT / "results"

# reference palette (dataviz skill, light mode): first three categorical slots
S1, S2, S3 = "#257de0", "#f47230", "#00b894"
INK, INK2, GRID, BAND = "#191919", "#666666", "#e6e6e6", "#c9c9c9"

plt.rcParams.update({
    "font.size": 10, "axes.edgecolor": INK2, "axes.labelcolor": INK, "text.color": INK,
    "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False,
    "axes.spines.right": False, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8,
    "axes.axisbelow": True, "figure.dpi": 150, "savefig.bbox": "tight",
})


def read_scores():
    with open(OUT / "scores.csv", newline="", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f)
                if r["sample"] == "held_out" and r["rate_set"] == "base" and r["run"] == "headline"]
    print(f"scores.csv: {len(rows)} rows kept (held_out, base, headline)")
    return rows


def wilson(k, n, z=1.96):
    p = k / n
    c = (p + z * z / (2 * n)) / (1 + z * z / n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return 100 * (c - h), 100 * (c + h)


def fig1(rows):
    rounds = sorted({(int(r["round_index"]), r["held_out"]) for r in rows})
    by = defaultdict(dict)
    plac = defaultdict(list)
    for r in rows:
        k = int(r["round_index"])
        if r["deck_kind"] == "placebo":
            plac[k].append(float(r["delta_pp"]))
        else:
            by[r["deck"]][k] = float(r["delta_pp"])
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    xs = list(range(len(rounds)))
    for x, (k, _) in zip(xs, rounds):
        v = sorted(plac[k])
        ax.vlines(x, v[0], v[-1], color=BAND, linewidth=10, zorder=1)
        ax.hlines(statistics.median(v), x - 0.18, x + 0.18, color=INK2, linewidth=1.5, zorder=2)
    for deck, col, mk, lab, dx in (("weighted", S1, "o", "weighted (headline)", -0.12),
                                    ("weighted_type", S2, "s", "weighted by type only (d)", 0.0),
                                    ("weighted_nofloor", S3, "D", "no 1-copy floor (e)", 0.12)):
        ax.scatter([x + dx for x in xs], [by[deck][k] for k, _ in rounds], s=42, color=col, marker=mk,
                   edgecolor="white", linewidth=1.2, zorder=3, label=lab)
    ax.axhline(0, color=INK, linewidth=1)
    ax.set_xticks(xs, [f"{e}\n(round {k})" for k, e in rounds])
    ax.set_ylabel("Δ vs unweighted deck (percentage points\nof the held-out exam)")
    named = ("weighted", "weighted_type", "weighted_nofloor")
    total_results = len(named) * len(rounds)
    below = sum(1 for deck in named for k, _ in rounds if by[deck][k] < 0)
    ax.set_title(
        f"Weighted decks vs unweighted: {below} of {total_results} round results below zero",
        loc="left", fontsize=11,
    )
    n_placebo = len({r["deck"] for r in rows if r["deck_kind"] == "placebo"})
    ax.scatter([], [], marker="s", s=60, color=BAND,
               label=f"{n_placebo} random decks: range (bar), median (line)")
    ax.legend(frameon=False, fontsize=8.5, loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=2)
    fig.savefig(OUT / "fig1_delta_by_round.png")
    plt.close(fig)
    print("Wrote results/fig1_delta_by_round.png")


def fig2(rows):
    per = defaultdict(list)
    w = []
    for r in rows:
        if r["deck_kind"] == "placebo":
            per[r["deck"]].append(float(r["delta_pp"]))
        elif r["deck"] == "weighted":
            w.append(float(r["delta_pp"]))
    means = [statistics.mean(v) for v in per.values()]
    wm = statistics.mean(w)
    beats = sum(1 for m in means if m < wm)
    print(f"fig2: {len(means)} random decks, weighted mean {wm:.3f}, beats {beats}")
    fig, ax = plt.subplots(figsize=(7.5, 3.8))
    ax.hist(means, bins=20, color=BAND, edgecolor="white", linewidth=2)
    ax.axvline(wm, color=S1, linewidth=2)
    ax.axvline(0, color=INK, linewidth=1)
    ax.text(wm, ax.get_ylim()[1] * 0.95, f"  weighted deck: {wm:.2f} pp\n  beats {beats} of {len(means)} random decks",
            color=INK, va="top", fontsize=9)
    ax.text(0, ax.get_ylim()[1] * 0.95, " unweighted = 0", color=INK2, va="top", fontsize=9)
    ax.set_xlabel(f"Mean Δ over the {len(w)} rounds (percentage points)")
    ax.set_ylabel("Random decks")
    below_zero = sum(1 for m in means if m < 0)
    ax.set_title(
        f"Random-deck means: {below_zero} of {len(means)} below zero; "
        f"weighted deck beats {beats} of {len(means)}",
        loc="left", fontsize=10.5,
    )
    fig.savefig(OUT / "fig2_placebo_means.png")
    plt.close(fig)
    print("Wrote results/fig2_placebo_means.png")


def fig3():
    with open(OUT / "type_mix.csv", newline="", encoding="utf-8") as f:
        mix = [r for r in csv.DictReader(f) if r["scope"] == "all" and r["dimension"] == "type"]
    mix = {r["value"]: r for r in mix}
    order = ["recall", "compute", "code"]
    hand_path = COURSE_ROOT / "hand/hand_labels_cards_me.csv"
    hand = Counter()
    if hand_path.is_file():
        with open(hand_path, newline="", encoding="utf-8-sig") as f:
            hand = Counter(r["type"] for r in csv.DictReader(f))
    n = sum(hand.values())
    hand_ok = n > 0

    exam_cc = sum(
        float(mix[t]["exam_points_pct"]) for t in ("compute", "code") if t in mix
    )
    model_recall = float(mix["recall"]["cards_pct"]) if "recall" in mix else 0.0

    def mix_pct(value: str, field: str) -> float:
        return float(mix[value][field]) if value in mix else 0.0

    fig, ax = plt.subplots(figsize=(7.5, 4))
    xs = range(len(order))
    if hand_ok:
        wdt = 0.26
        series = (("% of exam points", [mix_pct(t, "exam_points_pct") for t in order], S1, -wdt),
                  ("% of cards, model labels", [mix_pct(t, "cards_pct") for t in order], S2, 0),
                  (f"% of cards, my labels ({n} random cards, 95% CI)", [100 * hand[t] / n for t in order], S3, wdt))
        lo_hi = [wilson(hand[t], n) for t in order]
        for lab, vals, col, dx in series:
            bars = ax.bar([x + dx for x in xs], vals, width=wdt - 0.03, color=col, label=lab)
            for j, (b, v) in enumerate(zip(bars, vals)):
                top = lo_hi[j][1] if dx > 0 else v
                ax.text(b.get_x() + b.get_width() / 2, top + 1.5, f"{v:.0f}", ha="center", fontsize=8.5, color=INK)
        ax.errorbar([x + wdt for x in xs], [100 * hand[t] / n for t in order],
                    yerr=[[100 * hand[t] / n - lo for t, (lo, hi) in zip(order, lo_hi)],
                          [hi - 100 * hand[t] / n for t, (lo, hi) in zip(order, lo_hi)]],
                    fmt="none", ecolor=INK2, capsize=3, linewidth=1)
        hand_recall = 100 * hand["recall"] / n
        title = (
            f"Exam compute+code {exam_cc:.0f}%; model cards recall {model_recall:.0f}%; "
            f"my labels recall {hand_recall:.0f}%"
        )
    else:
        wdt = 0.32
        series = (("% of exam points", [mix_pct(t, "exam_points_pct") for t in order], S1, -wdt / 2),
                  ("% of cards, model labels", [mix_pct(t, "cards_pct") for t in order], S2, wdt / 2))
        for lab, vals, col, dx in series:
            bars = ax.bar([x + dx for x in xs], vals, width=wdt - 0.04, color=col, label=lab)
            for b, v in zip(bars, vals):
                ax.text(b.get_x() + b.get_width() / 2, v + 1.5, f"{v:.0f}", ha="center", fontsize=8.5, color=INK)
        title = f"Exam compute+code {exam_cc:.0f}%; model cards recall {model_recall:.0f}%"
    ax.set_xticks(list(xs), order)
    ax.set_ylabel("Percent")
    ax.set_ylim(0, 100)
    ax.set_title(title, loc="left", fontsize=10)
    ax.legend(frameon=False, fontsize=8.5)
    fig.savefig(OUT / "fig3_cards_vs_exam_types.png")
    plt.close(fig)
    print("Wrote results/fig3_cards_vs_exam_types.png")


def fig4(rows):
    with open(COURSE_ROOT / "derived/items.csv", newline="", encoding="utf-8-sig") as f:
        items = {r["item_id"]: (r["exam"], float(r["points"])) for r in csv.DictReader(f)}
    with open(COURSE_ROOT / "derived/coverage.csv", newline="", encoding="utf-8-sig") as f:
        cov = {r[0]: r[1:4] for r in list(csv.reader(f))[1:] if r}
    ceil, tot = Counter(), Counter()
    for i, (e, p) in items.items():
        level, needs, covered = cov[i]
        tot[e] += p
        if level == "full":
            ceil[e] += p
        elif level == "partial":
            ceil[e] += p * int(covered) / int(needs)
    rounds = sorted({(int(r["round_index"]), r["held_out"]) for r in rows})
    e_pct = {(r["held_out"], r["deck"]): float(r["E_pct"]) for r in rows if r["deck"] in ("unweighted", "weighted")}
    fig, ax = plt.subplots(figsize=(7.5, 4))
    xs = range(len(rounds))
    wdt = 0.26
    series = (("expected score, unweighted deck", [e_pct[(e, "unweighted")] for _, e in rounds], S1, -wdt),
              ("expected score, weighted deck", [e_pct[(e, "weighted")] for _, e in rounds], S2, 0),
              ("ceiling: every card remembered", [100 * ceil[e] / tot[e] for _, e in rounds], S3, wdt))
    for lab, vals, col, dx in series:
        bars = ax.bar([x + dx for x in xs], vals, width=wdt - 0.03, color=col, label=lab)
        for b, v in zip(bars, vals):
            ax.text(b.get_x() + b.get_width() / 2, v + 1, f"{v:.0f}", ha="center", fontsize=8, color=INK)
    for _, e in rounds:
        print(f"  {e}: ceiling {100 * ceil[e] / tot[e]:.1f}%, unweighted {e_pct[(e, 'unweighted')]:.1f}%, "
              f"weighted {e_pct[(e, 'weighted')]:.1f}%")
    ax.set_xticks(list(xs), [e for _, e in rounds])
    ax.set_ylabel("Percent of the exam's points")
    ax.set_ylim(0, 100)
    cl = [100 * ceil[e] / tot[e] for _, e in rounds]
    ax.set_title(f"Ceiling per exam: {min(cl):.0f}-{max(cl):.0f}% of points", loc="left", fontsize=11)
    ax.legend(frameon=False, fontsize=8.5, loc="upper right")
    fig.savefig(OUT / "fig4_score_and_ceiling.png")
    plt.close(fig)
    print("Wrote results/fig4_score_and_ceiling.png")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    rows = read_scores()
    fig1(rows)
    fig2(rows)
    fig3()
    fig4(rows)


if __name__ == "__main__":
    main()
