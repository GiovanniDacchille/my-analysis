# How to run this project

Everything runs from the repository root, one course at a time. Python 3.13 with uv (`uv sync` once installs pandas, matplotlib and pdfplumber from `pyproject.toml`). The model stages need the OpenCode desktop app, opened in this folder.

The course is one folder under `courses/`; every path below is inside `courses/<course>/`. With only one course folder, `--course` may be left out; with several, it is required.

## Quick check (no AI, about 3 seconds)

```
uv run python run_all.py --course data100
```

Reruns everything after the agents and my hand labels: validation (03, 03i), agreement with my hand labels (07, 07b), the analysis (04, 05, 06), the independent recompute (08), the value summary (10) and the figures (11). After each step it checks the exit code (and that 08 prints `PASS`) and stops at the first failure. On the committed data every output comes out the same as in git. On Mac or Linux, `git status` will show `courses/data100/results/decisions.md` as changed: 06 writes Windows line endings on Windows and Unix ones elsewhere; the text is identical (`git diff --ignore-cr-at-eol` shows nothing).

## The whole pipeline, from the PDFs

```
uv run python run_all.py --course data100 --from-raw
```

31 steps in the order of `plan.md` "Pipeline". Script steps run by themselves. At each step done by an agent or by me, it checks whether that step's files are there: if yes it goes on, if not it stops and prints what to do, and the next run continues from there. Sampling scripts (02b, 02c, 03b, 03h) never run twice: if their output exists they are skipped, so a rerun cannot overwrite a sample I have hand-labelled. `--list` prints the 31 steps.

Tested on 12/02/2026 on a copy of the repository with the PDFs in `courses/data100/raw/`: all 30 steps of that version passed, and every file in `courses/data100/derived/` and `courses/data100/results/` came out byte-identical to the committed version (except the line endings of `decisions.md`, above). With one labeller output removed, it stopped at the labeller stage and named the missing batch. `01b_lectures` was added on 12/02/2026 (V2 step 2), which is why the steps now number 31.

| # | Step | Who | Writes | Check before going on |
|---|---|---|---|---|
| 1 | raw data | me | `courses/<course>/raw/` + `sources_hashes.csv` | hashes match (01 checks them) |
| 2 | `01_convert` | script | `courses/<course>/derived/slides/`, `courses/<course>/derived/exams/`, `courses/<course>/results/conversion_summary.csv` | every configured PDF converted; hashes match |
| 3 | `01b_lectures` | script | `courses/<course>/derived/lectures.csv` | one row per slide PDF, `L01…` in sorted order |
| 4 | `02_split_items` | script | `courses/<course>/derived/items.csv` | one row per item; points + honor == stated |
| 5-6 | `02b_sample`, `02c_sample_check` | script, once | dev, hand-label and check samples | not redrawn if present |
| 7 | hand labels on exam items | **me, no AI** | `courses/<course>/hand/hand_labels_exam.csv`, `courses/<course>/hand/check_items_me.csv` | every row filled before any model label |
| 8 | card writer (stage A) | **agent**: one lecture per session | `courses/<course>/derived/cards/LNN.csv` | one file per lecture in `lectures.csv`, read before the next |
| 9 | `03a_merge_cards` | script | `courses/<course>/derived/cards.csv`, `courses/<course>/results/card_validation.csv` | hard checks 0 |
| 10-11 | `03b_sample_cards`, hand labels on the card sample | script once, then **me** | `courses/<course>/hand/hand_labels_cards_me.csv` | filled before any model label |
| 12 | `03c_make_batches` | script | `courses/<course>/derived/label_batches/` | one file per batch of the configured size |
| 13 | labeller tests L1-L4 | **agent** + `03d`, `03e` | `courses/<course>/results/label_tests.md` | bars in plan.md |
| 14 | labeller (stage B) | **agent**: `/label <full path>` in a runner session, one per message | `courses/<course>/derived/labels/` | one file per batch |
| 15-16 | `03_validate`, `07_agreement` | script | `courses/<course>/derived/labels.csv`, `courses/<course>/results/agreement.csv` | hard problems 0; R3 |
| 17-19 | `03g_shortlist`, `03h_sample_coverage`, my coverage judgements | script, script once, **me** | `courses/<course>/derived/exam_batches/`, `courses/<course>/hand/hand_coverage_items_me.csv` | judged before any examiner run |
| 20 | examiner tests E1-E3 | **agent** + `03j`, `03k` | `courses/<course>/results/examiner_tests.md` | bars in plan.md |
| 21 | examiner (stage C) | **agent**: `/examine <full path>`, one per message | `courses/<course>/derived/coverage/` | one file per batch |
| 22-24 | `03i`, `07`, `07b` | script | `courses/<course>/derived/coverage.csv`, `courses/<course>/results/coverage_agreement.*` | hard problems 0; R4 |
| 25-28 | `04`, `05`, `06`, `08` | script | `courses/<course>/results/target_mix.csv`, `decks/`, `scores.csv`, `decisions.md`, `headline_check.csv` | 08 prints PASS |
| 29-30 | `10_value_summary`, `11_figures` | script | `courses/<course>/results/value_summary.md`, `type_mix.csv`, `fig1-4` | exit 0 |
| 31 | run 2 (optional) | **coordinator agent**: `/run-pipeline` | `courses/<course>/runs/run2/progress.md`, `courses/<course>/runs/run2/` | see plan.md "Run 2 and re-run" |

Why the agent steps are not automatic: the agents run inside OpenCode with my model, my key and my permission prompts, and the stops between stages are on purpose. In the first full labelling run, agents started runs on their own, ran several batches in one call and edited each other's output (`mistakes.md` #19-#26). The fix that worked was to take tools away (the runner agent has none; `/label` and `/examine` send a fixed message with the full path), and to check every stage before the next one. `/run-pipeline` shows the coordinator can run the later stages alone (run 2), with permissions that were tested (C1).

## The whole study with the coordinator (V2)

From one OpenCode session with the `coordinator` agent:

```
/run-pipeline full <path to zip> <new course name>   # new course
/run-pipeline full <course name>                     # course already in courses/
```

The first form runs `src/00_new_course.py`, which creates `courses/<name>/` and unpacks
the PDFs into `courses/<name>/raw/`; it refuses if that folder exists. The coordinator
then surveys the PDFs, proposes `courses/<name>/course.json` in plain words, asks me to
confirm it, tests it with `02_split_items`, and asks once about hand labels. After setup
it runs the order of `run_all.py --from-raw` to the figures, sending the card writer one
lecture per call and the labeller and examiner one batch per call. Hand-label stages run
only when the hand files are there; without them the report says “model labels not checked
against a human”.

Every start is a new attempt: `courses/<course>/runs/full/attempt_1/`, `attempt_2/`, …
with its own `progress.md`, `before.txt` and `after.txt`; `current_attempt.txt` names the
current one. A stop or a hand-label pause is continued by starting the session again; no
file has to be deleted. The full skill is `.opencode/skills/run-pipeline-full/`; the
checks after every stage are in `.opencode/skills/checking-results/`.

The card writer is v2.2: its `card_counts.csv` rows also carry `uncarded_slides`, the
slides the 30-card cap left without a card. The coordinator uses that column for the
plan's second-pass rule (more than 20 such slides). Data 100's existing
`card_counts.csv` has no column, so it plans no second pass there and finds the existing
`L25_extra.csv`.

## Using it on another course

**Stays the same:** `AGENTS.md`, the agents and skills in `.opencode/`, the codebook labels (recall / compute / code / other-unclear, basic / advanced), `coverage.md`, the scripts and `run_all.py`.

**The new course supplies:**
- one folder `courses/<course>/`, with slide and exam PDFs (with solutions) in `courses/<course>/raw/`, with `sources_hashes.csv` (or let `01_convert` write it when missing);
- `courses/<course>/course.json`: the `course` block (name, `raw_dir`, slide folder, one entry per exam for its question paper and solutions file, and the exam format), plus the optional `exam_ids`, `exam_order`, `ignored_pdfs`, `card_rule_version` and `session_logs`; the rest of `config.json` is the study design and stays;
- `courses/<course>/README.md`: what the files are and where they came from (optional; the scripts do not read it);
- hand labels on the exam and card samples, and the coverage judgements, in `courses/<course>/hand/`, made before any model label (the checks need them); optional;
- the decision bars in `plan.md`, written before the first run.

**Has to be changed in the scripts:** nothing. Every expected count is derived from the files a script reads or from the config, so a lost row still stops the run instead of passing silently, but a new course does not need its counts typed into the code. The checks stay relative: a batch count must equal `ceil(rows / batch size)`, a total must equal the rows read, and the bars are computed from the exam, placebo and sample counts. V2 adds the shared setup helpers `src/00_new_course.py`, `src/00_check_hand.py` and `src/01_convert.py --survey`; a course still needs no code of its own.

Set these on a new course:

| Where | What to set | This course |
|---|---|---|
| `courses/<course>/course.json` → `course.name`, `course.raw_dir` | the course name and its raw folder under `courses/<course>/` | `Data 100`, `raw` |
| `courses/<course>/course.json` → `course.slides_dir` | the slide folder under `raw_dir`, one PDF per lecture in lecture order by file name | `slides` |
| `courses/<course>/course.json` → `course.exams` | one entry per exam id, in the order the rounds run: `question` and `solutions` PDF, paths relative to `raw_dir` | the course's exams |
| `courses/<course>/course.json` → `course.exam_format.part_label` | regex for a part label, with a named group `label` (`(a)`, `(i)`) | `\(\s*(?P<label>[A-Za-z]+)\s*\)` |
| `courses/<course>/course.json` → `course.exam_format.point_tag` | regex for the point tag after a part label, with a named group `points`; `null` when the course gives no points | `\[\s*(?P<points>…)\s*(?:Pts?|points?)\s*\]` |
| `courses/<course>/course.json` → `course.exam_format.default_points` | points per item when `point_tag` is `null` | `1` |
| `courses/<course>/course.json` → `course.exam_format.answer_style` | `red` (answers printed in red) or `text` (answers after a marker) | `red` |
| `courses/<course>/course.json` → `course.exam_format.answer_marker` | the marker before a text answer, also used as the fallback with red | `Solution:` |
| `courses/<course>/course.json` → `course.exam_format.stated_total` | regex for the exam's stated total, or `null` for no such check | `consists of\s+…\s+points` |
| `courses/<course>/course.json` → `exam_ids`, `exam_order` | optional: exam ids for the analysis, and the order `items.csv` is written in; both default to the order of `course.exams` | both kept as they are |
| `courses/<course>/course.json` → `ignored_pdfs` | optional: raw-relative PDFs that are neither slides nor exams (syllabus, formula sheet); skipped and left out of the hash manifest | not set |
| `courses/<course>/course.json` → `card_rule_version` | optional: the card-writer rule version for every first-pass card file; without it, 03a uses Data 100's historical L01–L11 / L12+ mapping | not set |
| `courses/<course>/course.json` → `session_logs` | optional: the card-writer session folder relative to the course folder, read-only; without it 10 skips the time section | `../../logs/sessions` |
| `config.json` → `batches`, `samples`, `seeds`, `bootstrap_reps` | the design settings shared by more than one script | the study's settings |
| `plan.md` | the decision bars, written before the first run | the study's bars |

The counts follow from the data: `01_convert.py` counts the configured PDFs, `01b_lectures.py` numbers the slide PDFs it finds, `02_split_items.py` counts the items it splits, `03_validate.py` and `03i_validate_coverage.py` count the rows they read, `03c_make_batches.py` and `03g_shortlist.py` divide by the configured batch sizes, and `08_recompute.py` reads 06's deltas from `courses/<course>/results/scores.csv` (rounded to 3 decimals) instead of a copied-in table, so it still shares no code with 04, 05 or 06.

## Snapshot outside the course

`src/00_snapshot.py` fingerprints every file in the repository except `.git/`, `.venv/` and `__pycache__/`:

```
uv run python src/00_snapshot.py --write before.txt
uv run python src/00_snapshot.py --write after.txt
uv run python src/00_snapshot.py --compare before.txt after.txt --course data100
```

The comparison prints any file changed, added or removed outside `courses/data100/` and exits 1 if there is one. In a full run, use the current attempt's files, for example `courses/data100/runs/full/attempt_1/before.txt` and `after.txt`; each restart gets the next attempt.

Not tried: no second course was run, so how well this transfers is a claim about the design, not a result.
