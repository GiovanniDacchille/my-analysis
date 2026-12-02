#!/usr/bin/env python
"""Write the lecture table: lecture id -> slide file.

Run from the repository root with:

    uv run python src/01b_lectures.py

Reads
-----
config.json "course": raw_dir, slides_dir
derived/slides/<slide stem>.md
    One Markdown file per lecture, made by src/01_convert.py.

Writes
------
derived/lectures.csv
    One row per lecture in the slide files' sorted order: lecture_id is L01,
    L02, ... and slide_file is the converted Markdown file name. This is the
    only place a lecture id is defined; the card writer gets the id and the
    file name from its caller, and 03a checks the card files against this table.

The slide PDFs are read by name only (never changed). Sorting ignores case and
falls back to the exact name, so the order is the same on every platform.
"""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

from course_paths import ROOT, course_root, load_config
COURSE_NAME, COURSE_ROOT = course_root()
CONFIG = load_config(COURSE_ROOT)
COURSE = CONFIG["course"]
RAW = COURSE_ROOT / COURSE["raw_dir"]
SLIDES_RAW = RAW / COURSE["slides_dir"]
SLIDES_MD = COURSE_ROOT / "derived" / "slides"
OUT_CSV = COURSE_ROOT / "derived" / "lectures.csv"

FIELDS = ["lecture_id", "slide_file"]
MAX_LECTURES = 99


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


def rel(path: Path) -> str:
    """Return a course-relative POSIX path for messages."""
    for base in (COURSE_ROOT, ROOT):
        try:
            return path.relative_to(base).as_posix()
        except ValueError:
            pass
    return path.as_posix()


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    print(f"{COURSE['name']} slide PDFs -> lecture table")
    print(f"Input:  {rel(SLIDES_RAW)}")
    print(f"Output: {rel(OUT_CSV)}")
    print()

    if not SLIDES_RAW.is_dir():
        print(f"ERROR: missing slide folder: {rel(SLIDES_RAW)}")
        return 1

    slides = pdf_files(SLIDES_RAW)
    print(f"Found {len(slides)} slide PDFs")
    if not slides:
        print(f"ERROR: no slide PDFs in {rel(SLIDES_RAW)}")
        return 1
    if len(slides) > MAX_LECTURES:
        print(
            f"ERROR: {len(slides)} slide PDFs; the lecture ids go up to "
            f"L{MAX_LECTURES:02d} (two digits)"
        )
        return 1

    seen_stems: dict[str, str] = {}
    missing: list[str] = []
    rows: list[dict[str, str]] = []
    for number, pdf in enumerate(slides, start=1):
        stem = pdf.stem
        if stem in seen_stems:
            print(
                f"ERROR: {pdf.name} and {seen_stems[stem]} have the same stem "
                f"{stem!r}; one Markdown file would overwrite the other"
            )
            return 1
        seen_stems[stem] = pdf.name
        md = SLIDES_MD / (stem + ".md")
        if not md.is_file():
            missing.append(rel(md))
        rows.append({"lecture_id": f"L{number:02d}", "slide_file": md.name})

    if missing:
        print(
            f"ERROR: {len(missing)} slide file(s) have no converted Markdown; "
            "run src/01_convert.py first:"
        )
        for path in missing:
            print(f"  - {path}")
        return 1

    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with OUT_CSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    print(
        f"Assigned {len(rows)} lecture ids in sorted file-name order "
        f"(L01..L{len(rows):02d}); 0 PDFs dropped."
    )
    for row in rows[:3]:
        print(f"  {row['lecture_id']}: {row['slide_file']}")
    if len(rows) > 6:
        print("  ...")
    for row in rows[-3:]:
        print(f"  {row['lecture_id']}: {row['slide_file']}")
    print()
    print(f"Wrote {rel(OUT_CSV)} ({len(rows)} rows x {len(FIELDS)} columns)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
