"""10_value_summary.py - what the pipeline gives a student, in numbers.

Exploratory: added on 12/02/2026 after the main results (R1-R4) were known.
It tests nothing and has no pass bar. Written by Claude (chat), not by an
OpenCode agent.

Reads:
  config.json                     exam ids
  derived/labels.csv         type and difficulty of every card and exam item
  derived/items.csv          points per exam item
  derived/cards.csv          cards per lecture
  results/card_check_sample.md    my verdicts on the card check sample (optional)
  results/agreement.csv           kappas of the model labels against my hand labels (optional)
  hand/hand_labels_cards_me.csv
                                  my labels on the random card sample (optional; used only
                                  when the agreement file is also present)
  course.json session_logs    optional, read-only; the card-writer sessions
                                  (index.csv + *.json), relative to the course folder.
                                  Without the key the time section is skipped.
Writes:
  results/type_mix.csv            cards vs exam points, by type and by difficulty
  results/value_summary.md        the summary below, every number from these files

The hand-label columns and the kappa sentence are written only when both hand and
agreement files exist. Without them the summary reports model labels only and says
"model labels not checked against a human". Interpretive sentences give computed
counts, never a fixed claim about which labels are better.

Definitions:
  - Exam points share = points of exam items with that label / all exam points,
    pooled over every exam in config.json (and per exam in type_mix.csv).
  - Card-writer production run = card-writer sessions on the model
    deepseek-v4.1-flash (1017) that wrote cards for one lecture; the earlier
    Flash Free sessions were tests and are counted separately.
    Session time = last message finished - first message started.
Standard library only.
"""
import csv
import json
import math
import re
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

from course_paths import ROOT, course_root, load_config
COURSE_NAME, COURSE_ROOT = course_root()


def first_fields(path, n):
    """CSV rows keeping only the first n fields (free text may follow)."""
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    return [h.strip() for h in rows[0][:n]], [r[:n] for r in rows[1:] if r]


def wilson(k, n, z=1.96):
    """95% Wilson interval for a share k/n, in percent."""
    if not n:
        return 0.0, 0.0
    p = k / n
    c = (p + z * z / (2 * n)) / (1 + z * z / n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return 100 * (c - h), 100 * (c + h)


def pct(a, b):
    return 100.0 * a / b if b else 0.0


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    cfg = load_config(COURSE_ROOT)
    exams = cfg.get("exam_ids") or list(cfg["course"]["exams"])

    # labels
    h, rows = first_fields(COURSE_ROOT / "derived/labels.csv", 4)
    assert h == ["id", "kind", "type", "difficulty"], h
    card, item = {}, {}
    for i, k, t, d in rows:
        (card if k == "card" else item)[i] = (t, d)
    print(f"labels.csv: {len(rows)} rows, {len(card)} cards, {len(item)} exam items")

    # items
    with open(COURSE_ROOT / "derived/items.csv", newline="", encoding="utf-8-sig") as f:
        items = {r["item_id"]: (r["exam"], float(r["points"])) for r in csv.DictReader(f)}
    assert set(items) == set(item), "items.csv and labels.csv exam items differ"
    total = sum(p for _, p in items.values())
    print(f"items.csv: {len(items)} items, {total} points, exams {sorted({e for e, _ in items.values()})}")

    types = sorted({t for t, _ in list(card.values()) + list(item.values())})
    diffs = sorted({d for _, d in list(card.values()) + list(item.values())})

    out_rows = []
    for dim, values, idx in (("type", types, 0), ("difficulty", diffs, 1)):
        for v in values:
            n_cards = sum(1 for lab in card.values() if lab[idx] == v)
            out_rows.append({"scope": "all", "dimension": dim, "value": v,
                             "cards": n_cards, "cards_pct": f"{pct(n_cards, len(card)):.1f}",
                             "exam_items": sum(1 for lab in item.values() if lab[idx] == v),
                             "exam_points": sum(p for i, (e, p) in items.items() if item[i][idx] == v),
                             "exam_points_pct": f"{pct(sum(p for i, (e, p) in items.items() if item[i][idx] == v), total):.1f}"})
            for ex in exams:
                ex_total = sum(p for e, p in items.values() if e == ex)
                ex_pts = sum(p for i, (e, p) in items.items() if e == ex and item[i][idx] == v)
                out_rows.append({"scope": ex, "dimension": dim, "value": v, "cards": "", "cards_pct": "",
                                 "exam_items": sum(1 for i, (e, _) in items.items() if e == ex and item[i][idx] == v),
                                 "exam_points": ex_pts, "exam_points_pct": f"{pct(ex_pts, ex_total):.1f}"})
    with open(COURSE_ROOT / "results/type_mix.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(out_rows)
    print(f"Wrote results/type_mix.csv ({len(out_rows)} rows)")

    # my hand labels on the random card sample, and the kappas from 07.
    # Both are optional: without them the summary reports model labels only.
    hand_path = COURSE_ROOT / "hand/hand_labels_cards_me.csv"
    agreement_path = COURSE_ROOT / "results/agreement.csv"
    card_check_path = COURSE_ROOT / "results/card_check_sample.md"
    hand_available = hand_path.is_file() and agreement_path.is_file()
    hand: list[dict] = []
    hand_type: Counter = Counter()
    hand_diff: Counter = Counter()
    model_on_hand: Counter = Counter()
    kappa: dict[tuple[str, str], dict] = {}
    if hand_available:
        with open(hand_path, newline="", encoding="utf-8-sig") as f:
            hand = list(csv.DictReader(f))
        hand_type = Counter(r["type"] for r in hand)
        hand_diff = Counter(r["difficulty"] for r in hand)
        model_on_hand = Counter(card[r["card_id"]][0] for r in hand)
        print(f"hand_labels_cards_me.csv: {len(hand)} cards; mine {dict(hand_type)}; model on the same cards {dict(model_on_hand)}")
        with open(agreement_path, newline="", encoding="utf-8") as f:
            kappa = {(r["set"], r["field"]): r for r in csv.DictReader(f)}
    else:
        print("hand labels or results/agreement.csv missing; model labels only")

    # check 3
    verdicts: Counter = Counter()
    n_checked = 0
    if card_check_path.is_file():
        text = card_check_path.read_text(encoding="utf-8")
        verdicts = Counter(re.findall(r"^Verdict:\s*(\w+)", text, flags=re.M))
        n_checked = sum(verdicts.values())
        print(f"check 3: {n_checked} verdicts {dict(verdicts)}")
    else:
        print("check 3: results/card_check_sample.md missing; section skipped")

    # cards per lecture
    with open(COURSE_ROOT / "derived/cards.csv", newline="", encoding="utf-8-sig") as f:
        per_lecture = Counter(r["lecture"] for r in csv.DictReader(f))

    # card-writer sessions; optional, read-only, outside the course folder
    session_logs = cfg.get("session_logs")
    sessions = []
    if session_logs:
        sessions_dir = (COURSE_ROOT / session_logs).resolve()
        idx_path = sessions_dir / "index.csv"
        if not idx_path.is_file():
            raise SystemExit(
                f"error: session_logs is {session_logs!r} but {idx_path} is missing"
            )
        with open(idx_path, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if r["agent"] != "card-writer":
                    continue
                d = json.loads((sessions_dir / r["file"]).read_text(encoding="utf-8"))
                starts = [m["time"]["created"] for m in d["messages"] if "time" in m]
                ends = [m["time"].get("completed", m["time"]["created"]) for m in d["messages"] if "time" in m]
                sessions.append({"title": r["title"], "model": r["model"], "start": min(starts),
                                 "end": max(ends), "minutes": (max(ends) - min(starts)) / 60000})
        prod = [s for s in sessions if s["model"] == "deepseek-v4.1-flash"]
        tests = [s for s in sessions if s["model"] != "deepseek-v4.1-flash"]
        prod_models = sorted({s["model"] for s in prod})
        test_models = sorted({s["model"] for s in tests})
        model_min = sum(s["minutes"] for s in prod)
        span_min = (
            (max(s["end"] for s in prod) - min(s["start"] for s in prod)) / 60000
            if prod else 0.0
        )
        print(f"card-writer: {len(sessions)} sessions, {len(prod)} production "
              f"{model_min:.1f} min of session time, span {span_min:.1f} min; {len(tests)} test sessions")
    else:
        prod = []
        tests = []
        prod_models = []
        test_models = []
        model_min = 0.0
        span_min = 0.0
        print("card-writer: session_logs not set in course.json; time section skipped")

    # summary
    def row(dim, v):
        return next(r for r in out_rows if r["scope"] == "all" and r["dimension"] == dim and r["value"] == v)

    lines = [
        "# Value summary (exploratory)",
        "",
        "Made by `src/10_value_summary.py`. Added on 12/02/2026, after the main results were known; it tests nothing. "
        "Every number below comes from the files named in the script's docstring.",
        "",
        "## 1. Cards made from the slides vs what the exams ask",
        "",
        f"Cards: {len(card)}. Exam items: {len(item)} items, {total:g} points over {len(exams)} exams. "
        "All shares below use the model's labels (`labels.csv`).",
        "",
    ]
    if hand_available:
        lines += [
            "Model vs my hand labels (`results/agreement.csv`): exam items type kappa "
            f"{float(kappa[('exam120', 'type')]['kappa']):.2f} ({kappa[('exam120', 'type')]['pct_agreement']}% agree, n = {cfg['samples']['hand_exam']}); "
            f"cards type kappa {float(kappa[('cards80', 'type')]['kappa']):.2f} ({kappa[('cards80', 'type')]['pct_agreement']}% agree, n = {len(hand)}); "
            f"cards difficulty kappa {float(kappa[('cards80', 'difficulty')]['kappa']):.2f}.",
            "",
            f"| type | cards (model) | % of cards (model) | % of cards, my labels on {len(hand)} random cards [95% CI] | % of exam points (model) |",
            "|---|---|---|---|---|",
        ]
        for t in types:
            r = row("type", t)
            lo, hi = wilson(hand_type.get(t, 0), len(hand))
            lines.append(f"| {t} | {r['cards']} | {r['cards_pct']} | {pct(hand_type.get(t, 0), len(hand)):.1f} [{lo:.0f}-{hi:.0f}] | {r['exam_points_pct']} |")
        lines += ["", f"| difficulty | cards (model) | % of cards (model) | % of cards, my labels on {len(hand)} random cards [95% CI] | % of exam points (model) |",
                  "|---|---|---|---|---|"]
        for d in diffs:
            r = row("difficulty", d)
            lo, hi = wilson(hand_diff.get(d, 0), len(hand))
            lines.append(f"| {d} | {r['cards']} | {r['cards_pct']} | {pct(hand_diff.get(d, 0), len(hand)):.1f} [{lo:.0f}-{hi:.0f}] | {r['exam_points_pct']} |")
        lines += [
            "",
            f"On the same {len(hand)} cards the model's type counts are "
            + ", ".join(f"{k} {v}" for k, v in sorted(model_on_hand.items()))
            + "; my hand-label type counts are "
            + ", ".join(f"{k} {v}" for k, v in sorted(hand_type.items())) + ".",
            "",
        ]
    else:
        lines += [
            "**model labels not checked against a human**",
            "",
            "| type | cards (model) | % of cards (model) | % of exam points (model) |",
            "|---|---|---|---|",
        ]
        for t in types:
            r = row("type", t)
            lines.append(f"| {t} | {r['cards']} | {r['cards_pct']} | {r['exam_points_pct']} |")
        lines += ["", "| difficulty | cards (model) | % of cards (model) | % of exam points (model) |",
                  "|---|---|---|---|"]
        for d in diffs:
            r = row("difficulty", d)
            lines.append(f"| {d} | {r['cards']} | {r['cards_pct']} | {r['exam_points_pct']} |")
        lines += [""]

    lines += [
        "Per-exam shares are in `results/type_mix.csv`.",
        "",
        "## 2. Card quality (check 3)",
        "",
    ]
    if card_check_path.is_file():
        lines += [
            f"{n_checked} cards drawn at random (seed {cfg['seeds']['card_check']}) "
            "and checked by me against their slide: "
            + ", ".join(f"{k} {v}" for k, v in sorted(verdicts.items()))
            + " (`results/card_check_sample.md`; ok = matches the slide, outside = adds something the slide does not say, "
            "wrong = contradicts it).",
            "",
        ]
    else:
        lines += [
            "Not measured: `results/card_check_sample.md` is not present.",
            "",
        ]

    lines += [
        "## 3. Time to make the deck",
        "",
    ]
    if session_logs and prod:
        lines += [
            f"Production run: {len(prod)} card-writer sessions on "
            f"{', '.join(prod_models) if prod_models else 'no model recorded'}, "
            f"{sum(per_lecture.values())} cards from {len(per_lecture)} lecture files. "
            f"Session time {model_min:.0f} min in total (median {statistics.median(s['minutes'] for s in prod):.1f} min per session); "
            f"{span_min:.0f} min from the first session's start to the last one's end, my checks between lectures included. "
            f"Before that, {len(tests)} test sessions"
            + (f" on {', '.join(test_models)}" if test_models else "")
            + " (not counted).",
            "",
            "Not measured: how long writing the cards by hand would take. Any comparison with hand-writing is an assumption, not a result.",
            "",
        ]
    elif session_logs:
        lines += [
            "Not measured: `session_logs` is set, but no card-writer production session was found.",
            "",
        ]
    else:
        lines += [
            "Not measured: `session_logs` is not set in `course.json`, so the card-writer session times were not read.",
            "",
        ]
    (COURSE_ROOT / "results/value_summary.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print("Wrote results/value_summary.md")


if __name__ == "__main__":
    main()
