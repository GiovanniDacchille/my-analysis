"""12_key_comparison: compare one course's agent outputs with an answer key (descriptive, no bar).

Written by Claude (chat) on 12/02/2026 for V2-B, after the run, to score the synthetic
course QST101 (courses/qst101b/) against the key made with ChatGPT. Run it only on a
course that has such a key; Data 100 has none (its check is the hand labels, 07/07b).

Key format (CSV): exam,question,part,points,type,difficulty,covered_by
covered_by is "none" or "LectureNN slide S" entries separated by ";".
Item id = <exam>_q<question>_<part>, the same ids as derived/items.csv.

Reads derived/items.csv, labels.csv, coverage.csv, cards.csv and shortlist.csv.
Writes results/key_comparison.md. Uses no randomness.

Usage: uv run python src/12_key_comparison.py --course qst101b --key courses/qst101b/hand/answer_key.csv
"""
import argparse, collections, csv, re, sys
from pathlib import Path


def read(p):
    with open(p, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def kappa(a, b):
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    pe = sum((a.count(c) / n) * (b.count(c) / n) for c in set(a) | set(b))
    return po, ((po - pe) / (1 - pe) if pe < 1 else float("nan"))


def key_slides(text):
    out = set()
    for s in text.split(";"):
        m = re.match(r"\s*Lecture\s*(\d+)\s+slide\s+(\d+)\s*$", s, re.I)
        if m:
            out.add((f"L{int(m.group(1)):02d}", int(m.group(2))))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--course", required=True)
    ap.add_argument("--key", required=True)
    a = ap.parse_args()
    base = Path("courses") / a.course
    key = {f"{r['exam']}_q{r['question']}_{r['part']}": r for r in read(a.key)}
    items = {r["item_id"]: r for r in read(base / "derived/items.csv")}
    lab = {r["id"]: r for r in read(base / "derived/labels.csv")}
    cov = {r["item_id"]: r for r in read(base / "derived/coverage.csv")}
    cards = {r["card_id"]: r for r in read(base / "derived/cards.csv")}
    short = collections.defaultdict(set)
    for r in read(base / "derived/shortlist.csv"):
        short[r["item_id"]].add(r["card_id"])

    missing = sorted(set(key) - set(items))
    extra = sorted(set(items) - set(key))
    if missing or extra:
        sys.exit(f"ids differ: missing in items {missing}, not in key {extra}")
    ids = sorted(key)
    n = len(ids)
    L = [f"# Agent outputs vs answer key: {a.course}", "",
         "Descriptive, no bar. The key is one judgement (made with another model), not the truth.", "",
         f"Items: {n}; ids identical in items.csv and the key.", ""]
    pts = sum(float(items[i]["points"]) == float(key[i]["points"]) for i in ids)
    L.append(f"Points per item (02_split_items vs key): {pts}/{n} the same.")
    L.append("")
    L.append("## Labeller (exam items)")
    L.append("")
    L.append("| field | agree | share | kappa |")
    L.append("|---|---|---|---|")
    diffs = []
    for f in ("type", "difficulty"):
        k_ = [key[i][f] for i in ids]; m_ = [lab[i][f] for i in ids]
        po, kp = kappa(k_, m_)
        L.append(f"| {f} | {sum(x == y for x, y in zip(k_, m_))}/{n} | {po:.3f} | {kp:.3f} |")
        for i in ids:
            if key[i][f] != lab[i][f]:
                diffs.append(f"- {i}: {f} key {key[i][f]}, model {lab[i][f]} (steps {lab[i]['steps']})")
    L.append("")
    L.append("Confusion (key → model):")
    for f in ("type", "difficulty"):
        c = collections.Counter((key[i][f], lab[i][f]) for i in ids)
        L.append(f"- {f}: " + ", ".join(f"{x}→{y} {v}" for (x, y), v in sorted(c.items())))
    L.append("")
    L.append("Disagreements:")
    L += diffs or ["- none"]
    L.append("")
    L.append("## Examiner (coverage)")
    L.append("")
    kc = ["none" if key[i]["covered_by"].strip().lower() == "none" else "covered" for i in ids]
    mc = ["none" if cov[i]["coverage"] == "none" else "covered" for i in ids]
    po, kp = kappa(kc, mc)
    L.append(f"Covered or not (the key has no full/partial): {sum(x == y for x, y in zip(kc, mc))}/{n} agree, kappa {kp:.3f}.")
    c = collections.Counter((kc[j], cov[i]["coverage"]) for j, i in enumerate(ids))
    L.append("Key → examiner: " + ", ".join(f"{x}→{y} {v}" for (x, y), v in sorted(c.items())) + ".")
    L.append("")
    hit = tot = 0; rows = []
    for j, i in enumerate(ids):
        ks = key_slides(key[i]["covered_by"])
        if kc[j] == "covered" and mc[j] == "covered":
            cs = set()
            for cid in re.split(r"[;, ]+", cov[i]["card_ids"]):
                if cid in cards:
                    for s in cards[cid]["slides"].split(";"):
                        if s.strip().isdigit():
                            cs.add((cards[cid]["lecture"], int(s)))
            tot += 1
            if ks & cs:
                hit += 1
            else:
                rows.append(f"- {i}: key slides {sorted(ks)}, cited cards' slides {sorted(cs)}")
    L.append(f"Where both say covered, the cited cards come from a key slide in {hit}/{tot} items.")
    L += rows
    L.append("")
    L.append("Items the key covers but the examiner judged none, with the shortlist check:")
    any_ = False
    for j, i in enumerate(ids):
        if kc[j] == "covered" and mc[j] == "none":
            any_ = True
            ks = key_slides(key[i]["covered_by"])
            kcards = sorted(cid for cid, cr in cards.items()
                            if any((cr["lecture"], int(s)) in ks for s in cr["slides"].split(";") if s.strip().isdigit()))
            inshort = sorted(set(kcards) & short[i])
            L.append(f"- {i}: cards from the key slides {kcards}; of these in the item's shortlist: {inshort or 'none'}")
    if not any_:
        L.append("- none")
    L.append("")
    L.append("## Card labels (no key for cards)")
    L.append("")
    ct = collections.Counter(r["type"] for r in lab.values() if r["kind"] != "exam_item")
    cd = collections.Counter(r["difficulty"] for r in lab.values() if r["kind"] != "exam_item")
    L.append(f"Cards: {sum(ct.values())}; type " + ", ".join(f"{k} {v}" for k, v in sorted(ct.items()))
             + "; difficulty " + ", ".join(f"{k} {v}" for k, v in sorted(cd.items())) + ".")
    out = base / "results/key_comparison.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(L))
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
