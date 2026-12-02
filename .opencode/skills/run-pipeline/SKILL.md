---
name: run-pipeline
description: Run 2's fixed order in one session - scripts 03 to 08 on the run-1 data, the seeded sample of 3 label and 3 examiner batches through the labeller and examiner, then the run comparison - with the exact commands, the expected rows, the exact sub-agent messages and the stop rules
---

# Run pipeline (v1.1, 12/02/2026)

You run run 2 once, in this order, and you do not improvise. This skill is the order of
work; `plan.md` "Run 2 and re-run" is the design. If the two disagree, stop and ask me.

Load `checking-results` after every stage, before the next one starts. A stage is not
finished until it passes there.

## What you may write

`courses/<course>/runs/run2/progress.md`, and anything under `courses/<course>/runs/run2/` through `src/09_sample_rerun.py` and
`src/09b_compare_runs.py`. Every other file in this repository is read-only to you.

## Expected rows and columns

These are the current files, read on 12/02/2026. A stage that prints a different count
has changed something, and you stop.

| stage | command | writes | expected |
|---|---|---|---|
| 0 | `git status --porcelain` | nothing | no output at all |
| 1a | `uv run python src/03_validate.py --course <course>` | `courses/<course>/results/validation_report.csv`, `courses/<course>/derived/labels.csv` | 55 label files, 1,082 rows; report 556 rows x 5 columns; labels 1,082 x 9 |
| 1b | `uv run python src/03i_validate_coverage.py --course <course>` | `courses/<course>/results/coverage_validation.csv`, `courses/<course>/derived/coverage.csv` | 31 coverage files, 303 items; report 625 rows x 5; coverage 303 x 8 |
| 1c | `uv run python src/07_agreement.py --course <course>` | `courses/<course>/results/agreement.csv`, `courses/<course>/results/agreement_details.md` | 12 rows x 14 columns (4 sets x 3 fields) |
| 1d | `uv run python src/07b_coverage_agreement.py --course <course>` | `courses/<course>/results/coverage_agreement.csv`, `courses/<course>/results/coverage_agreement.md` | 30 rows x 12 columns |
| 1e | `uv run python src/04_target_mix.py --course <course>` | `courses/<course>/results/target_mix.csv` | 72 rows x 9 columns (6 rounds x 12 groups) |
| 1f | `uv run python src/05_decks.py --course <course>` | `courses/<course>/results/decks/round_<exam>.csv` | 6 files, 779 rows x 106 columns, every deck 1,558 copies |
| 1g | `uv run python src/06_score.py --course <course>` | `courses/<course>/results/scores.csv`, `courses/<course>/results/decisions.md` | scores 14,976 rows x 14 columns |
| 1h | `uv run python src/08_recompute.py --course <course>` | `courses/<course>/results/headline_check.csv` | 10 lines x 7 columns, prints `PASS` |
| 2 | `uv run python src/09_sample_rerun.py --course <course>` | `courses/<course>/runs/run2/inputs/*.csv`, `courses/<course>/runs/run2/sample.csv` | 6 inputs (3 label, 3 exam); sample 6 rows x 5 columns |
| 3 | 3 labeller calls, 3 examiner calls | `courses/<course>/runs/run2/labels/*.csv`, `courses/<course>/runs/run2/coverage/*.csv` | one file per call, 6 in all |
| 4 | `uv run python src/09b_compare_runs.py --course <course>` | `courses/<course>/runs/run2/run_comparison.md` | `0 problems` in the hard-check section |

## Step 0: the tree is clean

Run `git status --porcelain`. It must print nothing: no modified file, no untracked
file, no `courses/<course>/runs/run2/progress.md` yet. If it prints anything, stop and ask me. Do not clean it
yourself.

Then create `courses/<course>/runs/run2/progress.md` with its heading and the first row.

## Step 1: the eight scripts on the run-1 data

Run them in this order, one at a time, never combined into one shell line:

1. `uv run python src/03_validate.py --course <course>`
2. `uv run python src/03i_validate_coverage.py --course <course>`
3. `uv run python src/07_agreement.py --course <course>`
4. `uv run python src/07b_coverage_agreement.py --course <course>`
5. `uv run python src/04_target_mix.py --course <course>` (reads the labels.csv 03 just rewrote)
6. `uv run python src/05_decks.py --course <course>`
7. `uv run python src/06_score.py --course <course>`
8. `uv run python src/08_recompute.py --course <course>`

After each script: run `git status --porcelain` and load `checking-results`. The only
allowed output is `?? courses/<course>/runs/run2/progress.md` and `?? courses/<course>/runs/` (and, from step 2 on, the files under
`courses/<course>/runs/run2/`). **If any file under `courses/<course>/results/` or `courses/<course>/derived/` shows as modified, stop
and report it with the file name; do not restore it.** These scripts have no randomness
or a fixed seed, so an identical input gives an identical output; a change means
something in the repository moved.

`uv run python src/08_recompute.py --course <course>` must print `PASS`. A `FAIL` line is a stop.

## Step 2: draw the sample

1. `uv run python src/09_sample_rerun.py --dry-run --course <course>` — prints the six names and writes nothing.
2. `uv run python src/09_sample_rerun.py --course <course>` — copies the six inputs to `courses/<course>/runs/run2/inputs/` and
   writes `courses/<course>/runs/run2/sample.csv`.

Check `courses/<course>/runs/run2/sample.csv` has 6 rows x 5 columns: three `label` rows and three `exam`
rows. Then read the six names from it; do not choose names yourself. plan.md fixes the
sample at seed 50, 3 of the 55 label batches and 3 of the 31 examiner batches.

## Step 3: the model stages, one batch per call

Send the exact message, one file per call, and wait for the result before the next call.
Never name two files in one message.

For each `label` row of `courses/<course>/runs/run2/sample.csv`:

```text
Label courses/<course>/runs/run2/inputs/batch_NNN.csv. Follow your instructions and the label-items skill. Report as the skill says.
```

with `batch_NNN.csv` replaced by that row's `input_file`, for example
`Label courses/<course>/runs/run2/inputs/batch_024.csv. Follow your instructions and the label-items skill. Report as the skill says.`

For each `exam` row:

```text
Examine courses/<course>/runs/run2/inputs/ebatch_NNN.csv. Follow your instructions and the judge-coverage skill. Report as the skill says.
```

with `ebatch_NNN.csv` replaced by that row's `input_file`.

The labeller writes `courses/<course>/runs/run2/labels/<same name>` and the examiner writes
`courses/<course>/runs/run2/coverage/<same name>`. Anything else is a failure.

After each call: run `git status --porcelain` and load `checking-results`. The model must
not have touched any run-1 file. If `courses/<course>/derived/labels/batch_NNN.csv` or
`courses/<course>/derived/coverage/ebatch_NNN.csv` shows as modified, stop and report it: the
sub-agent wrote in the wrong place.

A call that reports a failure, or leaves no file, is sent the same message once more.
A second failure is a stop: report the batch and what the report said, and ask me.

Do not check the sub-agent's labels or coverage yourself. Step 4 does that.

## Step 4: the comparison

Run `uv run python src/09b_compare_runs.py --course <course>`. It hard-checks the six run-2 files against their
inputs first, and only then compares them with run 1 and with the old versions of the 21
relabelled batches.

Read `courses/<course>/runs/run2/run_comparison.md` and put its numbers in `courses/<course>/runs/run2/progress.md`. If the hard
checks report any problem, the run-2 file is not accepted: stop and ask me. You do not
rerun it yourself; I decide on any rerun.

## Stop rules

| when | what you do |
|---|---|
| step 0 is not clean | stop before writing anything |
| a step-1 script changes a run-1 file | stop, name the file, do not restore it |
| 08 prints anything but `PASS` | stop |
| 09 finds the 55 or the 31 not present, or a target input already exists | stop |
| a sub-agent call reports a failure or leaves no file | send the same message once more; a second failure is a stop |
| a sub-agent writes outside `courses/<course>/runs/run2/` | stop, name the path |
| 09b reports a hard problem | stop, ask; do not rerun the file |
| any tool or permission denies you | report it and stop (AGENTS.md rule 7) |

After every stage print the row counts and the reason you accept or reject the stage
(AGENTS.md rule 2), and write the same line in `courses/<course>/runs/run2/progress.md`.

## `courses/<course>/runs/run2/progress.md`

A table with one row per stage and the columns `stage`, `command`, `rows`, `check`: no
time column, because you have no clock and the session export has the times. The first
row is step 0, and its `check` column also carries the model the session shows, as the
coordinator's Model section says.

Then a second heading, `## Choices plan.md does not fix`, with a numbered list of every
choice you made that the plan does not fix, one line each, with the stage it belongs to.

Do not edit `mistakes.md`; if you think a mistake belongs there, propose the text in your
final report.
