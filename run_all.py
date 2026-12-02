"""run_all.py - run the pipeline in order, check each step, stop at the first failure.

Written by Claude (chat) on 12/02/2026, after the results were known. It adds no
analysis: it only runs the scripts in src/ in the order of plan.md "Pipeline" and
checks what they print.

The course is one folder under courses/; every path below is inside it:

  uv run python run_all.py --course <name>
      Analysis mode. Reruns everything that follows the agents and my hand labels:
      validation (03, 03i), agreement (07, 07b), the analysis (04, 05, 06), the
      independent recompute (08), the value summary (10) and the figures (11).
      No model is called. On the committed data every output comes out the same.

  uv run python run_all.py --course <name> --from-raw
      Whole-pipeline mode, from the PDFs in courses/<name>/raw/. Every script stage
      runs by itself. At each stage that needs an agent (OpenCode) or a person (hand
      labels, the agent tests) it checks whether that stage's files are already there:
      if yes it goes on, if no it prints exactly what to do and stops. Run it again
      after doing it, and it continues from there.
      Sampling scripts (02b, 02c, 03b, 03h) only run if their output does not exist
      yet, so a rerun can never overwrite a sample I have already hand-labelled.

  --course defaults to the only folder under courses/; several folders without
  --course is an error.  --list prints the steps of the chosen mode and exits.

Every step prints its name, the command, and the check. Standard library only.
"""
import argparse
import csv
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
from course_paths import course_root, load_config  # noqa: E402

PY = sys.executable


# ---------------------------------------------------------------- checks
def outputs_exist(course: Path, *paths):
    return all((course / p).exists() for p in paths)


def every_input_has_output(course: Path, in_dir, pattern, out_dir):
    ins = sorted((course / in_dir).glob(pattern))
    missing = [p.name for p in ins if not (course / out_dir / p.name).is_file()]
    return bool(ins) and not missing, f"{len(ins) - len(missing)} of {len(ins)} done" + (
        f"; missing e.g. {', '.join(missing[:3])}" if missing else "")


def cards_done(course: Path):
    lectures = course / "derived" / "lectures.csv"
    if not lectures.is_file():
        return False, "courses/<course>/derived/lectures.csv missing (run src/01b_lectures.py)"
    with open(lectures, newline="", encoding="utf-8-sig") as f:
        ids = [row.get("lecture_id", "") for row in csv.DictReader(f)]
    missing = [i for i in ids if not (course / "derived" / "cards" / f"{i}.csv").is_file()]
    return bool(ids) and not missing, (
        f"{len(ids) - len(missing)} of {len(ids)} lecture card files"
        + (f"; missing e.g. {', '.join(missing[:3])}" if missing else "")
    )


def hand_filled(course: Path, path, cols):
    p = course / path
    if not p.is_file():
        return False, f"{path} missing"
    with open(p, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    empty = sum(1 for r in rows if any(not (r.get(c) or "").strip() for c in cols))
    return bool(rows) and empty == 0, f"{path}: {len(rows)} rows, {empty} still empty"


# ---------------------------------------------------------------- steps
# kind: script = run and check; sample = run only if outputs are missing;
#       agent / hand = a stage done outside this script: check it is done, else stop.
def build_steps(course_name: str, config: dict):
    course = ROOT / "courses" / course_name
    raw_dir = config["course"]["raw_dir"]

    def script(name, *args, expect=None):
        return {"kind": "script", "name": name,
                "cmd": [PY, f"src/{name}.py", "--course", course_name, *args],
                "expect": expect}

    def outputs(*paths):
        return lambda: (outputs_exist(course, *paths), ", ".join(f"courses/{course_name}/{p}" for p in paths))

    analysis = [
        script("03_validate"),
        script("03i_validate_coverage"),
        script("07_agreement"),
        script("07b_coverage_agreement"),
        script("04_target_mix"),
        script("05_decks"),
        script("06_score"),
        script("08_recompute", expect="08 RESULT: PASS"),
        script("10_value_summary"),
        script("11_figures"),
    ]

    from_raw = [
        {"kind": "hand", "name": "raw data",
         "done": outputs(f"{raw_dir}/sources_hashes.csv"),
         "todo": "Put the slide and exam PDFs in courses/<course>/raw/ and their SHA-256 list in "
                 "sources_hashes.csv (courses/<course>/README.md says where they come from)."},
        script("01_convert"),
        script("01b_lectures"),
        script("02_split_items"),
        {"kind": "sample", "name": "02b_sample", "cmd": [PY, "src/02b_sample.py", "--course", course_name],
         "outputs": ["derived/dev_items.csv", "hand/hand_labels_exam.csv"]},
        {"kind": "sample", "name": "02c_sample_check", "cmd": [PY, "src/02c_sample_check.py", "--course", course_name],
         "outputs": ["hand/check_items.csv"]},
        {"kind": "hand", "name": f"hand labels on exam items (codebook check + {config['samples']['hand_exam']} items)",
         "done": lambda: hand_filled(course, "hand/hand_labels_exam.csv", ["type", "difficulty", "needs_figure"]),
         "todo": "Label every row of courses/<course>/hand/hand_labels_exam.csv yourself with codebook.md, no AI; "
                 "also check_items_me.csv for the codebook check (plan.md, Tests)."},
        {"kind": "agent", "name": "card writer (stage A)", "done": lambda: cards_done(course),
         "todo": "In OpenCode, for each row of courses/<course>/derived/lectures.csv: start a card-writer run with the "
                 "lecture id and the slide path, one lecture per session (plan.md, row A). "
                 "Check each file before the next."},
        script("03a_merge_cards"),
        {"kind": "sample", "name": "03b_sample_cards", "cmd": [PY, "src/03b_sample_cards.py", "--course", course_name],
         "outputs": ["hand/hand_labels_cards.csv"]},
        {"kind": "hand", "name": f"hand labels on {config['samples']['hand_cards']} random cards",
         "done": lambda: hand_filled(course, "hand/hand_labels_cards_me.csv", ["type", "difficulty", "needs_figure"]),
         "todo": "Copy courses/<course>/hand/hand_labels_cards.csv to hand_labels_cards_me.csv and label it yourself, no AI, "
                 "before any model label exists."},
        script("03c_make_batches"),
        {"kind": "agent", "name": "labeller tests L1-L4",
         "done": outputs("results/label_tests.md"),
         "todo": "Run uv run python src/03d_make_label_tests.py --course <course>, then the labeller on each test file "
                 "with /label in a runner session, then uv run python src/03e_compare_label_tests.py --course <course>. "
                 "Read the verdicts against plan.md before going on."},
        {"kind": "agent", "name": "labeller (stage B)",
         "done": lambda: every_input_has_output(course, "derived/label_batches", "batch_*.csv", "derived/labels"),
         "todo": "In OpenCode: runner agent, model as in plan.md, then one message per batch: "
                 "/label courses/<course>/derived/label_batches/batch_NNN.csv . One batch at a time."},
        script("03_validate"),
        script("07_agreement"),
        script("03g_shortlist"),
        {"kind": "sample", "name": "03h_sample_coverage", "cmd": [PY, "src/03h_sample_coverage.py", "--course", course_name],
         "outputs": ["hand/hand_coverage_items.csv", "hand/hand_coverage_cards.csv"]},
        {"kind": "hand", "name": f"my {config['samples']['coverage']} coverage judgements",
         "done": lambda: hand_filled(course, "hand/hand_coverage_items_me.csv", ["coverage"]),
         "todo": "Copy courses/<course>/hand/hand_coverage_items.csv to hand_coverage_items_me.csv and judge each item "
                 "yourself with coverage.md, no AI, before any examiner run."},
        {"kind": "agent", "name": "examiner tests E1-E3",
         "done": outputs("results/examiner_tests.md"),
         "todo": "Run uv run python src/03j_make_examiner_tests.py --course <course>, the examiner on each test file "
                 "with /examine in a runner session, then uv run python src/03k_compare_examiner_tests.py --course <course>. "
                 "Read the verdicts first."},
        {"kind": "agent", "name": "examiner (stage C)",
         "done": lambda: every_input_has_output(course, "derived/exam_batches", "ebatch_*.csv", "derived/coverage"),
         "todo": "In OpenCode: runner agent, then one message per batch: "
                 "/examine courses/<course>/derived/exam_batches/ebatch_NNN.csv . One batch at a time."},
    ] + analysis[1:] + [
        {"kind": "agent", "name": "run 2 (coordinator alone, optional)",
         "done": outputs("runs/run2/progress.md", "runs/run2/run_comparison.md"),
         "todo": "Optional: commit everything, open a new OpenCode session with the coordinator agent "
                 "(model as in plan.md) and type /run-pipeline."},
    ]
    return analysis, from_raw


# ---------------------------------------------------------------- runner
def run_script(step):
    print(f"   $ {' '.join(['uv run python'] + step['cmd'][1:])}")
    res = subprocess.run(step["cmd"], cwd=ROOT, capture_output=True, text=True,
                         encoding="utf-8", errors="replace")
    tail = (res.stdout or "").strip().splitlines()[-3:]
    for line in tail:
        print(f"     | {line}")
    if res.returncode != 0:
        err = (res.stderr or "").strip().splitlines()[-5:]
        for line in err:
            print(f"     ! {line}")
        return False, f"exit code {res.returncode}"
    if step.get("expect") and step["expect"] not in (res.stdout or ""):
        return False, f"output does not contain '{step['expect']}'"
    return True, "exit 0" + (f", '{step['expect']}' printed" if step.get("expect") else "")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--course", metavar="NAME",
                    help="course under courses/ (default: the only one)")
    ap.add_argument("--from-raw", action="store_true",
                    help="whole pipeline from the PDFs, pausing at agent/hand stages")
    ap.add_argument("--list", action="store_true", help="list the steps and exit")
    args = ap.parse_args()
    course_name, course = course_root(args.course)
    config = load_config(course)
    analysis, from_raw = build_steps(course_name, config)
    steps = from_raw if args.from_raw else analysis
    mode = "from raw" if args.from_raw else "analysis"
    print(f"run_all.py, {mode} mode, course {course_name}: {len(steps)} steps")
    if args.list:
        for i, s in enumerate(steps, 1):
            print(f"  {i:2}. [{s['kind']}] {s['name']}")
        return 0
    for i, s in enumerate(steps, 1):
        print(f"\n[{i}/{len(steps)}] {s['kind']}: {s['name']}")
        if s["kind"] == "script":
            ok, why = run_script(s)
        elif s["kind"] == "sample":
            if outputs_exist(course, *s["outputs"]):
                print(f"   skipped: {', '.join(s['outputs'])} already exist; the sample is not redrawn "
                      "(it could overwrite hand labels)")
                continue
            ok, why = run_script(s)
        else:
            ok, why = s["done"]()
            print(f"   check: {why}")
            if not ok:
                print(f"\nSTOPPED at step {i}: '{s['name']}' is not done yet.\n   To do: {s['todo']}\n"
                      "   Then run this command again; it continues from here.")
                return 2
            print("   done, going on")
            continue
        print(f"   check: {why}")
        if not ok:
            print(f"\nSTOPPED at step {i} ({s['name']}): {why}. Nothing after it was run.")
            return 1
    print(f"\nAll {len(steps)} steps passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
