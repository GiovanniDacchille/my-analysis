# V2 step 3a plan (approved 12/02/2026)

Written by the Plan-mode session (DeepSeek V4.1 Flash 1017, variant max) and approved by me with the answers and changes at the end. Saved to a file so a later session can re-read it if this one is compacted or stops.

## 0. Findings that affect the plan
The 37 raw PDFs are not in git. .gitignore has data/raw/, and git ls-files data/raw returns only data/raw/data100/sources_hashes.csv. So it is impossible to git mv all of data/raw/data100. The CSV can be git mv'd; the 37 PDFs must be moved with Move-Item (bytes unchanged), and .gitignore must become courses/*/raw/.
Byte-identity and “old paths nowhere” conflict for files that contain paths. 01_convert.py writes - Source: data/raw/data100/... into 37 derived/slides|exams/*.md files, and writes data/derived/... into conversion_summary.csv. 03e and 03k write input paths into results/label_tests.md and results/examiner_tests.md; 06, 07 and 07b write fixed data/derived/... strings into their reports. If those strings are corrected, those files cannot remain byte-identical after run_all --from-raw. I read the test as: hash-verify the move before rerunning, then rerun and report exactly which files changed because a path inside them changed. If you require post-rerun byte-identity as well, the only way is to keep the old path strings inside the outputs (Option B below).
plan.md and mistakes.md contain old paths and you forbid editing them. plan.md’s Pipeline table still says data/derived/..., results/..., runs/...; mistakes.md is full of old paths. logs/ is excluded by you. So “old paths nowhere” cannot be literally true outside the edited files.
sources_hashes.csv contains absolute old paths (C:\Users\ogguo\my-analysis\data\raw\data100\...). It is a raw input and rule 1 forbids editing it. 01_convert.py compares only the SHA-256 digests, not the paths, so it still works. It will be the one raw file with stale absolute paths.
10_value_summary.py reads logs/sessions/ (44.5 MB), outside courses/. If “scripts read only under courses/<name>/” is literal, this one read is an exception unless we copy the session archive into the course. It also reads results/card_check_sample.md and my hand labels, so it is a Data-100-specific script.
09b_compare_runs.py uses git show 3d2f54a:data/derived/labels/<name> for the old-version section. That must keep the old path because it is a historical commit, not a live path. After the move, git diff 3d2f54a HEAD -- data/derived/labels will list all 55 batches as changed (the whole old folder is gone), not the 21 relabelled ones. I propose pinning the diff to 3d2f54a..b2781a6 (that pair gives exactly the 21) and keeping git show 3d2f54a:data/derived/labels/....
logs/card_counts.csv is course data but lives under logs/. It must move or the card writer would have to write outside courses/. I propose courses/data100/derived/card_counts.csv.
progress.md moves to courses/data100/runs/run2/progress.md, which changes the run-pipeline step-0 contract (?? progress.md becomes a path under runs/run2/) and the coordinator’s write scope. I will update both.
generated/*.md path style. I propose course-relative paths inside course files (derived/..., results/..., raw/...) and full courses/data100/... in root docs. This keeps a course folder portable and matches the existing runs/run2/... strings in sample.csv and run_comparison.md.
The agent permissions cannot be per-course. They will be courses/*/... globs, with the plan’s fingerprint (00_snapshot.py, wired in step 3b) enforcing one course per run.
1. Every file and its new path
The move is 347 files, all byte-identical. The mapping is exact by folder/pattern; every file keeps its name.

From	To	Files
data/raw/data100/slides/*.pdf	courses/data100/raw/slides/*.pdf	25
data/raw/data100/exams/*.pdf	courses/data100/raw/exams/*.pdf	12
data/raw/data100/sources_hashes.csv	courses/data100/raw/sources_hashes.csv	1
data/README.md	courses/data100/README.md	1
data/derived/cards.csv, coverage.csv, dev_items.csv, items.csv, labels.csv, lectures.csv, shortlist.csv	courses/data100/derived/<same name>	7
data/derived/cards/*	courses/data100/derived/cards/*	26
data/derived/slides/*	courses/data100/derived/slides/*	25
data/derived/exams/*	courses/data100/derived/exams/*	12
data/derived/label_batches/batch_001.csv … batch_055.csv	courses/data100/derived/label_batches/<same>	55
data/derived/labels/batch_001.csv … batch_055.csv	courses/data100/derived/labels/<same>	55
data/derived/label_tests/*	courses/data100/derived/label_tests/*	5
data/derived/labels_test/*	courses/data100/derived/labels_test/*	4
data/derived/exam_batches/ebatch_001.csv … ebatch_031.csv	courses/data100/derived/exam_batches/<same>	31
data/derived/exam_tests/*	courses/data100/derived/exam_tests/*	3
data/derived/coverage/ebatch_001.csv … ebatch_031.csv	courses/data100/derived/coverage/<same>	31
data/derived/coverage_test/*	courses/data100/derived/coverage_test/*	3
data/derived/hand_labels_exam.csv	courses/data100/hand/hand_labels_exam.csv	1
data/derived/hand_labels_cards.csv	courses/data100/hand/hand_labels_cards.csv	1
data/derived/hand_labels_cards_me.csv	courses/data100/hand/hand_labels_cards_me.csv	1
data/derived/check_items.csv	courses/data100/hand/check_items.csv	1
data/derived/check_items_me.csv	courses/data100/hand/check_items_me.csv	1
data/derived/hand_coverage_items.csv	courses/data100/hand/hand_coverage_items.csv	1
data/derived/hand_coverage_items_me.csv	courses/data100/hand/hand_coverage_items_me.csv	1
data/derived/hand_coverage_cards.csv	courses/data100/hand/hand_coverage_cards.csv	1
results/* (22 root files, listed below)	courses/data100/results/*	22
results/decks/*	courses/data100/results/decks/*	6
runs/run2/*	courses/data100/runs/run2/*	14
progress.md	courses/data100/runs/run2/progress.md	1
logs/card_counts.csv	courses/data100/derived/card_counts.csv	1
Explicit special names

8 hand files: hand_labels_exam.csv, hand_labels_cards.csv, hand_labels_cards_me.csv, check_items.csv, check_items_me.csv, hand_coverage_items.csv, hand_coverage_items_me.csv, hand_coverage_cards.csv.
22 results/ root files: agreement.csv, agreement_details.md, card_check_sample.md, card_validation.csv, conversion_summary.csv, coverage_agreement.csv, coverage_agreement.md, coverage_validation.csv, data_report.md, decisions.md, examiner_tests.md, fig1_delta_by_round.png, fig2_placebo_means.png, fig3_cards_vs_exam_types.png, fig4_score_and_ceiling.png, headline_check.csv, label_tests.md, scores.csv, target_mix.csv, type_mix.csv, validation_report.csv, value_summary.md.
14 runs/run2/ files: sample.csv, run_comparison.md, inputs/{batch_018,batch_032,batch_055,ebatch_012,ebatch_021,ebatch_029}.csv, labels/{batch_018,batch_032,batch_055}.csv, coverage/{ebatch_012,ebatch_021,ebatch_029}.csv.
25 slide PDFs: [D100 F25] Lec 01 - ... .pdf … Lec 25 - ... .pdf; 12 exam PDFs: the six question/solution pairs from course.json.
runs/ is moved as a whole; only progress.md changes its name/location relative to the old layout.
New files created

courses/data100/course.json
src/course_paths.py (shared --course resolver + config merge)
src/00_snapshot.py
Old paths removed: data/, results/, runs/, progress.md, logs/card_counts.csv.

The move commands: git mv for all tracked files, Move-Item for the 37 ignored PDFs, then update .gitignore to courses/*/raw/. I will not commit.

Move hash check: before the move, SHA-256 every one of the 347 files; after the move, map old→new and compare. Expected 347/347 identical, including the raw PDFs, before any content edit. Then edit courses/data100/README.md (the one moved file that must change) and rerun; the final hash report will name every intentional difference.

2. Scripts
Shared helper: src/course_paths.py

resolve_course(name): --course <name>; if absent, the only folder under courses/; error if none or if several and none given.
load_config(course_root): merge root config.json (design defaults) with courses/<name>/course.json (course block); cfg["course"] is the course block, so the existing CONFIG["course"] code keeps working.
display_path(path): course-relative if under the course, else root-relative, else absolute.
COURSE_ROOT, ROOT.
All 26 scripts

Add --course (scan sys.argv in scripts without argparse; add the argument to 09 and 09b’s argparse; keep 02_split_items --self-test).
Resolve COURSE_ROOT; replace every ROOT / "data" / "derived" with COURSE_ROOT / "derived", every ROOT / "results" with COURSE_ROOT / "results", every ROOT / "runs" with COURSE_ROOT / "runs".
Replace json.loads((ROOT/"config.json")) with load_config(COURSE_ROOT).
Change display_path/rel to course-relative.
Update docstrings and printed/error paths.
Special cases

Script	Change
01_convert.py	RAW = COURSE_ROOT/COURSE["raw_dir"]; Source: line becomes raw/...; conversion_summary.csv file column becomes derived/...; the startswith("data/derived/...") counts become startswith("derived/slides/") / derived/exams/.
01b_lectures.py	raw/slides paths under course.
02b_sample.py	dev_items.csv stays derived/; hand_labels_exam.csv goes to hand/.
02c_sample_check.py	check_items.csv goes to hand/; reads hand/hand_labels_exam.csv.
03b_sample_cards.py	hand_labels_cards.csv goes to hand/.
03h_sample_coverage.py	outputs go to hand/; _guard must allow HAND_DIR as well as DERIVED (currently refuses anything outside data/derived/).
03a_merge_cards.py	COUNTS_CSV becomes COURSE_ROOT/derived/card_counts.csv; error text updated.
03d_make_label_tests.py	CODEBOOK stays root; test files under derived/label_tests/.
03e_compare_label_tests.py	output paths in label_tests.md become course-relative.
03j_make_examiner_tests.py	source/output under derived/.
03k_compare_examiner_tests.py	output paths course-relative; note at line 587 becomes hand/hand_coverage_items_me.csv.
06_score.py	PLAN_PATH stays root; fixed data/derived/... strings in decisions.md become derived/....
07_agreement.py	HAND_DIR for the three hand files; fixed strings become derived/... / hand/....
07b_coverage_agreement.py	HAND_DIR; fixed strings updated.
08_recompute.py, 10_value_summary.py, 11_figures.py	inline ROOT/"data/derived" paths updated; 10 reads hand/; 10’s logs/sessions read is the exception (choice 7).
09_sample_rerun.py, 09b_compare_runs.py	RUN2 = COURSE_ROOT/runs/run2; argparse --course; 09b’s old-commit diff pinned to 3d2f54a..b2781a6, git show keeps data/derived/labels/....
run_all.py	--course; all step commands get --course <name>; all checks use courses/<name>/; hand paths use hand/; raw check uses courses/<name>/raw/; run-2 check uses runs/run2/progress.md; todo messages use full paths.
run_all.py step list stays 31 steps. The run-2 step now checks courses/<name>/runs/run2/progress.md + run_comparison.md; since both move there, --from-raw will pass the whole pipeline without starting any agent.

New src/00_snapshot.py

uv run python src/00_snapshot.py --write BEFORE
uv run python src/00_snapshot.py --write AFTER
uv run python src/00_snapshot.py --compare BEFORE AFTER --course data100
--write: SHA-256 every file under the repo except .git/, .venv/ (and, recommended, __pycache__//*.pyc and the output file itself); write sorted sha256 path, POSIX paths, LF.
--compare: print changed/added/removed only for paths outside courses/<name>/; report inside/outside counts; exit 1 if anything outside changed, 0 otherwise.
No model calls, standard library.
--course uses the same default rule.
Not added to run_all; step 3b will call it.
3. Agents: full new frontmatter
card-writer
---
description: Writes 5-30 flashcards from one lecture slide file under courses/<course>/derived/slides/, or a second pass of up to 30 supplementary cards from a listed subset of that file's slides, each citing the slide it comes from; writes courses/<course>/derived/cards/LNN.csv and one row of courses/<course>/derived/card_counts.csv
mode: subagent
steps: 40
permissions:
  - action: edit
    resource: "*"
    effect: deny
  - action: edit
    resource: "courses/*/derived/cards/*"
    effect: allow
  - action: edit
    resource: "courses/*/derived/cards/**"
    effect: allow
  - action: edit
    resource: "courses/*/derived/card_counts.csv"
    effect: allow
  - action: shell
    resource: "*"
    effect: deny
  - action: read
    resource: "*"
    effect: deny
  - action: read
    resource: "courses/*/derived/slides/*"
    effect: allow
  - action: read
    resource: "courses/*/derived/slides/**"
    effect: allow
  - action: read
    resource: "courses/*/derived/cards/*"
    effect: allow
  - action: read
    resource: "courses/*/derived/cards/**"
    effect: allow
  - action: read
    resource: "courses/*/derived/card_counts.csv"
    effect: allow
  - action: glob
    resource: "*"
    effect: deny
  - action: grep
    resource: "*"
    effect: deny
  - action: webfetch
    resource: "*"
    effect: deny
  - action: websearch
    resource: "*"
    effect: deny
  - action: subagent
    resource: "*"
    effect: deny
---
Body: every data/derived/... becomes courses/<course>/derived/...; logs/card_counts.csv becomes courses/<course>/derived/card_counts.csv; add “the course folder is the courses/<course>/ part of the slide path; write only inside that same course folder.”

labeller
---
description: Labels one batch file of cards and exam items, or one labeller test file (L1-L3), with type, difficulty, steps, needs_figure and evidence quoted from the item, using codebook.md for the definitions and the label-items skill; writes courses/<course>/derived/labels/batch_NNN.csv or courses/<course>/derived/labels_test/<same name>.csv and refuses to overwrite
mode: subagent
steps: 40
model: opencode-go/deepseek-v4.1-flash#label
permissions:
  - action: "*"
    resource: "*"
    effect: deny
  - action: read
    resource: "codebook.md"
    effect: allow
  - action: read
    resource: ".opencode/skills/label-items/**"
    effect: allow
  - action: read
    resource: "courses/*/derived/label_batches/*"
    effect: allow
  - action: read
    resource: "courses/*/derived/labels/*"
    effect: allow
  - action: skill
    resource: "label-items"
    effect: allow
  - action: edit
    resource: "courses/*/derived/labels/*"
    effect: allow
  - action: read
    resource: "courses/*/derived/label_tests/*"
    effect: allow
  - action: read
    resource: "courses/*/derived/labels_test/*"
    effect: allow
  - action: edit
    resource: "courses/*/derived/labels_test/*"
    effect: allow
  - action: read
    resource: "courses/*/runs/run2/inputs/*"
    effect: allow
  - action: read
    resource: "courses/*/runs/run2/labels/*"
    effect: allow
  - action: edit
    resource: "courses/*/runs/run2/labels/*"
    effect: allow
  - action: read
    resource: "courses/*/derived/label_tests/t2_key.csv"
    effect: deny
---
Body: input is a full path under courses/<course>/derived/label_batches/, courses/<course>/derived/label_tests/, or courses/<course>/runs/run2/inputs/; output mirrors in the same course; add “write only inside the course folder in the path you were given.”

examiner
---
description: Judges coverage for one batch file of exam items, or one examiner test file (E1-E2), from each item's 15 shortlisted cards: coverage (full, partial or none) with the needs and covered counts it was computed from, up to 3 card ids from that item's own cards, and evidence copied word for word from those cards, using coverage.md for the definitions and the judge-coverage skill; writes courses/<course>/derived/coverage/ebatch_NNN.csv or courses/<course>/derived/coverage_test/<same name>.csv, refuses to overwrite, refuses a message naming more than one file, and also answers a quick question about whether one card covers one exam item
mode: subagent
steps: 40
model: opencode-go/deepseek-v4.1-flash#label
permissions:
  - action: "*"
    resource: "*"
    effect: deny
  - action: read
    resource: "coverage.md"
    effect: allow
  - action: read
    resource: ".opencode/skills/judge-coverage/**"
    effect: allow
  - action: skill
    resource: "judge-coverage"
    effect: allow
  - action: read
    resource: "courses/*/derived/exam_batches/*"
    effect: allow
  - action: read
    resource: "courses/*/derived/coverage/*"
    effect: allow
  - action: read
    resource: "courses/*/derived/exam_tests/*"
    effect: allow
  - action: read
    resource: "courses/*/derived/coverage_test/*"
    effect: allow
  - action: edit
    resource: "courses/*/derived/coverage/*"
    effect: allow
  - action: edit
    resource: "courses/*/derived/coverage_test/*"
    effect: allow
  - action: read
    resource: "courses/*/runs/run2/inputs/*"
    effect: allow
  - action: read
    resource: "courses/*/runs/run2/coverage/*"
    effect: allow
  - action: edit
    resource: "courses/*/runs/run2/coverage/*"
    effect: allow
---
Body: same path changes as the labeller; hand files become courses/<course>/hand/hand_coverage_*.csv.

coordinator
---
description: Runs run 2 alone for one course under courses/<course>/ in the fixed order of the run-pipeline skill, with the checking-results skill after every stage, and stops at the first change, failure or denied action
mode: primary
model: opencode-go/deepseek-v4.1-flash#label
steps: 200
permissions:
  - action: "*"
    resource: "*"
    effect: deny
  # read: the course folder and the tool files the skill needs
  - action: read
    resource: "courses/**"
    effect: allow
  - action: read
    resource: "plan.md"
    effect: allow
  - action: read
    resource: "AGENTS.md"
    effect: allow
  - action: read
    resource: ".opencode/skills/run-pipeline/**"
    effect: allow
  - action: read
    resource: ".opencode/skills/checking-results/**"
    effect: allow
  # shell: the pipeline's commands only
  - action: shell
    resource: "uv run python src/*.py"
    effect: allow
  - action: shell
    resource: "uv run python src/*.py *"
    effect: allow
  - action: shell
    resource: "python src/*.py"
    effect: allow
  - action: shell
    resource: "python src/*.py *"
    effect: allow
  - action: shell
    resource: "git status"
    effect: allow
  - action: shell
    resource: "git status *"
    effect: allow
  - action: shell
    resource: "git diff --stat"
    effect: allow
  - action: shell
    resource: "git diff --stat *"
    effect: allow
  # subagents: the labeller and the examiner, and no other
  - action: subagent
    resource: "labeller"
    effect: allow
  - action: subagent
    resource: "examiner"
    effect: allow
  # skills: the two pipeline skills only, never label-items or judge-coverage
  - action: skill
    resource: "run-pipeline"
    effect: allow
  - action: skill
    resource: "checking-results"
    effect: allow
  # writes: progress.md and run2 only, inside the course
  - action: edit
    resource: "courses/*/runs/run2/**"
    effect: allow
  # asking is how the stop rules are kept
  - action: question
    resource: "*"
    effect: allow
  # winning denies, last: my hand labels and judgements, and any compound command
  - action: read
    resource: "courses/*/hand/**"
    effect: deny
  - action: read
    resource: "courses/*/derived/hand_labels*"
    effect: deny
  - action: read
    resource: "courses/*/derived/*_me.csv"
    effect: deny
  - action: read
    resource: "courses/*/derived/check_*"
    effect: deny
  - action: shell
    resource: "*;*"
    effect: deny
  - action: shell
    resource: "*&&*"
    effect: deny
  - action: shell
    resource: "*||*"
    effect: deny
  - action: shell
    resource: "*|*"
    effect: deny
  - action: shell
    resource: "*>*"
    effect: deny
  - action: shell
    resource: "*<*"
    effect: deny
  - action: shell
    resource: "*$(*"
    effect: deny
  - action: shell
    resource: "*`*"
    effect: deny
---
Body: writes courses/<course>/runs/run2/progress.md and files under courses/<course>/runs/run2/; denies the hand folder; command list becomes uv run python src/*.py, git status, git diff --stat; “what you may not edit” reworded to the course folders.

runner
Unchanged:

---
description: Receives /label and /examine results only and reports one line. Has no tools.
mode: primary
model: opencode-go/deepseek-v4.1-flash
steps: 1
permissions:
  - action: "*"
    resource: "*"
    effect: deny
---
Commands and fixed messages
.opencode/commands/label.md / examine.md: description says the argument is a full path under courses/<course>/...; body stays Label $1 / Examine $1.
.opencode/skills/run-pipeline/SKILL.md: every path courses/<course>/...; step 0 creates courses/<course>/runs/run2/progress.md; commands become uv run python src/<script>.py --course <course>; messages become:
Label courses/<course>/runs/run2/inputs/batch_NNN.csv. Follow your instructions and the label-items skill. Report as the skill says.
Examine courses/<course>/runs/run2/inputs/ebatch_NNN.csv. Follow your instructions and the judge-coverage skill. Report as the skill says.
.opencode/skills/checking-results/SKILL.md and references/error-types.md: paths updated; progress.md is under runs/run2/; run-1 files are under courses/<course>/results|derived/.
.opencode/skills/label-items/SKILL.md / judge-coverage/SKILL.md: only the “Do not touch” path lists change.
4. Config and docs
config.json keeps the design defaults (copies_per_card_unweighted, memory_rates, flat_r, placebo_count, placebo_seeds, batches, samples, seeds, bootstrap_reps). The course block moves to courses/data100/course.json; raw_dir becomes "raw" (relative to the course); the rest of the block is unchanged. Open choice: exam_ids/exam_order stay in root config.json (literal reading of your instruction) or move into course.json (logical, since they name Data 100 exams). Default: follow your sentence literally; I recommend moving them.

courses/data100/README.md (from data/README.md): title becomes “Data 100”; all paths become course-relative (raw/, derived/, hand/, results/, runs/).

AGENTS.md: layout tree gains courses/data100/; rules 1, 3, 8, 10 use courses/<course>/...; rule 2 unchanged.

README.md: “Where things are” and the main-results table use courses/data100/results/...; data/README.md becomes courses/data100/README.md; progress.md/runs/run2/ become courses/data100/runs/run2/....

RUN.md: commands become uv run python run_all.py --course data100 ...; step table writes under courses/data100/...; “Using it on another course” rewritten for courses/<course>/ + course.json; add a short 00_snapshot.py section.

codebook.md: three Data-100 paths updated to courses/data100/derived/dev_items.csv, courses/data100/hand/check_items.csv, courses/data100/hand/check_items_me.csv, courses/data100/results/.

coverage.md: hand path becomes courses/data100/hand/hand_coverage_items_me.csv.

.gitignore: data/raw/ → courses/*/raw/; comment updated.

Manual historical reports (choice): courses/data100/results/data_report.md and card_check_sample.md get their internal data/derived/data/raw references changed to derived//raw/.

Not edited: plan.md, mistakes.md, logs/, data/raw/data100/sources_hashes.csv (raw), runs/run2/progress.md/sample.csv/run_comparison.md (historical run-2 records).

5. Test sequence
# after the move, before edits
# 347/347 SHA-256 check, old path -> new path

uv run python run_all.py --course data100 --from-raw
uv run python src/03d_make_label_tests.py --course data100
uv run python src/03e_compare_label_tests.py --course data100
uv run python src/03j_make_examiner_tests.py --course data100
uv run python src/03k_compare_examiner_tests.py --course data100
uv run python src/09_sample_rerun.py --course data100 --dry-run
uv run python src/09b_compare_runs.py --course data100 --self-test

$env:TEMP\snap_before.txt
$env:TEMP\snap_after.txt
uv run python src/00_snapshot.py --write $env:TEMP\snap_before.txt
uv run python src/00_snapshot.py --write $env:TEMP\snap_after.txt
uv run python src/00_snapshot.py --compare $env:TEMP\snap_before.txt $env:TEMP\snap_after.txt --course data100
Plus a snapshot detection check: create a scratch file outside courses/, snapshot, delete it, snapshot, compare → it must list it as added/removed. I will not commit. run_all --from-raw will not start any sub-agent because every agent/hand stage is already present.

Expected post-run differences from the pre-move hashes (only because path strings moved): 37 derived/slides|exams/*.md Source: lines; results/conversion_summary.csv; results/label_tests.md; results/examiner_tests.md; results/decisions.md; results/agreement_details.md; results/coverage_agreement.md; plus the manually edited courses/data100/README.md, results/data_report.md, results/card_check_sample.md. Every other moved file should stay identical. I will list the exact hashes at the end.

6. Every change (checklist)
Moves: 347 files as in section 1. New: courses/data100/course.json, src/course_paths.py, src/00_snapshot.py. Edited: config.json, .gitignore, AGENTS.md, README.md, RUN.md, codebook.md, coverage.md, run_all.py, all 26 src/*.py, courses/data100/README.md, results/data_report.md, results/card_check_sample.md; .opencode/agents/card-writer.md, labeller.md, examiner.md, coordinator.md (runner unchanged); .opencode/commands/label.md, examine.md, run-pipeline.md; .opencode/skills/run-pipeline/SKILL.md, checking-results/SKILL.md, checking-results/references/error-types.md, label-items/SKILL.md, judge-coverage/SKILL.md. Not edited: plan.md, mistakes.md, logs/**, courses/data100/raw/sources_hashes.csv, runs/run2/{progress.md,sample.csv,run_comparison.md}.

7. Choices plan.md does not fix
Raw PDFs: move with Move-Item (they are ignored by git) and change .gitignore to courses/*/raw/. Confirm.
Byte-identity vs corrected paths: Option A (recommended): hash-check the move, then let path strings in outputs change; list every changed file. Option B: keep legacy data/derived/... strings in outputs so every file stays byte-identical, but old paths remain. Which?
courses/data100/README.md must be edited, so it is not byte-identical. Confirm it is the one intended exception in the move set.
exam_ids / exam_order: leave in root config.json (literal) or move to course.json (recommended for V2). Which?
course.json shape: just the course block, or {"course": {...}, "exam_ids": [...], "exam_order": [...]}? Recommend the latter if 4 moves.
raw_dir: "raw" relative to the course folder (recommended) vs the old repo-relative string.
hand/ contents: the 8 files listed (including the samples check_items.csv, hand_labels_cards.csv, hand_labels_exam.csv, hand_coverage_*), with dev_items.csv staying in derived/. Confirm.
card_counts.csv destination: courses/data100/derived/card_counts.csv (recommended) vs keep logs/ vs hand/.
10_value_summary.py: allow its read of root logs/sessions/ as the one read-only exception (recommended), or copy 44.5 MB into courses/data100/logs/, or add --sessions-dir. Which?
Generated text style: course-relative (derived/..., results/..., raw/...) inside course files (recommended), vs full courses/data100/... everywhere.
Historical result reports: edit data_report.md and card_check_sample.md (recommended, item 5) or leave them as historical snapshots.
plan.md / mistakes.md / logs/ / sources_hashes.csv: they keep old paths; confirm they are exempt from “old paths nowhere.”
Coordinator shell: allow uv run python src/*.py in addition to python src/*.py (recommended, since the project standard is uv run python). Also allow read of the two skill folders under .opencode/ (the “skills” exception).
09b old-version section: pin the diff to 3d2f54a..b2781a6 and keep git show 3d2f54a:data/derived/labels/... (recommended), otherwise after the move all 55 batches look changed instead of the 21 relabelled.
00_snapshot.py: format sha256 path; sorted; skip .git/, .venv/, __pycache__/ and *.pyc, and the snapshot files themselves; exit 1 on any outside change. Confirm the __pycache__ exclusion (it is technically “every file except .git and .venv”).
progress.md: courses/data100/runs/run2/progress.md per your instruction; run-pipeline/coordinator updated accordingly. Confirm.
--course default: exactly as you wrote (only course; error if several and none given; error if none). Confirm.
I will wait for your approval and your answers to items 2, 4, 5, 7, 9 and 15 before changing anything.

## Approval: answers and changes (12/02/2026)
1. Raw PDFs: Move-Item, .gitignore -> courses/*/raw/.
2. Option A, with a stronger test: after the rerun, for every file that changed, take its pre-move version, replace the old path strings with the new ones, and compare hashes; it must then be identical. Report the list and this normalized comparison.
3. courses/data100/README.md: the one intended exception.
4-5. exam_ids and exam_order move into course.json: {"course": {...}, "exam_ids": [...], "exam_order": [...]}.
6. raw_dir "raw", relative to the course.
7. hand/ contents as listed; dev_items.csv stays in derived/.
8. card_counts.csv -> courses/data100/derived/card_counts.csv.
9. 10_value_summary: an optional "session_logs" key in course.json (data100: "../../logs/sessions"); read-only; if missing, 10 skips the time section and says so.
10. Course-relative paths inside course files.
11. Do NOT edit courses/data100/results/data_report.md or card_check_sample.md (the second holds my hand verdicts): historical, exempt like plan.md, mistakes.md, logs/ and sources_hashes.csv.
12. Coordinator shell: only "uv run python src/*.py" (with or without arguments); the "python src/*.py" allows are removed.
13. 09b: the diff pinned to 3d2f54a..b2781a6.
14. 00_snapshot: exclude __pycache__/ and *.pyc.
15. progress.md under runs/run2/; --course default as written.
16. course_paths.py may only resolve paths and load config; 08 shares no computation with 04-06.
17. New version lines: card-writer v2.1, labeller v1.2, examiner v1.2, coordinator v1.1, label-items v2.2, judge-coverage v3.1, run-pipeline v1.1, checking-results v1.2. Before applying, show the body lines that change in each agent and skill; everything except paths and the one "write only inside the course folder" sentence stays word for word.
Order: move + 347/347 hash check, edits, test sequence. Always uv run python. Do not edit plan.md, mistakes.md or logs/; do not commit.
