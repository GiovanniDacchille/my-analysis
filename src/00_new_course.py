#!/usr/bin/env python
"""Create one new course folder and unpack the PDFs from a zip into raw/.

Run from the repository root with:

    uv run python src/00_new_course.py --course <name> --zip <path>

What it does
------------
1. Refuses if courses/<name>/ already exists, before creating anything.
2. Checks the zip: every member must be a relative path inside the course's
   raw/ folder; only .pdf files are extracted, other files are counted and
   ignored. Duplicate target paths (case-insensitive, because this runs on
   Windows too) are refused.
3. Creates courses/<name>/ with raw/, derived/, hand/, results/ and runs/.
4. Extracts the PDFs, preserving their relative folders inside raw/.
5. Prints the course, the PDFs written and the ignored member count.

It never touches another course and never writes outside courses/<name>/.
Standard library only.  It writes no sources_hashes.csv: src/01_convert.py
writes that when it is missing.
"""
from __future__ import annotations

import argparse
import re
import shutil
import sys
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
COURSES = ROOT / "courses"
NAME_RE = re.compile(r"^[a-z0-9][a-z0-9_-]*$")
SUBFOLDERS = ("raw", "derived", "hand", "results", "runs")


class InputError(Exception):
    """A problem with the name, the zip or one of its members."""


def checked_name(name: str) -> str:
    """A single lowercase folder-safe token, with no path separators."""
    if not NAME_RE.fullmatch(name):
        raise InputError(
            f"course name {name!r} must be one token of lowercase letters, "
            "digits, '_' or '-', starting with a letter or digit"
        )
    return name


def member_path(info: zipfile.ZipInfo) -> PurePosixPath | None:
    """Return the safe relative path of a zip member, or None for a folder."""
    raw = info.filename.replace("\\", "/")
    if not raw or raw.endswith("/"):
        return None
    path = PurePosixPath(raw)
    if path.is_absolute() or re.match(r"^[A-Za-z]:", raw):
        raise InputError(f"zip member has an absolute path: {info.filename!r}")
    if any(part in ("", ".", "..") for part in path.parts):
        raise InputError(f"zip member escapes the course folder: {info.filename!r}")
    return path


def plan_members(archive: zipfile.ZipFile) -> tuple[list[tuple[zipfile.ZipInfo, PurePosixPath]], int]:
    """Validate every member and return the PDFs plus the ignored-file count."""
    pdfs: list[tuple[zipfile.ZipInfo, PurePosixPath]] = []
    ignored = 0
    seen: dict[str, str] = {}
    for info in archive.infolist():
        path = member_path(info)
        if path is None:
            continue
        if path.suffix.lower() != ".pdf":
            ignored += 1
            continue
        key = path.as_posix().lower()
        if key in seen:
            raise InputError(
                "two zip members would write the same file: "
                f"{seen[key]!r} and {path.as_posix()!r}"
            )
        seen[key] = path.as_posix()
        pdfs.append((info, path))
    if not pdfs:
        raise InputError("the zip holds no PDF files")
    return pdfs, ignored


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Create a course folder from a zip of PDFs.")
    ap.add_argument("--course", required=True, metavar="NAME")
    ap.add_argument("--zip", required=True, metavar="PATH")
    args = ap.parse_args()

    try:
        name = checked_name(args.course)
        target = COURSES / name
        if target.exists():
            raise InputError(f"courses/{name} already exists; refusing to touch it")
        archive_path = Path(args.zip).expanduser()
        if not archive_path.is_file():
            raise InputError(f"no such zip: {archive_path}")
        if not COURSES.is_dir():
            raise InputError("the repository has no courses/ folder")
        with zipfile.ZipFile(archive_path) as archive:
            pdfs, ignored = plan_members(archive)
            try:
                target.mkdir()
            except FileExistsError as exc:
                raise InputError(
                    f"courses/{name} appeared while starting; refusing to touch it"
                ) from exc
            for folder in SUBFOLDERS:
                (target / folder).mkdir()
            raw = target / "raw"
            written: list[str] = []
            for info, path in pdfs:
                destination = raw.joinpath(*path.parts)
                destination.parent.mkdir(parents=True, exist_ok=True)
                with archive.open(info) as source, destination.open("wb") as out:
                    shutil.copyfileobj(source, out)
                written.append(path.as_posix())
    except (InputError, zipfile.BadZipFile, OSError) as exc:
        print(f"ERROR: {exc}")
        return 1

    print(f"Created courses/{name}/")
    print(f"  zip: {archive_path}")
    print(f"  PDFs written: {len(written)}")
    for path in written:
        print(f"    raw/{path}")
    if ignored:
        print(f"  ignored non-PDF members: {ignored}")
    print("  folders: raw, derived, hand, results, runs")
    print("No sources_hashes.csv yet: src/01_convert.py writes it when it runs.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
