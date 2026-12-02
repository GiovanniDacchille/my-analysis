# How to run this project

Everything runs from the repository root. Python 3.13 with uv (`uv sync` once installs pandas, matplotlib and pdfplumber from `pyproject.toml`). The model stages need the OpenCode desktop app, opened in this folder.

## Quick check (no AI, about 3 seconds)

```
uv run python run_all.py
```

Reruns everything after the agents and my hand labels: validation (03, 03i), agreement with my hand labels (07, 07b), the analysis (04, 05, 06), the independent recompute (08), the value summary (10) and the figures (11). After each step it checks the exit code (and that 08 prints `PASS`) and stops at the first failure. On the committed data every output comes out the same as in git. On Mac or Linux, `git status` will show `results/decisions.md` as changed: 06 writes Windows line endings on Windows and Unix ones elsewhere; the text is identical (`git diff --ignore-cr-at-eol` shows nothing).

## The whole pipeline, from the PDFs

```
uv run python run_all.py --from-raw
```

31 steps in the order of `plan.md` "Pipeline". Script steps run by themselves. At each step done by an agent or by me, it checks whether that step's files are there: if yes it goes on, if not it stops and prints what to do, and the next run continues from there. Sampling scripts (02b, 02c, 03b, 03h) never run twice: if their output exists they are skipped, so a rerun cannot overwrite a sample I have hand-labelled. `--list` prints the 31 steps.

Tested on 12/02/2026 on a copy of the repository with the PDFs in `data/raw/`: all 30 steps of that version passed, and every file in `data/derived/` and `results/` came out byte-identical to the committed version (except the line endings of `decisions.md`, above). With one labeller output removed, it stopped at the labeller stage and named the missing batch. `01b_lectures` was added on 12/02/2026 (V2 step 2), which is why the steps now number 31.

| # | Step | Who | Writes | Check before going on |
|---|---|---|---|---|
| 1 | raw data | me | `data/raw/<course>/` + `sources_hashes.csv` | hashes match (01 checks them) |
| 2 | `01_convert` | script | `data/derived/slides/`, `exams/`, `results/conversion_summary.csv` | every configured PDF converted; hashes match |
| 3 | `01b_lectures` | script | `data/derived/lectures.csv` | one row per slide PDF, `L01…` in sorted order |
| 4 | `02_split_items` | script | `data/derived/items.csv` | one row per item; points + honor == stated |
| 5-6 | `02b_sample`, `02c_sample_check` | script, once | dev, hand-label and check samples | not redrawn if present |
| 7 | hand labels on exam items | **me, no AI** | `hand_labels_exam.csv`, `check_items_me.csv` | every row filled before any model label |
| 8 | card writer (stage A) | **agent**: one lecture per session | `data/derived/cards/LNN.csv` | one file per lecture in `lectures.csv`, read before the next |
| 9 | `03a_merge_cards` | script | `cards.csv`, `results/card_validation.csv` | hard checks 0 |
| 10-11 | `03b_sample_cards`, hand labels on the card sample | script once, then **me** | `hand_labels_cards_me.csv` | filled before any model label |
| 12 | `03c_make_batches` | script | `label_batches/` | one file per batch of the configured size |
| 13 | labeller tests L1-L4 | **agent** + `03d`, `03e` | `results/label_tests.md` | bars in plan.md |
| 14 | labeller (stage B) | **agent**: `/label <batch>` in a runner session, one per message | `data/derived/labels/` | one file per batch |
| 15-16 | `03_validate`, `07_agreement` | script | `labels.csv`, `results/agreement.csv` | hard problems 0; R3 |
| 17-19 | `03g_shortlist`, `03h_sample_coverage`, my coverage judgements | script, script once, **me** | `exam_batches/`, `hand_coverage_items_me.csv` | judged before any examiner run |
| 20 | examiner tests E1-E3 | **agent** + `03j`, `03k` | `results/examiner_tests.md` | bars in plan.md |
| 21 | examiner (stage C) | **agent**: `/examine <batch>`, one per message | `data/derived/coverage/` | one file per batch |
| 22-24 | `03i`, `07`, `07b` | script | `coverage.csv`, `results/coverage_agreement.*` | hard problems 0; R4 |
| 25-28 | `04`, `05`, `06`, `08` | script | `target_mix.csv`, `decks/`, `scores.csv`, `decisions.md`, `headline_check.csv` | 08 prints PASS |
| 29-30 | `10_value_summary`, `11_figures` | script | `value_summary.md`, `type_mix.csv`, `fig1-4` | exit 0 |
| 31 | run 2 (optional) | **coordinator agent**: `/run-pipeline` | `progress.md`, `runs/run2/` | see plan.md "Run 2 and re-run" |

Why the agent steps are not automatic: the agents run inside OpenCode with my model, my key and my permission prompts, and the stops between stages are on purpose. In the first full labelling run, agents started runs on their own, ran several batches in one call and edited each other's output (`mistakes.md` #19-#26). The fix that worked was to take tools away (the runner agent has none; `/label` and `/examine` send a fixed message), and to check every stage before the next one. `/run-pipeline` shows the coordinator can run the later stages alone (run 2), with permissions that were tested (C1).

## Using it on another course

**Stays the same:** `AGENTS.md`, the agents and skills in `.opencode/`, the codebook labels (recall / compute / code / other-unclear, basic / advanced), `coverage.md`, the scripts and `run_all.py`.

**The new course supplies:**
- slide and exam PDFs (with solutions) in `data/raw/<course>/`, with `sources_hashes.csv`;
- `config.json`: the `course` block (raw folder, slide folder, one entry per exam for its question paper and solutions file, and the exam format); the rest of `config.json` is the study design and can stay;
- `data/README.md`: what the files are and where they came from;
- hand labels on the exam and card samples, and the coverage judgements, made before any model label (the checks need them);
- the decision bars in `plan.md`, written before the first run.

**Has to be changed in the scripts:** nothing. Every expected count is derived from the files a script reads or from `config.json`, so a lost row still stops the run instead of passing silently, but a new course does not need its counts typed into the code. The checks stay relative: a batch count must equal `ceil(rows / batch size)`, a total must equal the rows read, and the bars are computed from the exam, placebo and sample counts.

Set these on a new course:

| Where | What to set | This course |
|---|---|---|
| `config.json` → `course.name`, `course.raw_dir` | the course name and `data/raw/<course>` | the course name and `data/raw/<course>` |
| `config.json` → `course.slides_dir` | the slide folder under `raw_dir`, one PDF per lecture in lecture order by file name | `slides` |
| `config.json` → `course.exams` | one entry per exam id, in the order the rounds run: `question` and `solutions` PDF, paths relative to `raw_dir` | the course's exams |
| `config.json` → `course.exam_format.part_label` | regex for a part label, with a named group `label` (`(a)`, `(i)`) | `\(\s*(?P<label>[A-Za-z]+)\s*\)` |
| `config.json` → `course.exam_format.point_tag` | regex for the point tag after a part label, with a named group `points`; `null` when the course gives no points | `\[\s*(?P<points>…)\s*(?:Pts?|points?)\s*\]` |
| `config.json` → `course.exam_format.default_points` | points per item when `point_tag` is `null` | `1` |
| `config.json` → `course.exam_format.answer_style` | `red` (answers printed in red) or `text` (answers after a marker) | `red` |
| `config.json` → `course.exam_format.answer_marker` | the marker before a text answer, also used as the fallback with red | `Solution:` |
| `config.json` → `course.exam_format.stated_total` | regex for the exam's stated total, or `null` for no such check | `consists of\s+…\s+points` |
| `config.json` → `exam_ids`, `exam_order` | optional: exam ids for the analysis, and the order `items.csv` is written in; both default to the order of `course.exams` | both kept as they are |
| `config.json` → `batches`, `samples`, `seeds`, `bootstrap_reps` | the design settings shared by more than one script | the study's settings |
| `plan.md` | the decision bars, written before the first run | the study's bars |

The counts follow from the data: `01_convert.py` counts the configured PDFs, `01b_lectures.py` numbers the slide PDFs it finds, `02_split_items.py` counts the items it splits, `03_validate.py` and `03i_validate_coverage.py` count the rows they read, `03c_make_batches.py` and `03g_shortlist.py` divide by the configured batch sizes, and `08_recompute.py` reads 06's deltas from `results/scores.csv` (rounded to 3 decimals) instead of a copied-in table, so it still shares no code with 04, 05 or 06.

Not tried: no second course was run, so how well this transfers is a claim about the design, not a result.
