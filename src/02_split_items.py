#!/usr/bin/env python
"""Split the converted exam Markdown into part-level items.

Run from the repository root with:

    uv run python src/02_split_items.py
    uv run python src/02_split_items.py --self-test

Reads
-----
config.json "course.exams" (exam id -> question paper and solutions PDF) and
"course.exam_format" (how a scored part, a question header and an answer are
written, plus the optional question_header and page_furniture regexes);
derived/exams/<stem>.md for every listed file.

Writes
------
derived/items.csv

One row per part-level item: a part label with a point tag, e.g.
"(a) [2 Pts]" or "(i) [0.5 Pts]". Question headers (question totals) and
the Honor Code are not items. When the course gives no points (point_tag is
null), every part label is an item worth exam_format.default_points.

The question paper supplies the item text; the solution key supplies the
answer.  Answers are matched by (question number, part path), not by line
number, because the two PDFs paginate differently.

Answer text rules
-----------------
1. If the item's block in the solution key contains [ANSWER] ... [/ANSWER]
   blocks (written by 01_convert.py when answers are marked in red), their
   contents are the answer (multiple blocks joined by " | "). If none of those
   blocks contains a letter or digit, the source is "tag_glyph_only" instead
   of "tag".
2. Otherwise the text after the first answer marker (course.exam_format.
   answer_marker, e.g. "Solution:" or "Answer:"), up to the next part label or
   the end of the block, is the answer ("solution").
3. Otherwise there is no answer ("none").

Side-by-side parts
------------------
Some lines hold two scored parts, e.g.
"(i) [1 Pts] What is the number of rows from (ii) [1 Pts] ...".
Both parts are kept.  Because the Markdown conversion lost column
positions, the lines that follow such a line are copied into both items,
and both items share the following answer block.  Such rows are marked
shared_block = yes.

Page furniture
--------------
A course may set exam_format.page_furniture to a regex for a running head or
page footer (e.g. "QST 101 / 2024 Final Exam Page 2 / 5").  Every line that
matches it is dropped before parsing, so it never reaches an item's text or
answer.  Without the key nothing is dropped.

The --self-test flag parses three small made-up exams in formats other than
Data 100's (a "(3 points)" tag with "Answer:" lines, no points at all, and a
QST101-style "1. Title" header with points only on the parts) in a temporary
folder outside data/, and writes nothing.
"""

from __future__ import annotations

import csv
import json
import math
import re
import sys
import tempfile
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

from course_paths import ROOT, course_root, load_config
COURSE_NAME, COURSE_ROOT = course_root()
EXAMS_DIR = COURSE_ROOT / "derived" / "exams"
OUT_CSV = COURSE_ROOT / "derived" / "items.csv"

CONFIG = load_config(COURSE_ROOT)
COURSE = CONFIG["course"]
EXAMS = COURSE["exams"]
FORMAT = COURSE["exam_format"]
EXAM_ORDER = list(CONFIG.get("exam_order") or EXAMS)
EXAM_IDS = list(CONFIG.get("exam_ids") or EXAMS)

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

EQNUM_RE = re.compile(r"^\(\s*\d+\s*\)$")
PAGE_RE = re.compile(r"^## page (\d+)$")
PAGE_HEADER_RE = re.compile(r"^Data .*Page \d+ of \d+ SID:?$")
HONOR_RE = re.compile(r"^Honor Code\b", re.IGNORECASE)
ANSWER_RE = re.compile(r"\[ANSWER\](.*?)\[/ANSWER\]", re.DOTALL)
# A line in an answer block that starts a new part label.
LABEL_LINE_RE = re.compile(r"^\s*\([A-Za-z]+\)")

ROMAN_RE = re.compile(r"^[ivx]+$")
UPPER_RE = re.compile(r"^[A-Z]+$")
LOWER_RE = re.compile(r"^[a-z]$")


@dataclass(frozen=True)
class ExamFormat:
    """Compiled regexes and settings for one course's exam format."""

    part_label: re.Pattern[str]
    point_tag: re.Pattern[str] | None
    scored_part: re.Pattern[str] | None
    header: re.Pattern[str]
    header_points: bool
    page_furniture: re.Pattern[str] | None
    honor_points: re.Pattern[str] | None
    stated_total: re.Pattern[str] | None
    answer_marker: re.Pattern[str]
    default_points: float
    answer_style: str


def group_text(match: re.Match[str], name: str, fallback: int) -> str:
    """The named group if the pattern defines it, else the fallback group.

    A course may name its groups (Data 100: "label", "points") or number them
    (qst101b: group 1).  A caller that matches a composed regex passes the
    number that composed pattern gives the group, e.g. 2 for the points of
    scored_part, whose group 1 is the label.
    """
    if name in match.re.groupindex:
        return match.group(name)
    return match.group(fallback)


def check_group(pattern: re.Pattern[str], name: str, key: str) -> None:
    """Fail unless the pattern has the named group or exactly one group."""
    if name in pattern.groupindex:
        return
    if pattern.groups != 1:
        raise RuntimeError(
            f"course.exam_format.{key} must have a group named {name!r} "
            f"or exactly one group (it has {pattern.groups})"
        )


def build_format(settings: dict) -> ExamFormat:
    """Compile a course.exam_format block (also used by the self-test)."""
    required = (
        "part_label",
        "point_tag",
        "default_points",
        "answer_style",
        "answer_marker",
        "stated_total",
    )
    missing = [key for key in required if key not in settings]
    if missing:
        raise RuntimeError(
            "config.json course.exam_format: missing " + ", ".join(missing)
        )
    part_label = settings["part_label"]
    point_tag = settings["point_tag"]
    default_points = settings["default_points"]
    answer_style = settings["answer_style"]
    answer_marker = settings["answer_marker"]
    stated_total = settings["stated_total"]
    question_header = settings.get("question_header")
    page_furniture = settings.get("page_furniture")
    if not isinstance(part_label, str) or not part_label:
        raise RuntimeError("course.exam_format.part_label must be a regex")
    if point_tag is not None and not isinstance(point_tag, str):
        raise RuntimeError("course.exam_format.point_tag must be a regex or null")
    if not isinstance(default_points, (int, float)) or default_points <= 0:
        raise RuntimeError(
            "course.exam_format.default_points must be a positive number"
        )
    if answer_style not in ("red", "text"):
        raise RuntimeError(
            'course.exam_format.answer_style must be "red" or "text"'
        )
    if not isinstance(answer_marker, str) or not answer_marker:
        raise RuntimeError("course.exam_format.answer_marker must be a string")
    if stated_total is not None and not isinstance(stated_total, str):
        raise RuntimeError("course.exam_format.stated_total must be a regex or null")
    if question_header is not None and (
        not isinstance(question_header, str) or not question_header
    ):
        raise RuntimeError("course.exam_format.question_header must be a regex")
    if page_furniture is not None and (
        not isinstance(page_furniture, str) or not page_furniture
    ):
        raise RuntimeError("course.exam_format.page_furniture must be a regex")

    try:
        label_re = re.compile(part_label)
        check_group(label_re, "label", "part_label")
        tag_re = re.compile(point_tag, re.IGNORECASE) if point_tag else None
        if tag_re is not None:
            check_group(tag_re, "points", "point_tag")
        scored_re = (
            re.compile(f"{part_label}\\s*{point_tag}", re.IGNORECASE)
            if point_tag
            else None
        )
        if question_header:
            header_re = re.compile(question_header, re.IGNORECASE)
            if header_re.groups < 1:
                raise RuntimeError(
                    "course.exam_format.question_header needs one capture "
                    "group for the question number"
                )
            header_points = False
        elif point_tag:
            header_re = re.compile(
                r"^\s*(\d{1,2})\s+(.*?)\s*" + point_tag + r"\s*$",
                re.IGNORECASE,
            )
            header_points = True
        else:
            header_re = re.compile(r"^\s*(\d{1,2})\s+(.+?)\s*$")
            header_points = False
        honor_re = (
            re.compile(r"Honor Code\s*" + point_tag, re.IGNORECASE)
            if point_tag
            else None
        )
        page_re = (
            re.compile(page_furniture, re.IGNORECASE)
            if page_furniture
            else None
        )
        stated_re = re.compile(stated_total, re.IGNORECASE) if stated_total else None
    except re.error as exc:
        raise RuntimeError(f"config.json course.exam_format: bad regex: {exc}") from exc

    return ExamFormat(
        part_label=label_re,
        point_tag=tag_re,
        scored_part=scored_re,
        header=header_re,
        header_points=header_points,
        page_furniture=page_re,
        honor_points=honor_re,
        stated_total=stated_re,
        answer_marker=re.compile(re.escape(answer_marker), re.IGNORECASE),
        default_points=float(default_points),
        answer_style=answer_style,
    )


FMT = build_format(FORMAT)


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


def parse_markdown(
    path: Path, fmt: ExamFormat
) -> tuple[list[Node], list[tuple[int, float | None, str]]]:
    """Parse one question paper or solution key.

    Returns the structural nodes in document order and the question headers
    as (question number, points or None, title).
    """
    nodes: list[Node] = []
    headers: list[tuple[int, float | None, str]] = []
    groups: dict[int, list[Node]] = {}
    group_counter = 0

    page = 0
    question: int | None = None
    title = ""
    stack: list[tuple[str, str]] = []
    stem: list[str] = []
    current: Node | None = None
    previous_unscored = False
    no_points = fmt.point_tag is None

    for raw in path.read_text(encoding="utf-8").splitlines():
        page_match = PAGE_RE.match(raw)
        if page_match:
            page = int(page_match.group(1))
            continue
        if fmt.page_furniture and fmt.page_furniture.match(raw):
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

        header = fmt.header.match(raw)
        if header and not raw.lstrip().startswith("("):
            question = int(header.group(1))
            title = raw.strip()
            headers.append(
                (
                    question,
                    float(group_text(header, "points", 3))
                    if fmt.header_points
                    else None,
                    title,
                )
            )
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
        for match in fmt.part_label.finditer(raw):
            at_start = raw[: match.start()].strip() == ""
            has_tag = (
                fmt.scored_part.match(raw, match.start()) is not None
                if fmt.scored_part
                else False
            )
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
            label = group_text(match, "label", 1)
            tag = (
                fmt.scored_part.match(raw, match.start())
                if fmt.scored_part
                else None
            )
            scored = tag is not None or no_points
            end = (
                structs[index + 1].start()
                if index + 1 < len(structs)
                else len(raw)
            )
            own = raw[(tag.end() if tag else match.end()) : end].strip()
            stack = push_label(stack, label, previous_unscored)

            if tag is not None:
                newgroup = index == 0 or not any(
                    fmt.scored_part.match(raw, earlier.start())
                    for earlier in structs[:index]
                )
            else:
                newgroup = no_points and scored

            node = Node(
                q=question,
                path=[item[1] for item in stack],
                points=(
                    # scored_part: group 1 is the label, group 2 the points.
                    float(group_text(tag, "points", 2))
                    if tag is not None
                    else (fmt.default_points if scored else None)
                ),
                page=page,
                own=own,
                stem=list(stem),
                title=title,
                newgroup=newgroup,
            )
            nodes.append(node)
            current = node
            previous_unscored = not scored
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


def extract_answer(
    nodes: list[Node], index: int, fmt: ExamFormat
) -> tuple[str, str]:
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
        marker = fmt.answer_marker.search(line)
        if not marker:
            continue
        pieces = [line[marker.end() :].strip()]
        for later in lines[line_index + 1 :]:
            if LABEL_LINE_RE.match(later):
                break
            pieces.append(later)
        text = norm(" ".join(pieces))
        while fmt.answer_marker.match(text):
            text = text[fmt.answer_marker.match(text).end() :].strip()
        if text:
            return text, "solution"
        return "", "none"

    return "", "none"


def exam_paths(code: str) -> tuple[Path, Path]:
    """Return the question paper and solution key Markdown for one exam."""
    entry = EXAMS[code]
    return (
        EXAMS_DIR / (Path(entry["question"]).stem + ".md"),
        EXAMS_DIR / (Path(entry["solutions"]).stem + ".md"),
    )


def check_inputs() -> list[str]:
    """Return problems with course.exams and the converted exam files."""
    problems: list[str] = []
    if list(EXAM_IDS) != list(EXAMS):
        problems.append(
            "config.json exam_ids must match the keys and order of "
            "course.exams (or be omitted)"
        )
    if len(set(EXAM_ORDER)) != len(EXAM_ORDER):
        problems.append("config.json exam_order must not repeat an exam id")
    if sorted(EXAM_ORDER) != sorted(EXAMS):
        problems.append(
            "config.json exam_order must name exactly the course.exams ids "
            "(or be omitted)"
        )
    expected: dict[Path, str] = {}
    for code in EXAM_ORDER:
        if code not in EXAMS:
            continue
        entry = EXAMS[code]
        for slot, key in (("question", "question"), ("solution", "solutions")):
            relative = entry.get(key)
            if not isinstance(relative, str) or not relative:
                problems.append(
                    f"config.json course.exams[{code!r}].{key} "
                    "must be a file name"
                )
                continue
            path = EXAMS_DIR / (Path(relative).stem + ".md")
            if path in expected:
                problems.append(
                    f"two exam files convert to the same Markdown: {path.name}"
                )
            expected[path] = f"{code} {slot}"
            if not path.is_file():
                problems.append(
                    f"missing converted exam file: "
                    f"{path.relative_to(ROOT).as_posix()}"
                )
    extras = sorted(
        path.name for path in EXAMS_DIR.glob("*.md") if path not in expected
    )
    if extras:
        problems.append(
            "converted exam files not listed in config.json course.exams: "
            + ", ".join(extras)
        )
    return problems


@dataclass
class ExamSplit:
    """What one exam contributes, so main and the self-test share the parser."""

    rows: list[dict]
    problems: list[str]
    headers: int
    unscored: int
    shared: int
    sources: Counter


def split_exam(
    code: str,
    question_path: Path,
    solution_path: Path,
    fmt: ExamFormat,
) -> ExamSplit:
    """Split one question paper + solution key into part-level item rows."""
    question_nodes, headers = parse_markdown(question_path, fmt)
    solution_nodes, _ = parse_markdown(solution_path, fmt)
    problems: list[str] = []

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
    shared = 0
    for position, (q_index, s_index) in enumerate(zip(q_items, s_items)):
        question_node = question_nodes[q_index]
        solution_node = solution_nodes[s_index]
        answer_text, answer_source = extract_answer(solution_nodes, s_index, fmt)
        shared_flag = "yes" if solution_node.group is not None else "no"
        if shared_flag == "yes":
            shared += 1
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
                "shared_block": shared_flag,
            }
        )

    # Every question's parts must add up to its header, when it has points.
    for question_number, header_points, _ in headers:
        if header_points is None:
            continue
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

    return ExamSplit(
        rows=exam_rows,
        problems=problems,
        headers=len(headers),
        unscored=sum(1 for node in question_nodes if node.points is None),
        shared=shared,
        sources=Counter(row["answer_source"] for row in exam_rows),
    )


def self_test() -> int:
    """Parse two small made-up exams in formats other than Data 100's.

    Writes only inside a temporary folder outside data/, then deletes it.
    """
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    print("SELF-TEST: exam formats other than Data 100's")

    fmt_a = build_format(
        {
            "part_label": r"\(\s*(?P<label>[A-Za-z]+)\s*\)",
            "point_tag": r"\(\s*(?P<points>[0-9]+(?:\.[0-9]+)?)\s*points?\s*\)",
            "default_points": 1,
            "answer_style": "text",
            "answer_marker": "Answer:",
            "stated_total": None,
        }
    )
    fmt_b = build_format(
        {
            "part_label": r"\(\s*(?P<label>[A-Za-z]+)\s*\)",
            "point_tag": None,
            "default_points": 1,
            "answer_style": "text",
            "answer_marker": "Answer:",
            "stated_total": None,
        }
    )
    # QST101: numbered groups, a header with no points, and page furniture.
    fmt_c = build_format(
        {
            "part_label": r"\(\s*([A-Za-z]+)\s*\)",
            "point_tag": r"\(\s*([0-9]+(?:\.[0-9]+)?)\s*points?\s*\)",
            "default_points": 1,
            "answer_style": "text",
            "answer_marker": "Answer:",
            "stated_total": None,
            "question_header": r"^\s*(\d{1,2})\.\s+\S",
            "page_furniture": (
                r"^QST 101 / \d{4} (?:FINAL EXAM (?:QUESTION PAPER|SOLUTIONS)"
                r"|FINAL EXAM PAGE \d+ / \d+)$"
            ),
        }
    )

    question_a = """1 Short answers (4 points)

(a) (3 points) What is 6 times 7?

(b) (1 point) Which operation does (a) use?
"""
    solution_a = """1 Short answers (4 points)

(a) (3 points) Answer: 42

(b) (1 point) Answer: multiplication
"""
    question_b = """1 Definitions

(a) Define a list.

(b) Give one example of a list.
"""
    solution_b = """1 Definitions

(a) Answer: an ordered collection of values.

(b) Answer: [1, 2, 3].
"""

    question_c = """1. Library callback times

A campus library records six callback times.
(a) (2 points) Define a sample statistic.
(b) (3 points) Find the mode.
"""
    solution_c = """1. Library callback times

A campus library records six callback times.
(a) (2 points) Define a sample statistic.
Answer: A numerical summary of the observed sample.
QST 101 / 2024 Final Exam Page 1 / 4
QST 101 / 2024 FINAL EXAM SOLUTIONS
(b) (3 points) Find the mode.
Answer: 4 minutes.
"""

    expected = [
        (
            'case A: "(3 points)" tags + "Answer:" lines',
            "midterm",
            question_a,
            solution_a,
            fmt_a,
            ["3", "1"],
            ["42", "multiplication"],
        ),
        (
            "case B: no point tags, default 1 point",
            "quiz",
            question_b,
            solution_b,
            fmt_b,
            ["1", "1"],
            ["an ordered collection of values.", "[1, 2, 3]."],
        ),
        (
            'case C: QST101 "1. Title" header, points on parts, furniture dropped',
            "final",
            question_c,
            solution_c,
            fmt_c,
            ["2", "3"],
            ["A numerical summary of the observed sample.", "4 minutes."],
        ),
    ]

    failures: list[str] = []
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        for name, code, question_text, solution_text, fmt, points, answers in expected:
            question_path = folder / f"{code}.md"
            solution_path = folder / f"{code}_solutions.md"
            question_path.write_text(
                f"# {code}\n\n## page 1\n\n{question_text}",
                encoding="utf-8",
                newline="\n",
            )
            solution_path.write_text(
                f"# {code}_solutions\n\n## page 1\n\n{solution_text}",
                encoding="utf-8",
                newline="\n",
            )
            split = split_exam(code, question_path, solution_path, fmt)
            got_points = [row["points"] for row in split.rows]
            got_answers = [row["answer_text"] for row in split.rows]
            got_sources = [row["answer_source"] for row in split.rows]
            case_failures: list[str] = []
            if split.problems:
                case_failures.extend(split.problems)
            if got_points != points:
                case_failures.append(f"points {got_points} != {points}")
            if got_answers != answers:
                case_failures.append(f"answers {got_answers} != {answers}")
            if any(source != "solution" for source in got_sources):
                case_failures.append(f"answer sources {got_sources} != solution")
            if len(split.rows) != len(points):
                case_failures.append(
                    f"{len(split.rows)} items != {len(points)}"
                )
            total = sum(float(value) for value in got_points)
            status = "OK" if not case_failures else "FAIL"
            print(
                f"  {name}: {len(split.rows)} items, {total:g} points, "
                f"answers {sum(1 for a in got_answers if a)}/{len(got_answers)} "
                f"-> {status}"
            )
            for message in case_failures:
                print(f"    - {message}")
                failures.append(f"{name}: {message}")

    if failures:
        print(f"SELF-TEST FAIL ({len(failures)} problem(s))")
        return 1
    print("SELF-TEST PASS")
    return 0


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    print(f"{CONFIG['course']['name']} exams -> part-level items")
    print(f"Input:  {EXAMS_DIR.relative_to(ROOT).as_posix()}")
    print(f"Output: {OUT_CSV.relative_to(ROOT).as_posix()}")
    print()

    input_problems = check_inputs()
    if input_problems:
        print(f"ERROR: {len(input_problems)} config/input problem(s):")
        for problem in input_problems:
            print(f"  - {problem}")
        return 1
    print(f"Found {len(EXAMS)} exams, each with a question paper and a solution key")

    rows: list[dict] = []
    problems: list[str] = []
    duplicates: list[tuple[str, str]] = []
    source_counts: dict[str, Counter] = {}
    total_headers = 0
    total_unscored = 0
    total_shared = 0

    for code in EXAM_ORDER:
        question_path, solution_path = exam_paths(code)
        split = split_exam(code, question_path, solution_path, FMT)
        rows.extend(split.rows)
        problems.extend(split.problems)
        total_headers += split.headers
        total_unscored += split.unscored
        total_shared += split.shared
        source_counts[code] = split.sources

    # Make item ids unique.  fa23 Q6 repeats (c) in the source paper.
    seen: Counter = Counter()
    for row in rows:
        base = row["item_id"]
        seen[base] += 1
        if seen[base] > 1:
            new_id = f"{base}_{seen[base]}"
            duplicates.append((base, new_id))
            row["item_id"] = new_id

    # Per-exam validation against the papers themselves.
    print()
    print(
        f"{'exam':<6} {'items':>5} {'points':>7} {'honor':>5} "
        f"{'stated':>6} {'sum+honor':>9}  status"
    )
    print("-" * 62)
    total_items = 0
    total_points = 0.0
    total_honor = 0.0
    total_stated = 0.0

    for code in EXAM_ORDER:
        exam_rows = [row for row in rows if row["exam"] == code]
        count = len(exam_rows)
        points = sum(float(row["points"]) for row in exam_rows)
        question_path, _ = exam_paths(code)
        question_text = question_path.read_text(encoding="utf-8")
        stated_match = (
            FMT.stated_total.search(question_text) if FMT.stated_total else None
        )
        honor_match = (
            FMT.honor_points.search(question_text) if FMT.honor_points else None
        )
        stated = (
            float(stated_match.group(1))
            if stated_match
            else (float("nan") if FMT.stated_total else None)
        )
        honor = (
            float(group_text(honor_match, "points", 1))
            if honor_match
            else 0.0
        )

        total_items += count
        total_points += points
        total_honor += honor
        if stated is not None:
            total_stated += stated

        ok = True
        if count == 0:
            problems.append(f"{code}: no items parsed")
            ok = False
        if stated is None:
            pass
        elif math.isnan(stated):
            problems.append(f"{code}: stated total not found")
            ok = False
        elif abs(points + honor - stated) > 1e-9:
            problems.append(
                f"{code}: item points {points:g} + Honor Code {honor:g} "
                f"!= stated total {stated:g}"
            )
            ok = False

        stated_text = "n/a" if stated is None else f"{stated:g}"
        print(
            f"{code:<6} {count:>5} {points:>7g} {honor:>5g} {stated_text:>6} "
            f"{points + honor:>9g}  {'OK' if ok else 'FAIL'}"
        )

    print("-" * 62)
    print(
        f"{'total':<6} {total_items:>5} {total_points:>7g} {total_honor:>5g} "
        f"{total_stated:>6g} {total_points + total_honor:>9g}"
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
    print("  Honor Code lines:        excluded")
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
    if "--self-test" in sys.argv[1:]:
        raise SystemExit(self_test())
    raise SystemExit(main())
