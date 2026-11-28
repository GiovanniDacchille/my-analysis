#!/usr/bin/env python
"""Split the converted exam Markdown into part-level items.

Run from the repository root with:

    uv run python src/02_split_items.py

Reads
-----
data/derived/exams/*.md   (6 question papers + 6 solution keys)

Writes
------
data/derived/items.csv

One row per part-level item: a part label with a point tag, e.g.
"(a) [2 Pts]" or "(i) [0.5 Pts]".  Question headers (question totals) and
the Honor Code are not items.

The question paper supplies the item text; the solution key supplies the
answer.  Answers are matched by (question number, part path), not by line
number, because the two PDFs paginate differently.

Answer text rules
-----------------
1. If the item's block in the solution key contains [ANSWER] ... [/ANSWER]
   blocks, their contents are the answer (multiple blocks joined by " | ").
   If none of those blocks contains a letter or digit, the source is
   "tag_glyph_only" instead of "tag".
2. Otherwise the text after the first "Solution:" marker, up to the next
   part label or the end of the block, is the answer ("solution").
3. Otherwise there is no answer ("none").

Side-by-side parts
------------------
Some lines hold two scored parts, e.g.
"(i) [1 Pts] What is the number of rows from (ii) [1 Pts] ...".
Both parts are kept.  Because the Markdown conversion lost column
positions, the lines that follow such a line are copied into both items,
and both items share the following answer block.  Such rows are marked
shared_block = yes.
"""

from __future__ import annotations

import csv
import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXAMS_DIR = ROOT / "data" / "derived" / "exams"
OUT_CSV = ROOT / "data" / "derived" / "items.csv"

EXAM_ORDER = ["sp24", "fa23", "fa24", "fa25", "sp23", "sp25"]

# From results/data_report.md (part-level items, question headers excluded).
EXPECTED_ITEMS = {
    "sp24": 35,
    "fa23": 40,
    "fa24": 81,
    "fa25": 56,
    "sp23": 50,
    "sp25": 41,
}
EXPECTED_POINTS = {
    "sp24": 99.0,
    "fa23": 89.0,
    "fa24": 88.0,
    "fa25": 68.0,
    "sp23": 129.0,
    "sp25": 50.0,
}
EXPECTED_STATED = {
    "sp24": 100.0,
    "fa23": 90.0,
    "fa24": 89.0,
    "fa25": 68.0,
    "sp23": 130.0,
    "sp25": 51.0,
}

FIELDS = [
    "item_id",
    "exam",
    "question",
    "part",
    "points",
    "question_text",
    "answer_text",
    "answer_source",
    "page",
    "shared_block",
]

# A part label with a point tag: "(a) [2 Pts]", "(i) [0.5 Pts]", "[1 pt]".
# Labels are alphabetic: (a), (i), (A).  A parenthesised number such as "(1)"
# is an equation number in the PDF, not a part.
TAG_RE = re.compile(
    r"\(\s*([A-Za-z]+)\s*\)\s*\[\s*([0-9]+(?:\.[0-9]+)?)\s*"
    r"(?:Pts?|points?)\s*\]",
    re.IGNORECASE,
)
# Any parenthesised part label, with or without a point tag.
LABEL_RE = re.compile(r"\(\s*([A-Za-z]+)\s*\)")
# A line holding nothing but an equation number, e.g. "(1)".
EQNUM_RE = re.compile(r"^\(\s*\d+\s*\)$")
# A question header: "1 Welcome ... [10 points]", "13 Congratulations [0 Pts]".
HEADER_RE = re.compile(
    r"^\s*(\d{1,2})\s+(.*?)\s*\[\s*([0-9]+(?:\.[0-9]+)?)\s*"
    r"(?:Pts?|points?)\s*\]\s*$",
    re.IGNORECASE,
)
PAGE_RE = re.compile(r"^## page (\d+)$")
PAGE_HEADER_RE = re.compile(r"^Data .*Page \d+ of \d+ SID:?$")
HONOR_RE = re.compile(r"^Honor Code\b", re.IGNORECASE)
STATED_RE = re.compile(
    r"consists of\s+([0-9]+(?:\.[0-9]+)?)\s+points", re.IGNORECASE
)
HONOR_POINTS_RE = re.compile(
    r"Honor Code\s*\[\s*([0-9]+(?:\.[0-9]+)?)\s*(?:Pts?|points?)\s*\]",
    re.IGNORECASE,
)
ANSWER_RE = re.compile(r"\[ANSWER\](.*?)\[/ANSWER\]", re.DOTALL)
SOLUTION_RE = re.compile(r"Solution\s*:", re.IGNORECASE)
# A line in an answer block that starts a new part label.
LABEL_LINE_RE = re.compile(r"^\s*\([A-Za-z]+\)")

ROMAN_RE = re.compile(r"^[ivx]+$")
UPPER_RE = re.compile(r"^[A-Z]+$")
LOWER_RE = re.compile(r"^[a-z]$")


@dataclass
class Node:
    """One structural part label in a question paper or solution key."""

    q: int
    path: list[str]
    points: float | None
    page: int
    own: str
    text: list[str] = field(default_factory=list)
    stem: list[str] = field(default_factory=list)
    title: str = ""
    newgroup: bool = False
    group: int | None = None


def norm(text: str) -> str:
    """Collapse whitespace to single spaces and strip the ends."""
    return " ".join(text.split())


def fmt_points(value: float) -> str:
    """Write 1.0 as '1' and 0.5 as '0.5'."""
    if value == int(value):
        return str(int(value))
    return f"{value:g}"


def label_kind(label: str) -> str:
    """Classify a part label as letter, roman, uppercase or other."""
    if UPPER_RE.match(label):
        return "upper"
    if ROMAN_RE.match(label):
        return "roman"
    if LOWER_RE.match(label):
        return "letter"
    return "other"


def roman_value(label: str) -> int:
    """Value of a lowercase roman numeral."""
    values = {"i": 1, "v": 5, "x": 10}
    total = 0
    for left, right in zip(label, label[1:]):
        if values[left] < values[right]:
            total -= values[left]
        else:
            total += values[left]
    return total + values[label[-1]]


def push_label(
    stack: list[tuple[str, str]],
    label: str,
    previous_unscored: bool,
) -> list[tuple[str, str]]:
    """Return the new part path after reading one structural label.

    Letters (a), (b) ... restart at the question level.  Roman labels are
    children of the current letter, or siblings of the current roman label.
    Uppercase labels are children of the current roman label.  A roman
    sequence that restarts at (i) right after an unscored label starts a
    nested group (fa24 Q8: (i), (ii), (iii), then (i), (ii) under (iii)).
    """
    kind = label_kind(label)
    if kind == "letter":
        return [(kind, label)]
    if kind == "roman":
        if stack and stack[-1][0] == "letter":
            return stack + [(kind, label)]
        if stack and stack[-1][0] == "roman":
            top = stack[-1][1]
            if label == "i" and roman_value(top) > 1 and previous_unscored:
                return stack + [(kind, label)]
            return stack[:-1] + [(kind, label)]
        if stack and stack[-1][0] == "upper":
            shorter = stack[:-1]
            if shorter and shorter[-1][0] == "roman":
                return shorter[:-1] + [(kind, label)]
            return shorter + [(kind, label)]
        return [(kind, label)]
    if kind == "upper":
        if stack and stack[-1][0] == "roman":
            return stack + [(kind, label)]
        if stack and stack[-1][0] == "upper":
            return stack[:-1] + [(kind, label)]
        return stack + [(kind, label)]
    return stack + [(kind, label)]


def parse_markdown(path: Path) -> tuple[list[Node], list[tuple[int, float, str]]]:
    """Parse one question paper or solution key.

    Returns the structural nodes in document order and the question headers
    as (question number, points, title).
    """
    nodes: list[Node] = []
    headers: list[tuple[int, float, str]] = []
    groups: dict[int, list[Node]] = {}
    group_counter = 0

    page = 0
    question: int | None = None
    title = ""
    stack: list[tuple[str, str]] = []
    stem: list[str] = []
    current: Node | None = None
    previous_unscored = False

    for raw in path.read_text(encoding="utf-8").splitlines():
        page_match = PAGE_RE.match(raw)
        if page_match:
            page = int(page_match.group(1))
            continue
        if (
            raw.startswith("# ")
            or raw.startswith("- ")
            or PAGE_HEADER_RE.match(raw)
        ):
            continue
        if not raw.strip():
            continue
        if EQNUM_RE.match(raw.strip()):
            continue

        header = HEADER_RE.match(raw)
        if header and not raw.lstrip().startswith("("):
            question = int(header.group(1))
            title = raw.strip()
            headers.append((question, float(header.group(3)), title))
            stack = []
            stem = []
            current = None
            previous_unscored = False
            continue

        if HONOR_RE.match(raw):
            continue
        if question is None:
            continue

        # A label is structural if it starts the line, or if it carries a
        # point tag (side-by-side parts can start mid-line).
        structs = []
        for match in LABEL_RE.finditer(raw):
            at_start = raw[: match.start()].strip() == ""
            has_tag = TAG_RE.match(raw, match.start()) is not None
            if at_start or has_tag:
                structs.append(match)

        if not structs:
            if current is None:
                stem.append(raw.strip())
            else:
                targets = (
                    groups.get(current.group, [current])
                    if current.group is not None
                    else [current]
                )
                for target in targets:
                    target.text.append(raw.strip())
            continue

        scored_on_line: list[Node] = []
        for index, match in enumerate(structs):
            label = match.group(1)
            tag = TAG_RE.match(raw, match.start())
            end = (
                structs[index + 1].start()
                if index + 1 < len(structs)
                else len(raw)
            )
            own = raw[(tag.end() if tag else match.end()) : end].strip()
            stack = push_label(stack, label, previous_unscored)

            node = Node(
                q=question,
                path=[item[1] for item in stack],
                points=float(tag.group(2)) if tag else None,
                page=page,
                own=own,
                stem=list(stem),
                title=title,
                newgroup=(
                    tag is not None
                    and (
                        index == 0
                        or not any(
                            TAG_RE.match(raw, earlier.start())
                            for earlier in structs[:index]
                        )
                    )
                ),
            )
            nodes.append(node)
            current = node
            previous_unscored = tag is None
            if tag is not None:
                scored_on_line.append(node)

        if len(scored_on_line) >= 2:
            group_counter += 1
            groups[group_counter] = scored_on_line
            for node in scored_on_line:
                node.group = group_counter

    return nodes, headers


def item_indices(nodes: list[Node]) -> list[int]:
    """Indices of the nodes that are scored items."""
    return [index for index, node in enumerate(nodes) if node.points is not None]


def build_question_text(
    nodes: list[Node],
    index: int,
    by_key: dict[tuple[int, tuple[str, ...]], Node],
) -> str:
    """Question header + stem + enclosing parts + own text + unscored children."""
    item = nodes[index]
    parts: list[str] = [item.title] + item.stem

    for depth in range(1, len(item.path)):
        ancestor = by_key.get((item.q, tuple(item.path[:depth])))
        if ancestor:
            parts.append(
                f"({ancestor.path[-1]}) {ancestor.own} "
                f"{norm(' '.join(ancestor.text))}"
            )

    parts.append(
        f"({item.path[-1]}) {item.own} {norm(' '.join(item.text))}"
    )

    # Unscored descendants between this item and the next scored item, e.g.
    # the table rows "(i) flavor ...", "(ii) year ..." inside fa23 Q1(c).
    end = len(nodes)
    for later in range(index + 1, len(nodes)):
        node = nodes[later]
        if node.q != item.q or node.points is not None:
            end = later
            break
    for node in nodes[index + 1 : end]:
        if (
            node.points is None
            and len(node.path) > len(item.path)
            and node.path[: len(item.path)] == item.path
        ):
            parts.append(
                f"({node.path[-1]}) {node.own} {norm(' '.join(node.text))}"
            )

    return norm(" ".join(parts))


def answer_block(nodes: list[Node], index: int) -> list[str]:
    """Lines belonging to one item in the solution key.

    The block runs to the next scored item that starts a new line.  Unscored
    labels do not end the block, so table rows and parent labels stay inside
    it.  Scored side-by-side siblings do not end it either; their shared
    continuation text is already stored on the current item.
    """
    item = nodes[index]
    end = len(nodes)
    for later in range(index + 1, len(nodes)):
        node = nodes[later]
        if node.q != item.q or (node.points is not None and node.newgroup):
            end = later
            break

    lines = [item.own] + list(item.text)
    for node in nodes[index + 1 : end]:
        if node.points is None:
            lines.append(
                f"({node.path[-1]}) {node.own} {norm(' '.join(node.text))}"
            )
    return [norm(line) for line in lines if norm(line)]


def extract_answer(nodes: list[Node], index: int) -> tuple[str, str]:
    """Return (answer_text, answer_source) for one solution-key item."""
    lines = answer_block(nodes, index)
    block = "\n".join(lines)

    tags = [norm(match) for match in ANSWER_RE.findall(block)]
    tags = [tag for tag in tags if tag]
    if tags:
        joined = " | ".join(tags)
        if all(not any(char.isalnum() for char in tag) for tag in tags):
            return joined, "tag_glyph_only"
        return joined, "tag"

    for line_index, line in enumerate(lines):
        marker = SOLUTION_RE.search(line)
        if not marker:
            continue
        pieces = [line[marker.end() :].strip()]
        for later in lines[line_index + 1 :]:
            if LABEL_LINE_RE.match(later):
                break
            pieces.append(later)
        text = norm(" ".join(pieces))
        while SOLUTION_RE.match(text):
            text = text[SOLUTION_RE.match(text).end() :].strip()
        if text:
            return text, "solution"
        return "", "none"

    return "", "none"


def exam_code(path: Path) -> str:
    """Return the short exam code from a file name (sp24, fa23, ...)."""
    match = re.search(r"(sp|fa)(\d{2})", path.name, re.IGNORECASE)
    if not match:
        raise RuntimeError(f"cannot read exam code from {path.name}")
    return (match.group(1) + match.group(2)).lower()


def find_pairs() -> dict[str, dict[str, Path]]:
    """Pair each question paper with its solution key."""
    pairs: dict[str, dict[str, Path]] = {}
    for path in sorted(EXAMS_DIR.glob("*.md"), key=lambda item: item.name.lower()):
        code = exam_code(path)
        is_solution = "sol" in path.stem.lower()
        slot = "solution" if is_solution else "question"
        if code in pairs and slot in pairs[code]:
            raise RuntimeError(f"duplicate {slot} file for {code}")
        pairs.setdefault(code, {})[slot] = path

    problems = []
    for code in EXAM_ORDER:
        if code not in pairs:
            problems.append(f"missing exam {code}")
            continue
        for slot in ("question", "solution"):
            if slot not in pairs[code]:
                problems.append(f"missing {slot} file for {code}")
    extras = sorted(set(pairs) - set(EXAM_ORDER))
    if extras:
        problems.append(f"unexpected exams: {', '.join(extras)}")
    if problems:
        raise RuntimeError("; ".join(problems))
    return pairs


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    print("Data 100 exams -> part-level items")
    print(f"Input:  {EXAMS_DIR.relative_to(ROOT).as_posix()}")
    print(f"Output: {OUT_CSV.relative_to(ROOT).as_posix()}")
    print()

    pairs = find_pairs()
    print(f"Found {len(pairs)} exams, each with a question paper and a solution key")

    rows: list[dict] = []
    problems: list[str] = []
    duplicates: list[tuple[str, str]] = []
    source_counts: dict[str, Counter] = {}
    total_headers = 0
    total_unscored = 0
    total_shared = 0

    for code in EXAM_ORDER:
        question_path = pairs[code]["question"]
        solution_path = pairs[code]["solution"]
        question_nodes, headers = parse_markdown(question_path)
        solution_nodes, _ = parse_markdown(solution_path)
        total_headers += len(headers)

        q_items = item_indices(question_nodes)
        s_items = item_indices(solution_nodes)
        q_keys = [
            (
                question_nodes[index].q,
                tuple(question_nodes[index].path),
                question_nodes[index].points,
            )
            for index in q_items
        ]
        s_keys = [
            (
                solution_nodes[index].q,
                tuple(solution_nodes[index].path),
                solution_nodes[index].points,
            )
            for index in s_items
        ]
        if q_keys != s_keys:
            problems.append(
                f"{code}: question and solution keys do not match "
                f"({len(q_keys)} vs {len(s_keys)} items)"
            )
            for left, right in zip(q_keys, s_keys):
                if left != right:
                    problems.append(f"  first difference: {left} vs {right}")
                    break

        by_key: dict[tuple[int, tuple[str, ...]], Node] = {}
        for node in question_nodes:
            by_key.setdefault((node.q, tuple(node.path)), node)

        exam_rows: list[dict] = []
        for position, (q_index, s_index) in enumerate(zip(q_items, s_items)):
            question_node = question_nodes[q_index]
            solution_node = solution_nodes[s_index]
            answer_text, answer_source = extract_answer(solution_nodes, s_index)
            shared = "yes" if solution_node.group is not None else "no"
            if shared == "yes":
                total_shared += 1
            exam_rows.append(
                {
                    "item_id": (
                        f"{code}_q{question_node.q}_"
                        + "_".join(question_node.path)
                    ),
                    "exam": code,
                    "question": question_node.q,
                    "part": "_".join(question_node.path),
                    "points": fmt_points(question_node.points),
                    "question_text": build_question_text(
                        question_nodes, q_index, by_key
                    ),
                    "answer_text": answer_text,
                    "answer_source": answer_source,
                    "page": question_node.page,
                    "shared_block": shared,
                }
            )

        total_unscored += sum(
            1 for node in question_nodes if node.points is None
        )
        source_counts[code] = Counter(
            row["answer_source"] for row in exam_rows
        )
        rows.extend(exam_rows)

        # Every question's parts must add up to its header.
        for question_number, header_points, _ in headers:
            part_sum = sum(
                float(row["points"])
                for row in exam_rows
                if row["question"] == question_number
            )
            if abs(part_sum - header_points) > 1e-9:
                problems.append(
                    f"{code} Q{question_number}: parts sum to {part_sum:g} "
                    f"but the header says {header_points:g}"
                )

    # Make item ids unique.  fa23 Q6 repeats (c) in the source paper.
    seen: Counter = Counter()
    for row in rows:
        base = row["item_id"]
        seen[base] += 1
        if seen[base] > 1:
            new_id = f"{base}_{seen[base]}"
            duplicates.append((base, new_id))
            row["item_id"] = new_id

    # Per-exam validation against the data report and the papers themselves.
    print()
    print(
        f"{'exam':<6} {'items':>5} {'expected':>8} {'points':>7} "
        f"{'exp pts':>7} {'honor':>5} {'stated':>6} {'sum+honor':>9}  status"
    )
    print("-" * 78)
    total_items = 0
    total_points = 0.0
    total_honor = 0.0
    total_stated = 0.0

    for code in EXAM_ORDER:
        exam_rows = [row for row in rows if row["exam"] == code]
        count = len(exam_rows)
        points = sum(float(row["points"]) for row in exam_rows)
        question_text = pairs[code]["question"].read_text(encoding="utf-8")
        stated_match = STATED_RE.search(question_text)
        honor_match = HONOR_POINTS_RE.search(question_text)
        stated = float(stated_match.group(1)) if stated_match else float("nan")
        honor = float(honor_match.group(1)) if honor_match else 0.0

        total_items += count
        total_points += points
        total_honor += honor
        total_stated += stated

        ok = True
        if count != EXPECTED_ITEMS[code]:
            problems.append(
                f"{code}: {count} items, expected {EXPECTED_ITEMS[code]}"
            )
            ok = False
        if abs(points - EXPECTED_POINTS[code]) > 1e-9:
            problems.append(
                f"{code}: {points:g} item points, expected "
                f"{EXPECTED_POINTS[code]:g}"
            )
            ok = False
        if abs(stated - EXPECTED_STATED[code]) > 1e-9:
            problems.append(
                f"{code}: stated total {stated:g}, expected "
                f"{EXPECTED_STATED[code]:g}"
            )
            ok = False
        if abs(points + honor - stated) > 1e-9:
            problems.append(
                f"{code}: item points {points:g} + Honor Code {honor:g} "
                f"!= stated total {stated:g}"
            )
            ok = False

        print(
            f"{code:<6} {count:>5} {EXPECTED_ITEMS[code]:>8} {points:>7g} "
            f"{EXPECTED_POINTS[code]:>7g} {honor:>5g} {stated:>6g} "
            f"{points + honor:>9g}  {'OK' if ok else 'FAIL'}"
        )

    print("-" * 78)
    print(
        f"{'total':<6} {total_items:>5} {sum(EXPECTED_ITEMS.values()):>8} "
        f"{total_points:>7g} {sum(EXPECTED_POINTS.values()):>7g} "
        f"{total_honor:>5g} {total_stated:>6g} "
        f"{total_points + total_honor:>9g}"
    )

    print()
    print("Answer sources")
    print(f"{'exam':<6} {'tag':>4} {'tag_glyph_only':>15} {'solution':>9} {'none':>5}")
    for code in EXAM_ORDER:
        counts = source_counts[code]
        print(
            f"{code:<6} {counts['tag']:>4} {counts['tag_glyph_only']:>15} "
            f"{counts['solution']:>9} {counts['none']:>5}"
        )
    print(
        f"{'total':<6} "
        f"{sum(source_counts[c]['tag'] for c in EXAM_ORDER):>4} "
        f"{sum(source_counts[c]['tag_glyph_only'] for c in EXAM_ORDER):>15} "
        f"{sum(source_counts[c]['solution'] for c in EXAM_ORDER):>9} "
        f"{sum(source_counts[c]['none'] for c in EXAM_ORDER):>5}"
    )

    print()
    print("Rows excluded from items.csv")
    print(f"  question headers:        {total_headers}")
    print("  Honor Code lines:        6 (5 with a point tag, 1 without)")
    print(f"  unscored part labels:    {total_unscored} (kept as context only)")
    print(f"  side-by-side item rows:  {total_shared} (shared_block = yes)")
    for base, new_id in duplicates:
        print(f"  duplicate label:         {base} -> {new_id}")

    if problems:
        print()
        print(f"ERROR: {len(problems)} problem(s); items.csv not written")
        for problem in problems:
            print(f"  - {problem}")
        return 1

    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with OUT_CSV.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=FIELDS, lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)

    print()
    print(f"Wrote {OUT_CSV.relative_to(ROOT).as_posix()} ({len(rows)} rows)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
