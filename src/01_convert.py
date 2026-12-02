#!/usr/bin/env python
"""Convert the course's slide and exam PDFs to Markdown.

Run from the repository root with:

    uv run python src/01_convert.py --course <name>
    uv run python src/01_convert.py --course <name> --survey

What to convert comes from config.json "course": the slide folder and, per exam
id, its question paper and its solutions file. The raw PDFs are opened
read-only; their SHA-256 hashes are checked before and after the run against the
course's sources_hashes.csv. If that manifest is missing, this script writes it
from the configured PDFs first. course.ignored_pdfs (optional) lists raw-relative
PDFs that are neither slides nor exams; they are printed and skipped.

Outputs
-------
derived/slides/<original stem>.md
derived/exams/<original stem>.md
results/conversion_summary.csv

With --survey, every PDF under raw/ is converted to derived/survey/<relative
stem>.md with "## page N" markers and no answer tags, and
results/survey_summary.csv is written with page, word, red-word, marker and
part/point hints for the setup proposal. It works before course.json exists and
writes no hash manifest.

When course.exam_format.answer_style is "red", red text in solution PDFs is
wrapped in [ANSWER] ... [/ANSWER]; red text is identified per word from
pdfplumber's non_stroking_color attribute. With answer_style "text" nothing is
wrapped, and the answer marker (course.exam_format.answer_marker) is only
counted for the summary.
"""

from __future__ import annotations

import csv
import hashlib
import json
import logging
import re
import statistics
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

import pdfplumber

# pdfminer emits noisy font warnings for some of the exam PDFs.
logging.getLogger("pdfminer").setLevel(logging.ERROR)

from course_paths import ROOT, course_root, load_config
COURSE_NAME, COURSE_ROOT = course_root()
COURSE_JSON = COURSE_ROOT / "course.json"
SURVEY = "--survey" in sys.argv[1:]
if COURSE_JSON.is_file():
    CONFIG = load_config(COURSE_ROOT)
    COURSE = CONFIG["course"]
else:
    if not SURVEY:
        raise SystemExit(
            f"error: {COURSE_JSON} is missing; run with --survey first"
        )
    CONFIG = {"course": {"name": COURSE_NAME, "raw_dir": "raw"}}
    COURSE = CONFIG["course"]
FORMAT = COURSE.get("exam_format") or {}
RAW = COURSE_ROOT / COURSE.get("raw_dir", "raw")
SLIDES_RAW = RAW / COURSE["slides_dir"] if COURSE.get("slides_dir") else None
DERIVED = COURSE_ROOT / "derived"
SLIDES_OUT = DERIVED / "slides"
EXAMS_OUT = DERIVED / "exams"
SURVEY_OUT = DERIVED / "survey"
RESULTS = COURSE_ROOT / "results"
HASH_CSV = RAW / "sources_hashes.csv"
SUMMARY_CSV = RESULTS / "conversion_summary.csv"
SURVEY_CSV = RESULTS / "survey_summary.csv"

ANSWER_STYLE = FORMAT.get("answer_style", "red")
ANSWER_MARKER = FORMAT.get("answer_marker", "Answer:")
POINT_TAG = FORMAT.get("point_tag")

ANSWER_OPEN = "[ANSWER]"
ANSWER_CLOSE = "[/ANSWER]"
NEAR_EMPTY_WORDS = 10
X_TOLERANCE = 2.0
Y_TOLERANCE = 3.0
LINE_TOLERANCE = 3.0
BLOCK_GAP_FACTOR = 1.5

MARKER_RE = re.compile(re.escape(ANSWER_MARKER))
POINT_RE = re.compile(POINT_TAG, re.IGNORECASE) if POINT_TAG else None

SUMMARY_FIELDS = [
    "file",
    "pages",
    "words",
    "near_empty_pages",
    "answer_count",
    "solution_box_count",
]

_CONTROL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")
_MULTISPACE_RE = re.compile(r" +")


# ---------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------


def clean(text: str) -> str:
    """Normalise whitespace and remove control characters from extracted text."""
    text = text.replace("\xa0", " ").replace("\t", " ")
    text = _CONTROL_RE.sub("", text)
    return _MULTISPACE_RE.sub(" ", text).strip()


def rel(path: Path) -> str:
    """Return a course-relative POSIX path for logs and the summary CSV."""
    for base in (COURSE_ROOT, ROOT):
        try:
            return path.relative_to(base).as_posix()
        except ValueError:
            pass
    return path.as_posix()


def sha256(path: Path) -> str:
    """Return the uppercase SHA-256 digest of a file."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest().upper()


def normalize_color(color) -> tuple[float, ...] | None:
    """Turn a pdfplumber colour value into a rounded tuple, or None."""
    if color is None:
        return None
    if isinstance(color, (int, float)):
        return (round(float(color), 3),)
    if isinstance(color, (list, tuple)):
        try:
            return tuple(round(float(value), 3) for value in color)
        except (TypeError, ValueError):
            return None
    return None


def to_rgb(color: tuple[float, ...] | None) -> tuple[float, float, float] | None:
    """Convert a gray/RGB/CMYK tuple to RGB; return None if unknown."""
    if color is None:
        return None
    if len(color) == 1:
        value = color[0]
        return (value, value, value)
    if len(color) == 3:
        return (color[0], color[1], color[2])
    if len(color) == 4:
        cyan, magenta, yellow, black = color
        return (
            (1.0 - cyan) * (1.0 - black),
            (1.0 - magenta) * (1.0 - black),
            (1.0 - yellow) * (1.0 - black),
        )
    return None


def is_gray(color: tuple[float, ...] | None) -> bool:
    """True for grayscale/unknown colours, which are not answer colours."""
    rgb = to_rgb(color)
    if rgb is None:
        return True
    return max(rgb) - min(rgb) <= 0.2


def is_red(color: tuple[float, ...] | None) -> bool:
    """True for the red used for answers in the solution PDFs."""
    rgb = to_rgb(color)
    if rgb is None:
        return False
    red, green, blue = rgb
    return red >= 0.7 and green <= 0.3 and blue <= 0.3


def fmt_color(color: tuple[float, ...] | None) -> str:
    """Human-readable colour label."""
    if color is None:
        return "unknown"
    if len(color) == 1:
        return f"gray({color[0]:.2f})"
    if len(color) == 3:
        return f"rgb({color[0]:.2f}, {color[1]:.2f}, {color[2]:.2f})"
    if len(color) == 4:
        return (
            f"cmyk({color[0]:.2f}, {color[1]:.2f}, "
            f"{color[2]:.2f}, {color[3]:.2f})"
        )
    return str(color)


def word_color(word: dict) -> tuple[float, ...] | None:
    """Return a word's fill colour, falling back to its characters' majority."""
    color = normalize_color(word.get("non_stroking_color"))
    if color is not None:
        return color
    counts = Counter(
        normalize_color(char.get("non_stroking_color"))
        for char in word.get("chars", [])
    )
    if counts:
        return counts.most_common(1)[0][0]
    return None


# ---------------------------------------------------------------------------
# Extraction
# ---------------------------------------------------------------------------


@dataclass
class Line:
    top: float
    bottom: float
    words: list[dict] = field(default_factory=list)
    segments: list[tuple[bool, str]] = field(default_factory=list)


@dataclass
class PageData:
    number: int
    lines: list[Line]
    text: str
    words: int
    colors: Counter
    solution_labels: int
    pts_tokens: int


def build_segments(line: Line) -> list[tuple[bool, str]]:
    """Merge adjacent same-colour words on one line into text segments."""
    segments: list[list] = []
    for word in line.words:
        text = clean(word.get("text", ""))
        if not text:
            continue
        red = is_red(word_color(word))
        if segments and segments[-1][0] == red:
            segments[-1][1] += " " + text
        else:
            segments.append([red, text])
    return [(red, text) for red, text in segments]


def build_lines(words: list[dict]) -> list[Line]:
    """Group words into visual lines, then into colour segments."""
    words = [word for word in words if clean(word.get("text", ""))]
    words.sort(key=lambda word: (float(word["top"]), float(word["x0"])))

    lines: list[Line] = []
    for word in words:
        top = float(word["top"])
        bottom = float(word["bottom"])
        if lines and abs(top - lines[-1].top) <= LINE_TOLERANCE:
            lines[-1].words.append(word)
            lines[-1].top = min(lines[-1].top, top)
            lines[-1].bottom = max(lines[-1].bottom, bottom)
        else:
            lines.append(Line(top=top, bottom=bottom, words=[word]))

    for line in lines:
        line.words.sort(key=lambda word: float(word["x0"]))
        line.segments = build_segments(line)
    return [line for line in lines if line.segments]


def extract_pages(pdf) -> list[PageData]:
    """Extract text, colours and answer-marker counts from every page."""
    pages: list[PageData] = []
    for number, page in enumerate(pdf.pages, start=1):
        colors: Counter = Counter()
        for char in page.chars:
            colors[normalize_color(char.get("non_stroking_color"))] += 1

        words = page.extract_words(
            x_tolerance=X_TOLERANCE,
            y_tolerance=Y_TOLERANCE,
            extra_attrs=["non_stroking_color"],
        )
        lines = build_lines(words)
        text = "\n".join(
            " ".join(segment_text for _, segment_text in line.segments)
            for line in lines
        )
        normalized = re.sub(r"\s+", " ", text)
        pages.append(
            PageData(
                number=number,
                lines=lines,
                text=text,
                words=len(text.split()),
                colors=colors,
                solution_labels=len(MARKER_RE.findall(text)),
                pts_tokens=(
                    len(POINT_RE.findall(normalized)) if POINT_RE else 0
                ),
            )
        )
    return pages


# ---------------------------------------------------------------------------
# Markdown construction
# ---------------------------------------------------------------------------


def page_body(page: PageData, answer_color: tuple[float, ...] | None) -> tuple[str, int]:
    """Return (Markdown body, number of [ANSWER] blocks) for one page."""
    if not page.lines:
        return "<!-- no extractable text -->", 0
    if answer_color is None:
        return page.text or "<!-- no extractable text -->", 0

    heights = [
        line.bottom - line.top
        for line in page.lines
        if line.bottom > line.top
    ]
    median_height = statistics.median(heights) if heights else 12.0
    gap_threshold = BLOCK_GAP_FACTOR * median_height

    output: list[str] = []
    block: list[str] | None = None
    previous: Line | None = None

    def close_block() -> None:
        nonlocal block
        if not block:
            return
        if len(block) == 1:
            output.append(f"{ANSWER_OPEN} {block[0]} {ANSWER_CLOSE}")
        else:
            output.append(ANSWER_OPEN)
            output.extend(block)
            output.append(ANSWER_CLOSE)
        block = None

    for line in page.lines:
        segments = line.segments
        fully_red = bool(segments) and all(red for red, _ in segments)

        if fully_red:
            text = " ".join(segment_text for _, segment_text in segments)
            if (
                block is not None
                and previous is not None
                and (line.top - previous.bottom) <= gap_threshold
            ):
                block.append(text)
            else:
                close_block()
                block = [text]
        else:
            close_block()
            parts: list[str] = []
            for red, text in segments:
                if red:
                    parts.append(f"{ANSWER_OPEN} {text} {ANSWER_CLOSE}")
                else:
                    parts.append(text)
            output.append(" ".join(parts))
        previous = line

    close_block()
    body = "\n".join(output).strip()
    if not body:
        return "<!-- no extractable text -->", 0
    return body, body.count(ANSWER_OPEN)


def build_markdown(
    pdf_path: Path,
    pages: list[PageData],
    label: str,
    digest: str,
    answer_color: tuple[float, ...] | None = None,
) -> tuple[str, int]:
    """Build one Markdown document and count its [ANSWER] blocks."""
    header = [
        f"# {pdf_path.stem}",
        "",
        f"- Source: `{rel(pdf_path)}`",
        f"- SHA-256: `{digest}`",
        f"- Pages: {len(pages)}",
    ]
    if answer_color is not None:
        header.append(f"- Answer color: `{fmt_color(answer_color)}`")
    header.append("")

    parts: list[str] = ["\n".join(header)]
    answer_count = 0
    for page in pages:
        body, count = page_body(page, answer_color)
        answer_count += count
        parts.append(f"## {label} {page.number}\n\n{body}\n")

    markdown = "\n".join(parts).rstrip() + "\n"
    return markdown, answer_count


def verify_markdown(
    markdown: str,
    label: str,
    pages: int,
    answer_count: int,
    solution_boxes: int | None,
    pts_tokens: int,
) -> list[str]:
    """Check the written file against the extraction results."""
    problems: list[str] = []
    headings = len(
        re.findall(rf"^## {re.escape(label)} \d+$", markdown, re.MULTILINE)
    )
    if headings != pages:
        problems.append(f"heading count {headings} != pages {pages}")

    tags = markdown.count(ANSWER_OPEN)
    if tags != answer_count:
        problems.append(f"{ANSWER_OPEN} count {tags} != expected {answer_count}")

    if solution_boxes is not None:
        boxes = len(MARKER_RE.findall(markdown))
        if boxes != solution_boxes:
            problems.append(
                f"answer marker count {boxes} != expected {solution_boxes}"
            )

    normalized = re.sub(r"\s+", " ", markdown)
    written_pts = len(POINT_RE.findall(normalized)) if POINT_RE else 0
    if written_pts != pts_tokens:
        problems.append(
            f"point tag count {written_pts} != expected {pts_tokens}"
        )
    return problems


# ---------------------------------------------------------------------------
# Colour reporting
# ---------------------------------------------------------------------------


def print_color_report(
    name: str,
    colors: Counter,
) -> tuple[float, ...] | None:
    """Print distinct text colours and return the single red answer colour."""
    print(f"    [colors] {name}")
    for color, count in colors.most_common(20):
        marker = "  <-- chromatic" if not is_gray(color) else ""
        print(f"      {fmt_color(color):<32} {count:>9,} chars{marker}")
    if len(colors) > 20:
        print(f"      ... {len(colors) - 20} more colours")

    chromatic = [color for color in colors if not is_gray(color)]
    if len(chromatic) == 1:
        answer_color = chromatic[0]
        if not is_red(answer_color):
            raise RuntimeError(
                f"{name}: the only chromatic text colour is "
                f"{fmt_color(answer_color)}, not red"
            )
        print(f"      answer color: {fmt_color(answer_color)}")
        return answer_color
    if not chromatic:
        print("      WARNING: no chromatic text colour; no [ANSWER] tags")
        return None
    raise RuntimeError(
        f"{name}: expected exactly one chromatic text colour, found "
        + ", ".join(fmt_color(color) for color in chromatic)
    )


def red_samples(pages: list[PageData], limit: int = 3) -> list[str]:
    """Return a few red spans for a quick human sanity check."""
    samples: list[str] = []
    for page in pages:
        for line in page.lines:
            for red, text in line.segments:
                if red:
                    samples.append(f"p{page.number} {text!r}")
                    if len(samples) >= limit:
                        return samples
    return samples


# ---------------------------------------------------------------------------
# Input discovery and integrity checks
# ---------------------------------------------------------------------------


def pdf_files(folder: Path) -> list[Path]:
    """Return the PDF files in a folder, sorted by filename."""
    return sorted(
        (
            path
            for path in folder.iterdir()
            if path.is_file() and path.suffix.lower() == ".pdf"
        ),
        key=lambda path: (path.name.lower(), path.name),
    )


def configured_exams() -> list[tuple[str, str, Path]]:
    """Return (exam id, role, PDF path) for every file in course.exams."""
    exams = COURSE.get("exams")
    if not isinstance(exams, dict) or not exams:
        raise RuntimeError(
            "config.json course.exams must list at least one exam"
        )
    entries: list[tuple[str, str, Path]] = []
    for exam_id, entry in exams.items():
        if not isinstance(entry, dict):
            raise RuntimeError(
                f"config.json course.exams[{exam_id!r}] must be an object"
            )
        for role, key in (("question", "question"), ("solution", "solutions")):
            relative = entry.get(key)
            if not isinstance(relative, str) or not relative.strip():
                raise RuntimeError(
                    f"config.json course.exams[{exam_id!r}].{key} "
                    "must be a file name"
                )
            path = RAW / relative
            if path.suffix.lower() != ".pdf":
                raise RuntimeError(f"not a PDF: {relative}")
            entries.append((exam_id, role, path))
    return entries


def check_course_config() -> list[str]:
    """Return config problems for the course block and the exam format."""
    problems: list[str] = []
    exams = COURSE.get("exams")
    if not isinstance(exams, dict) or not exams:
        return ["config.json course.exams must list at least one exam"]
    exam_ids = list(exams)
    wanted = CONFIG.get("exam_ids") or exam_ids
    if list(wanted) != exam_ids:
        problems.append(
            "config.json exam_ids must match the keys and order of "
            "course.exams (or be omitted)"
        )
    if FORMAT.get("answer_style") not in ("red", "text"):
        problems.append(
            "config.json course.exam_format.answer_style must be "
            '"red" or "text"'
        )
    if not isinstance(ANSWER_MARKER, str) or not ANSWER_MARKER:
        problems.append(
            "config.json course.exam_format.answer_marker must be a string"
        )
    if POINT_TAG is not None and not isinstance(POINT_TAG, str):
        problems.append(
            "config.json course.exam_format.point_tag must be a regex or null"
        )
    ignored = COURSE.get("ignored_pdfs", [])
    if not isinstance(ignored, list) or not all(
        isinstance(value, str) and value.strip() for value in ignored
    ):
        problems.append("config.json course.ignored_pdfs must be a list of paths")
    else:
        for value in ignored:
            path = (RAW / value).resolve()
            if not path.is_relative_to(RAW.resolve()):
                problems.append(
                    f"config.json course.ignored_pdfs path escapes raw/: {value}"
                )
    return problems


def load_expected_hashes() -> set[str]:
    """Read the SHA-256 values from the raw-data hash manifest."""
    if not HASH_CSV.is_file():
        raise RuntimeError(f"missing hash manifest: {rel(HASH_CSV)}")
    with HASH_CSV.open("r", encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))

    expected: set[str] = set()
    for row in rows:
        algorithm = (row.get("Algorithm") or "").strip().upper()
        digest = (row.get("Hash") or "").strip().upper()
        if algorithm != "SHA256":
            raise RuntimeError(
                f"unexpected hash algorithm in {rel(HASH_CSV)}: {algorithm!r}"
            )
        if not re.fullmatch(r"[0-9A-F]{64}", digest):
            raise RuntimeError(
                f"malformed SHA-256 in {rel(HASH_CSV)}: {digest!r}"
            )
        expected.add(digest)
    return expected


def write_hash_manifest(paths: list[Path]) -> None:
    """Write the SHA-256 manifest for the configured PDFs, raw-relative."""
    rows = [
        {
            "Algorithm": "SHA256",
            "Hash": sha256(path),
            "Path": path.relative_to(RAW).as_posix(),
        }
        for path in sorted(set(paths), key=lambda item: item.relative_to(RAW).as_posix())
    ]
    HASH_CSV.parent.mkdir(parents=True, exist_ok=True)
    with HASH_CSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["Algorithm", "Hash", "Path"],
            lineterminator="\n",
            quoting=csv.QUOTE_ALL,
        )
        writer.writeheader()
        writer.writerows(rows)


SURVEY_FIELDS = [
    "file",
    "pages",
    "words",
    "red_words",
    "answer_lines",
    "solution_lines",
    "part_labels",
    "point_tags",
    "first_line",
]
PART_LABEL_HINT = re.compile(r"\(\s*[A-Za-z]{1,4}\s*\)")
POINT_TAG_HINT = re.compile(
    r"[\[(]?\s*[0-9]+(?:\.[0-9]+)?\s*(?:Pts?|points?|marks?)\s*[\])]?",
    re.IGNORECASE,
)
ANSWER_LINE_HINT = re.compile(r"^\s*(?:answer|answers)\b", re.IGNORECASE | re.MULTILINE)
SOLUTION_LINE_HINT = re.compile(r"^\s*(?:solution|solutions)\b", re.IGNORECASE | re.MULTILINE)


def hint_list(pattern: re.Pattern[str], text: str, limit: int = 8) -> str:
    """Up to `limit` distinct matches, joined with ';'."""
    seen: list[str] = []
    for match in pattern.finditer(text):
        value = match.group(0).strip()
        if value not in seen:
            seen.append(value)
        if len(seen) >= limit:
            break
    return ";".join(seen)


def survey_pdf(pdf_path: Path) -> dict[str, object]:
    """Extract one PDF for the setup proposal and return its summary row."""
    with pdfplumber.open(pdf_path) as pdf:
        pages = extract_pages(pdf)
    text = "\n".join(page.text or "" for page in pages)
    red_words = sum(
        1
        for page in pages
        for line in page.lines
        for word in line.words
        if is_red(word_color(word))
    )
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    relative = pdf_path.relative_to(RAW).with_suffix(".md")
    out_path = SURVEY_OUT / relative
    out_path.parent.mkdir(parents=True, exist_ok=True)
    parts = [
        f"# {pdf_path.stem}",
        "",
        f"- Source: `{rel(pdf_path)}`",
        f"- Pages: {len(pages)}",
        "",
    ]
    for page in pages:
        parts.append(f"## page {page.number}\n\n{page.text or '<!-- no extractable text -->'}\n")
    out_path.write_text("\n".join(parts).rstrip() + "\n", encoding="utf-8", newline="\n")
    return {
        "file": relative.as_posix(),
        "pages": len(pages),
        "words": sum(page.words for page in pages),
        "red_words": red_words,
        "answer_lines": len(ANSWER_LINE_HINT.findall(text)),
        "solution_lines": len(SOLUTION_LINE_HINT.findall(text)),
        "part_labels": hint_list(PART_LABEL_HINT, text),
        "point_tags": hint_list(POINT_TAG_HINT, text),
        "first_line": lines[0][:120] if lines else "",
    }


def survey() -> int:
    """Convert every PDF under raw/ to derived/survey/ and write the summary."""
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    print(f"{COURSE_NAME}: PDF survey")
    if not RAW.is_dir():
        print(f"ERROR: missing raw folder: {rel(RAW)}")
        return 1
    pdfs = sorted(
        (path for path in RAW.rglob("*") if path.is_file() and path.suffix.lower() == ".pdf"),
        key=lambda path: rel(path),
    )
    if not pdfs:
        print(f"ERROR: no PDFs under {rel(RAW)}")
        return 1
    SURVEY_OUT.mkdir(parents=True, exist_ok=True)
    RESULTS.mkdir(parents=True, exist_ok=True)
    rows: list[dict[str, object]] = []
    problems = 0
    for index, path in enumerate(pdfs, start=1):
        print(f"[{index:>2}/{len(pdfs)}] {rel(path)}")
        try:
            row = survey_pdf(path)
            rows.append(row)
            print(
                f"    {row['pages']} pages | {row['words']:,} words | "
                f"{row['red_words']:,} red words | "
                f"answer lines {row['answer_lines']} | solution lines {row['solution_lines']}"
            )
        except Exception as exc:  # noqa: BLE001 - report and keep going
            problems += 1
            print(f"    !! FAILED: {type(exc).__name__}: {exc}")
    with SURVEY_CSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=SURVEY_FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"\nWrote {rel(SURVEY_CSV)} ({len(rows)} rows)")
    print(f"Wrote {rel(SURVEY_OUT)}/ ({len(rows)} Markdown files)")
    if problems:
        print(f"ERROR: {problems} PDF(s) failed")
        return 1
    return 0


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    if SURVEY:
        return survey()

    print(f"{CONFIG['course']['name']} PDF -> Markdown")
    print(f"Python {sys.version.split()[0]} | pdfplumber {pdfplumber.__version__}")
    print(f"Raw: {rel(RAW)}")
    print(f"Output: {rel(SLIDES_OUT)}, {rel(EXAMS_OUT)}")
    print()

    config_problems = check_course_config()
    if not RAW.is_dir():
        config_problems.append(f"missing raw folder: {rel(RAW)}")
    if SLIDES_RAW is None or not SLIDES_RAW.is_dir():
        config_problems.append(f"missing slide folder: {rel(SLIDES_RAW or RAW)}")
    try:
        exams = configured_exams()
    except RuntimeError as exc:
        config_problems.append(str(exc))
        exams = []
    if config_problems:
        print("ERROR: config.json / raw data:")
        for problem in config_problems:
            print(f"  - {problem}")
        return 1

    slide_pdfs = pdf_files(SLIDES_RAW)
    exam_paths = sorted({path for _, _, path in exams}, key=lambda p: (p.name.lower(), p.name))
    role: dict[Path, str] = {}
    for _, exam_role, path in exams:
        if path in role:
            print(f"ERROR: {rel(path)} is listed twice in config.json course.exams")
            return 1
        role[path] = exam_role
        if not path.is_file():
            print(f"ERROR: missing raw file: {rel(path)}")
            return 1
    all_pdfs = slide_pdfs + exam_paths
    print(
        f"Found: {len(slide_pdfs)} slide PDFs, {len(exam_paths)} exam PDFs "
        f"({len(all_pdfs)} total)"
    )

    ignored_paths = {
        (RAW / value).resolve()
        for value in (COURSE.get("ignored_pdfs") or [])
    }
    for path in sorted(ignored_paths, key=lambda item: rel(item)):
        if path.is_file():
            print(f"Skipped: {rel(path)} (ignored by course.ignored_pdfs)")
        else:
            print(f"WARNING: ignored PDF not found: {rel(path)}")
    print()

    listed = set(all_pdfs)
    unlisted = sorted(
        (
            path
            for path in RAW.rglob("*")
            if path.is_file()
            and path.suffix.lower() == ".pdf"
            and path not in listed
            and path.resolve() not in ignored_paths
        ),
        key=lambda path: rel(path),
    )
    if unlisted:
        print(f"ERROR: {len(unlisted)} PDF(s) under {rel(RAW)} are not listed in config.json course:")
        for path in unlisted:
            print(f"  - {rel(path)}")
        return 1

    skipped = sorted(
        (
            path
            for path in RAW.rglob("*")
            if path.is_file() and path.suffix.lower() != ".pdf"
        ),
        key=lambda path: rel(path),
    )
    for path in skipped:
        print(f"Skipped: {rel(path)} (not a PDF)")
    print()

    if not HASH_CSV.is_file():
        write_hash_manifest(all_pdfs)
        print(f"Wrote hash manifest: {rel(HASH_CSV)} ({len(all_pdfs)} PDFs)")
    expected = load_expected_hashes()
    before = {path: sha256(path) for path in all_pdfs}
    actual = set(before.values())
    missing = expected - actual
    extra = actual - expected
    if missing or extra:
        print(f"ERROR: hash mismatch against {rel(HASH_CSV)}")
        if missing:
            print(f"  hashes missing from raw data: {len(missing)}")
        if extra:
            print(f"  hashes not in manifest: {len(extra)}")
        return 1
    print(f"Raw SHA-256: {len(actual)}/{len(expected)} match {rel(HASH_CSV)}")
    print()

    for folder in (SLIDES_OUT, EXAMS_OUT, RESULTS):
        folder.mkdir(parents=True, exist_ok=True)

    rows: list[dict] = []
    problems: list[str] = []
    seen_outputs: set[Path] = set()
    files_read = 0
    total_pts_tokens = 0
    total = len(all_pdfs)

    for index, pdf_path in enumerate(all_pdfs, start=1):
        file_role = role.get(pdf_path, "slide")
        is_slide = file_role == "slide"
        is_solution = file_role == "solution"
        out_dir = SLIDES_OUT if is_slide else EXAMS_OUT
        label = "slide" if is_slide else "page"

        print(f"[{index:>2}/{total}] {rel(pdf_path)}")
        try:
            with pdfplumber.open(pdf_path) as pdf:
                pages = extract_pages(pdf)
            files_read += 1

            colors: Counter = Counter()
            for page in pages:
                colors.update(page.colors)

            answer_color = None
            if is_solution:
                if ANSWER_STYLE == "red":
                    answer_color = print_color_report(pdf_path.name, colors)
                    samples = red_samples(pages)
                    if samples:
                        print("      red samples: " + "; ".join(samples))
                else:
                    print(f"      text answer marker: {ANSWER_MARKER!r}")

            markdown, answer_count = build_markdown(
                pdf_path,
                pages,
                label,
                before[pdf_path],
                answer_color,
            )

            out_path = out_dir / (pdf_path.stem + ".md")
            if out_path in seen_outputs:
                raise RuntimeError(f"duplicate output path: {rel(out_path)}")
            seen_outputs.add(out_path)
            out_path.write_text(markdown, encoding="utf-8", newline="\n")

            total_words = sum(page.words for page in pages)
            near_empty = sum(
                1 for page in pages if page.words < NEAR_EMPTY_WORDS
            )
            pts_tokens = sum(page.pts_tokens for page in pages)
            total_pts_tokens += pts_tokens
            solution_boxes = (
                sum(page.solution_labels for page in pages)
                if is_solution
                else 0
            )

            rows.append(
                {
                    "file": rel(out_path),
                    "pages": len(pages),
                    "words": total_words,
                    "near_empty_pages": near_empty,
                    "answer_count": answer_count,
                    "solution_box_count": solution_boxes,
                }
            )

            print(
                f"         -> {len(pages)} pages | {total_words:,} words | "
                f"{near_empty} near-empty | {answer_count} answers | "
                f"{solution_boxes} solution boxes"
            )
            print(f"         -> {rel(out_path)}")

            written = out_path.read_text(encoding="utf-8")
            for problem in verify_markdown(
                written,
                label,
                len(pages),
                answer_count,
                solution_boxes if is_solution else None,
                pts_tokens,
            ):
                problems.append(f"{rel(out_path)}: {problem}")
        except Exception as exc:  # noqa: BLE001 - report and keep going
            problems.append(
                f"{rel(pdf_path)}: {type(exc).__name__}: {exc}"
            )
            print(f"         !! FAILED: {type(exc).__name__}: {exc}")
        print()

    after = {path: sha256(path) for path in all_pdfs}
    if after != before:
        changed = [
            rel(path) for path in all_pdfs if after[path] != before[path]
        ]
        problems.append(f"raw PDFs changed: {', '.join(changed)}")
        print(f"Raw SHA-256 after: MISMATCH ({len(changed)} changed)")
    else:
        print(f"Raw SHA-256 after: {len(after)}/{len(before)} unchanged")
    print()

    with SUMMARY_CSV.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=SUMMARY_FIELDS,
            lineterminator="\n",
        )
        writer.writeheader()
        writer.writerows(rows)
    print(f"Summary: {rel(SUMMARY_CSV)} ({len(rows)} rows)")
    print()

    slide_rows = sum(
        1 for row in rows if row["file"].startswith("derived/slides/")
    )
    exam_rows = sum(
        1 for row in rows if row["file"].startswith("derived/exams/")
    )
    print("Totals")
    print(f"  files read:       {files_read}/{total}")
    print(f"  files written:    {len(rows)}/{total}")
    print(f"  slides written:   {slide_rows}")
    print(f"  exams written:    {exam_rows}")
    print(f"  pages:            {sum(row['pages'] for row in rows):,}")
    print(f"  words:            {sum(row['words'] for row in rows):,}")
    print(
        f"  near-empty pages: "
        f"{sum(row['near_empty_pages'] for row in rows):,}"
    )
    print(
        f"  answer blocks:    "
        f"{sum(row['answer_count'] for row in rows):,}"
    )
    print(
        f"  solution boxes:   "
        f"{sum(row['solution_box_count'] for row in rows):,}"
    )
    print(f"  point tags:       {total_pts_tokens:,}")

    if problems:
        print()
        print(f"Problems ({len(problems)}):")
        for problem in problems:
            print(f"  - {problem}")
        return 1

    print()
    print("Done.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
