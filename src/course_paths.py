"""Resolve one course folder and load the design config plus its course block.

Every script in src/ calls this once at import, so one command works on any
course under courses/:

    uv run python src/<script>.py --course <name>

With no --course, the only folder under courses/ is used; several folders
without --course is an error. This module only resolves paths and loads
configuration; it computes nothing.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COURSES = ROOT / "courses"


def _course_argument(argv: list[str] | None = None) -> str | None:
    """The --course value in argv, in either --course NAME or --course=NAME form."""
    args = list(sys.argv[1:] if argv is None else argv)
    for index, arg in enumerate(args):
        if arg == "--course":
            if index + 1 >= len(args):
                raise SystemExit("error: --course needs a course name")
            return args[index + 1]
        if arg.startswith("--course="):
            return arg.split("=", 1)[1]
    return None


def course_root(name: str | None = None,
                argv: list[str] | None = None) -> tuple[str, Path]:
    """Return (course name, courses/<name>) or stop with a clear error."""
    if name is None:
        name = _course_argument(argv)
    if name is None:
        names = sorted(p.name for p in COURSES.iterdir() if p.is_dir()) if COURSES.is_dir() else []
        if len(names) == 1:
            name = names[0]
        elif not names:
            raise SystemExit("error: no course folder under courses/")
        else:
            raise SystemExit(
                f"error: {len(names)} course folders under courses/ "
                f"({', '.join(names)}); pass --course <name>"
            )
    path = COURSES / name
    if not path.is_dir():
        raise SystemExit(f"error: no such course: courses/{name}")
    return name, path


def load_config(course: Path) -> dict:
    """Root config.json (design defaults) with the course block and course keys."""
    design = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
    spec = json.loads((course / "course.json").read_text(encoding="utf-8"))
    cfg = dict(design)
    if "course" in spec:
        cfg["course"] = spec["course"]
        for key, value in spec.items():
            if key != "course":
                cfg[key] = value
    else:
        cfg["course"] = spec
    return cfg
