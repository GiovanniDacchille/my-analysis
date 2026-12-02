#!/usr/bin/env python
"""Convert the course's slide and exam PDFs to Markdown.

Run from the repository root with:

    uv run python src/01_convert.py

Outputs
-------
data/derived/slides/<original stem>.md
data/derived/exams/<original stem>.md
results/conversion_summary.csv

The raw PDFs are opened read-only. Their SHA-256 hashes are checked before and
after the run against the course's sources_hashes.csv.

Red text in solution PDFs is wrapped in [ANSWER] ... [/ANSWER]. Red text is
identified per word from pdfplumber's non_stroking_color attribute. The
"Solution:" labels themselves are black in these PDFs, so they are counted for
the summary but are not wrapped.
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

ROOT = Path(__file__).resolve().parents[1]
CONFIG = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
RAW = ROOT / CONFIG["course"]["raw_dir"]
SLIDES_RAW = RAW / "slides"
EXAMS_RAW = RAW / "exams"
DERIVED = ROOT / "data" / "derived"
SLIDES_OUT = DERIVED / "slides"
EXAMS_OUT = DERIVED / "exams"
RESULTS = ROOT / "results"
HASH_CSV = RAW / "sources_hashes.csv"
SUMMARY_CSV = RESULTS / "conversion_summary.csv"

ANSWER_OPEN = "[ANSWER]"
ANSWER_CLOSE = "[/ANSWER]"
NEAR_EMPTY_WORDS = 10
X_TOLERANCE = 2.0
Y_TOLERANCE = 3.0
LINE_TOLERANCE = 3.0
BLOCK_GAP_FACTOR = 1.5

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
    """Return a repository-relative POSIX path for logs and the summary CSV."""
    return path.relative_to(ROOT).as_posix()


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
    """Extract text, colours and Solution-label counts from every page."""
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
                solution_labels=len(re.findall(r"Solution\s*:", text)),
                pts_tokens=len(
                    re.findall(
                        r"\[\s*\d+(?:\.\d+)?\s*Pts?\s*\]",
                        normalized,
                    )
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
        boxes = len(re.findall(r"Solution\s*:", markdown))
        if boxes != solution_boxes:
            problems.append(
                f"Solution: count {boxes} != expected {solution_boxes}"
            )

    normalized = re.sub(r"\s+", " ", markdown)
    written_pts = len(
        re.findall(r"\[\s*\d+(?:\.\d+)?\s*Pts?\s*\]", normalized)
    )
    if written_pts != pts_tokens:
        problems.append(
            f"[n Pts] count {written_pts} != expected {pts_tokens}"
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
        key=lambda path: path.name.lower(),
    )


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


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    print(f"{CONFIG['course']['name']} PDF -> Markdown")
    print(f"Python {sys.version.split()[0]} | pdfplumber {pdfplumber.__version__}")
    print(f"Raw: {rel(RAW)}")
    print(f"Output: {rel(SLIDES_OUT)}, {rel(EXAMS_OUT)}")
    print()

    slide_pdfs = pdf_files(SLIDES_RAW)
    exam_pdfs = pdf_files(EXAMS_RAW)
    all_pdfs = slide_pdfs + exam_pdfs
    print(
        f"Found: {len(slide_pdfs)} slide PDFs, {len(exam_pdfs)} exam PDFs "
        f"({len(all_pdfs)} total)"
    )

    skipped: list[Path] = []
    for folder in (RAW, SLIDES_RAW, EXAMS_RAW):
        for path in sorted(folder.iterdir(), key=lambda item: item.name.lower()):
            if path.is_file() and path.suffix.lower() != ".pdf":
                skipped.append(path)
    for path in skipped:
        print(f"Skipped: {rel(path)} (not a PDF)")
    print()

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
        is_slide = pdf_path.parent == SLIDES_RAW
        is_solution = (not is_slide) and ("sol" in pdf_path.stem.lower())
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
                answer_color = print_color_report(pdf_path.name, colors)
                samples = red_samples(pages)
                if samples:
                    print("      red samples: " + "; ".join(samples))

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
        1 for row in rows if row["file"].startswith("data/derived/slides/")
    )
    exam_rows = sum(
        1 for row in rows if row["file"].startswith("data/derived/exams/")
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
    print(f"  [n Pts] tokens:   {total_pts_tokens:,}")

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
