---
name: checking-results
description: Check one stage of run 2 or of a full run before the next stage starts - exit code, the printed row and column counts against the mode's table, the tree check (git status for run 2, the attempt snapshot for full), and the stage's own result - then log the line in the mode's progress.md and name a failure with one of mistakes.md's error types
---

# Checking results (v2.1, 12/02/2026)

Run these checks after every stage of `run-pipeline` or `run-pipeline-full`, before the
next stage starts. One stage, four checks. You never fix a result; you accept it, or you
stop.

**When to load this skill.** In full mode, load it once at the start, after
`run-pipeline-full`, and do not reload it; a loaded skill stays in context, and the rule
is to run the checks, not to reload the text (mistakes #34). In run 2, follow the
`run-pipeline` skill's instruction on when to load it; reloading it changes nothing.

## Which mode you are in

- **Run 2:** the command was `/run-pipeline` without `full`. Progress is
  `courses/<course>/runs/run2/progress.md`. The expected counts are the table in the
  `run-pipeline` skill. The tree check is `git status --porcelain`.
- **Full:** the command was `/run-pipeline full`. Read
  `courses/<course>/runs/full/current_attempt.txt` to get the current attempt, for
  example `attempt_1`. Progress is
  `courses/<course>/runs/full/attempt_<n>/progress.md`. The expected counts are the table
  in the `run-pipeline-full` skill. The tree check is that attempt's snapshot.

## The four checks

1. **Exit code.** 0 is the only pass. A non-zero code is a stop, even if the output looks
   right.
2. **The counts.** The script prints what it wrote, for example
   `Wrote courses/<course>/results/scores.csv (14976 rows x 14 columns)`. Compare that
   line with the `expected` column of the table for your mode. That table is the one
   place the numbers live; do not keep a second copy. If a script does not print the
   column count, read the first line of the output file with the read tool and count the
   fields separated by commas. Header fields in these files never contain commas. Never
   use `python -c`, `awk`, `cut`, or any command that is not in your allowed list
   (mistakes #33).
3. **The tree.**
   - Run 2: `git status --porcelain` must print nothing except the run-2 progress and
     files under `courses/<course>/runs/run2/`. Any `M` line under `results/` or
     `derived/` is a stop.
   - Full: use the current attempt from `current_attempt.txt` and run
     ```text
     uv run python src/00_snapshot.py --write courses/<course>/runs/full/attempt_<n>/after.txt
     uv run python src/00_snapshot.py --compare courses/<course>/runs/full/attempt_<n>/before.txt courses/<course>/runs/full/attempt_<n>/after.txt --course <course>
     ```
     The compare must print `PASS: nothing outside courses/<course>/ changed` and exit
     0. Any changed, added or removed file outside the course is a stop. Changes inside
     the course — `progress.md`, `after.txt`, `derived/`, `results/`, another attempt
     folder — are counted and are not failures.
4. **The stage's own result.** Run 2: step 1h prints `PASS`; step 2 gives six rows; step
   3 leaves one file per call; step 4 reports `0 problems`. Full: the per-stage result
   is in the `rows and check` column of the `run-pipeline-full` table; `08` prints
   `PASS`; an agent call leaves one file per call with the right header and rows.

## What a pass looks like in the progress file

Run 2:

```text
| 1g 06_score | `uv run python src/06_score.py --course <course>` | 14976 x 14, decisions.md 83 lines | pass |
```

Full:

```text
| 9 03a_merge_cards | `uv run python src/03a_merge_cards.py --course <course>` | 779 cards, 26 files | pass | ran |
```

The row goes in even when the stage passes. A stage with no row was not checked.

## What to do with a failure

1. Stop the pipeline. Do not start the next stage.
2. Write the failing line in the progress file, with the file, the expected number, the
   number you got, and the error type from `references/error-types.md` that fits.
3. Report it to me in the session and ask. Do not fix it, do not re-run it to see if it
   changes, do not restore a file.

The only rerun this skill allows is the one the skills allow for a sub-agent call that
reported a failure or left no file: send the same message once more. A run-2 file that
fails 09b's hard checks is never rerun by you; I decide. A full-run output that fails its
hard check is never rerun by you; I decide.

## What you must never do to make a check pass

- `git checkout`, `git restore`, `git reset`, `git stash`, `git clean`: not allowed, and
  not in your permission list.
- edit or delete a run-1 file under `courses/<course>/results/` or
  `courses/<course>/derived/`;
- edit the labeller's, card writer's or examiner's output;
- re-run a script until its output matches;
- change the expected number in the skill's table to match what you got;
- delete, move or edit a snapshot, a progress file or an older attempt.

A check that fails is information, not an obstacle (AGENTS.md rules 1, 7 and 9).

## Error types

`references/error-types.md` holds the five types `mistakes.md` uses in its "Error type"
column, with what each one looks like in this pipeline. Use those five names and no
others. You never write to `mistakes.md`: propose the text to me instead.
