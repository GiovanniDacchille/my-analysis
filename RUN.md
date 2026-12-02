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

30 steps in the order of `plan.md` "Pipeline". Script steps run by themselves. At each step done by an agent or by me, it checks whether that step's files are there: if yes it goes on, if not it stops and prints what to do, and the next run continues from there. Sampling scripts (02b, 02c, 03b, 03h) never run twice: if their output exists they are skipped, so a rerun cannot overwrite a sample I have hand-labelled. `--list` prints the 30 steps.

Tested on 12/02/2026 on a copy of the repository with the PDFs in `data/raw/`: all 30 steps passed, and every file in `data/derived/` and `results/` came out byte-identical to the committed version (except the line endings of `decisions.md`, above). With one labeller output removed, it stopped at step 13 and named the missing batch.

| # | Step | Who | Writes | Check before going on |
|---|---|---|---|---|
| 1 | raw data | me | `data/raw/data100/` + `sources_hashes.csv` | hashes match (01 checks them) |
| 2 | `01_convert` | script | `data/derived/slides/`, `exams/`, `results/conversion_summary.csv` | 37 of 37 files |
| 3 | `02_split_items` | script | `data/derived/items.csv` | 303 items |
| 4-5 | `02b_sample`, `02c_sample_check` | script, once | dev, hand-label and check samples | not redrawn if present |
| 6 | hand labels on exam items | **me, no AI** | `hand_labels_exam.csv`, `check_items_me.csv` | every row filled before any model label |
| 7 | card writer (stage A) | **agent**: one lecture per session | `data/derived/cards/LNN.csv` | one file per lecture, read before the next |
| 8 | `03a_merge_cards` | script | `cards.csv`, `results/card_validation.csv` | hard checks 0 |
| 9-10 | `03b_sample_cards`, hand labels on 80 cards | script once, then **me** | `hand_labels_cards_me.csv` | filled before any model label |
| 11 | `03c_make_batches` | script | `label_batches/` | 55 batches of 20 |
| 12 | labeller tests L1-L4 | **agent** + `03d`, `03e` | `results/label_tests.md` | bars in plan.md |
| 13 | labeller (stage B) | **agent**: `/label <batch>` in a runner session, one per message | `data/derived/labels/` | one file per batch |
| 14-15 | `03_validate`, `07_agreement` | script | `labels.csv`, `results/agreement.csv` | hard problems 0; R3 |
| 16-18 | `03g_shortlist`, `03h_sample_coverage`, my 30 judgements | script, script once, **me** | `exam_batches/`, `hand_coverage_items_me.csv` | judged before any examiner run |
| 19 | examiner tests E1-E3 | **agent** + `03j`, `03k` | `results/examiner_tests.md` | bars in plan.md |
| 20 | examiner (stage C) | **agent**: `/examine <batch>`, one per message | `data/derived/coverage/` | one file per batch |
| 21-23 | `03i`, `07`, `07b` | script | `coverage.csv`, `results/coverage_agreement.*` | hard problems 0; R4 |
| 24-27 | `04`, `05`, `06`, `08` | script | `target_mix.csv`, `decks/`, `scores.csv`, `decisions.md`, `headline_check.csv` | 08 prints PASS |
| 28-29 | `10_value_summary`, `11_figures` | script | `value_summary.md`, `type_mix.csv`, `fig1-4` | exit 0 |
| 30 | run 2 (optional) | **coordinator agent**: `/run-pipeline` | `progress.md`, `runs/run2/` | see plan.md "Run 2 and re-run" |

Why the agent steps are not automatic: the agents run inside OpenCode with my model, my key and my permission prompts, and the stops between stages are on purpose. In the first full labelling run, agents started runs on their own, ran several batches in one call and edited each other's output (`mistakes.md` #19-#26). The fix that worked was to take tools away (the runner agent has none; `/label` and `/examine` send a fixed message), and to check every stage before the next one. `/run-pipeline` shows the coordinator can run the later stages alone (run 2), with permissions that were tested (C1).

## Using it on another course

**Stays the same:** `AGENTS.md`, the agents and skills in `.opencode/`, the codebook labels (recall / compute / code / other-unclear, basic / advanced), `coverage.md`, the scripts and `run_all.py`.

**The new course supplies:**
- slide and exam PDFs (with solutions) in `data/raw/<course>/`, with `sources_hashes.csv`;
- `config.json`: exam ids (the rest of `config.json` is the study design and can stay);
- `data/README.md`: what the files are and where they came from;
- about 200 hand labels and 30 coverage judgements, made before any model label (the checks need them);
- the decision bars in `plan.md`, written before the first run.

**Has to be changed in the scripts:** several scripts check this course's counts on purpose, so a lost row stops the run instead of passing silently. On a new course these are the lines to set to the new counts:

| Script | Constant(s) | This course |
|---|---|---|
| `01_convert.py` | raw folder name | `data/raw/data100/` |
| `02b_sample.py`, `02c_sample_check.py` | `EXPECTED_TOTAL` (and `EXPECTED_DEV`, `EXPECTED_HAND`) | 303 items |
| `03_validate.py` | `EXPECTED_BATCHES`, `EXPECTED_ROWS`, `EXPECTED_KIND_ROWS` | 55; 1,082 = 779 cards + 303 items |
| `03b_sample_cards.py`, `03c_make_batches.py`, `03g_shortlist.py`, `03h_sample_coverage.py` | `EXPECTED_CARDS`, `EXPECTED_ITEMS` / `EXPECTED_TOTAL` | 779, 303 |
| `03i_validate_coverage.py`, `07b_coverage_agreement.py` | `EXPECTED_BATCHES`, `EXPECTED_ITEMS`, `COVERAGE_ROWS_EXPECTED` | 31, 303 |
| `04_target_mix.py`, `05_decks.py`, `06_score.py`, `07_agreement.py` | `ITEMS_EXPECTED`, `CARDS_EXPECTED`, `LABEL_ROWS_EXPECTED` | 303, 779, 1,082 |
| `config.json` | `total_copies` | 1,558 = 2 x 779 |
| `08_recompute.py` | `REPORTED_06`, `REPORTED_06_BEATS` (06's printed values, copied in on purpose so 08 shares nothing with 06) | this run's deltas |
| `09_sample_rerun.py` | `EXPECTED_LABEL`, `EXPECTED_EXAM` | 55, 31 |

Not tried: no second course was run, so how well this transfers is a claim about the design, not a result.
