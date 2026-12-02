"""00_snapshot.py - SHA-256 fingerprint of the repository, and a course-scoped diff.

Written for V2 step 3b. It adds no analysis. Two modes:

    uv run python src/00_snapshot.py --write BEFORE
        Hash every file under the repository except .git/, .venv/,
        __pycache__/ and *.pyc, and write one sorted line per file:
        <sha256>  <path relative to the repository root, with "/">

    uv run python src/00_snapshot.py --compare BEFORE AFTER --course <name>
        Read the two lists and print every file changed, added or removed
        outside courses/<name>/.  Exit 0 when nothing outside the course
        changed, 1 otherwise.  Differences inside the course are counted but
        not printed as failures.

The snapshot files themselves are skipped when they lie inside the repository,
so a snapshot never includes its own output. --course defaults to the only
folder under courses/; several folders without --course is an error. Standard
library only, no model calls.
"""
from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from course_paths import course_root  # noqa: E402

SKIP_DIRS = {".git", ".venv", "__pycache__"}
LINE = "{digest}  {path}"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def snapshot(skip: set[Path]) -> dict[str, str]:
    """Every file under ROOT except the skipped folders, as path -> digest."""
    files: dict[str, str] = {}
    for path in sorted(ROOT.rglob("*")):
        rel = path.relative_to(ROOT)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        if path.suffix.lower() == ".pyc":
            continue
        if path in skip or not path.is_file() or path.is_symlink():
            continue
        files[rel.as_posix()] = sha256(path)
    return files


def write_list(target: Path) -> int:
    skip = {target.resolve()} if target.resolve().is_relative_to(ROOT.resolve()) else set()
    files = snapshot(skip)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8", newline="\n") as handle:
        for rel in sorted(files):
            handle.write(LINE.format(digest=files[rel], path=rel) + "\n")
    print(f"wrote {target} ({len(files)} files)")
    return 0


def read_list(path: Path) -> dict[str, str]:
    out: dict[str, str] = {}
    with path.open("r", encoding="utf-8") as handle:
        for number, line in enumerate(handle, 1):
            line = line.rstrip("\n")
            if not line:
                continue
            digest, _, rel = line.partition("  ")
            if len(digest) != 64 or not rel:
                raise SystemExit(f"error: {path} line {number} is not '<sha256>  <path>'")
            out[rel] = digest
    return out


def compare(before_path: Path, after_path: Path, course_name: str) -> int:
    before = read_list(before_path)
    after = read_list(after_path)
    prefix = f"courses/{course_name}/"
    changed = sorted(p for p in before.keys() & after.keys() if before[p] != after[p])
    added = sorted(after.keys() - before.keys())
    removed = sorted(before.keys() - after.keys())

    def outside(paths: list[str]) -> list[str]:
        return [p for p in paths if not p.startswith(prefix)]

    out_changed, out_added, out_removed = outside(changed), outside(added), outside(removed)
    in_changed, in_added, in_removed = (
        len(changed) - len(out_changed),
        len(added) - len(out_added),
        len(removed) - len(out_removed),
    )
    print(f"before: {len(before)} files; after: {len(after)} files")
    print(f"inside {prefix}: {in_changed} changed, {in_added} added, {in_removed} removed")
    for label, paths in (("changed", out_changed), ("added", out_added), ("removed", out_removed)):
        for path in paths:
            print(f"  {label}: {path}")
    print(f"outside {prefix}: {len(out_changed)} changed, {len(out_added)} added, "
          f"{len(out_removed)} removed")
    if out_changed or out_added or out_removed:
        print(f"FAIL: something outside {prefix} changed")
        return 1
    print(f"PASS: nothing outside {prefix} changed")
    return 0


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="SHA-256 snapshot and course-scoped diff.")
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", metavar="OUT", help="write the SHA-256 list to OUT")
    mode.add_argument("--compare", nargs=2, metavar=("BEFORE", "AFTER"),
                      help="compare two lists")
    ap.add_argument("--course", metavar="NAME",
                    help="course under courses/ (default: the only one)")
    args = ap.parse_args()
    if args.write:
        return write_list(Path(args.write))
    name, _ = course_root(args.course)
    return compare(Path(args.compare[0]), Path(args.compare[1]), name)


if __name__ == "__main__":
    raise SystemExit(main())
