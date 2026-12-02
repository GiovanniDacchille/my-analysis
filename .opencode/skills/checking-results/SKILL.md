---
name: checking-results
description: Check one stage of run 2 before the next stage starts - exit code, the printed row and column counts against the run-pipeline table, git status, and the stage's own result - then log the line in courses/<course>/runs/run2/progress.md and name a failure with one of mistakes.md's error types
---

# Checking results (v1.2, 12/02/2026)

Load this skill after every stage of `run-pipeline`, before the next stage starts. One
stage, four checks. You never fix a result; you accept it, or you stop.

## The four checks

1. **Exit code.** 0 is the only pass. A non-zero code is a stop, even if the output
   looks right.
2. **The counts.** The script prints what it wrote, for example
   `Wrote courses/<course>/results/scores.csv (14976 rows x 14 columns)`. Compare that line with the
   `expected` column of the table in the `run-pipeline` skill. That table is the one
   place the numbers live; do not keep a second copy. If a script does not print the column    count, read the first line of the output file with the read tool and count the columns. Never use `python -c` or any command that is not in your allowed list.
3. **`git status --porcelain`.** After a script in step 1 it must print nothing except
   `?? courses/<course>/runs/run2/progress.md` and `?? courses/<course>/runs/`. After a model call in step 3 it must print nothing
   except those and the files under `courses/<course>/runs/run2/`. Any `M` line is a stop.
4. **The stage's own result.** Step 1h must print `PASS`; step 2 must give six rows;
   step 3 must leave one file per call; step 4 must report `0 problems`.

## What a pass looks like in courses/<course>/runs/run2/progress.md

```
| 1g 06_score | `uv run python src/06_score.py --course <course>` | 14976 x 14, decisions.md 83 lines | pass |
```

The row goes in even when the stage passes. A stage with no row was not checked.

## What to do with a failure

1. Stop the pipeline. Do not start the next stage.
2. Write the failing line in `courses/<course>/runs/run2/progress.md`, with the file, the expected number, the
   number you got, and the error type from `references/error-types.md` that fits.
3. Report it to me in the session and ask. Do not fix it, do not re-run it to see if it
   changes, do not restore a file.

The only rerun this skill allows is the one `run-pipeline` step 3 allows: a sub-agent
call that reported a failure or left no file may be sent the same message once more.
A run-2 file that fails 09b's hard checks is never rerun by you; I decide.

## What you must never do to make a check pass

- `git checkout`, `git restore`, `git reset`, `git stash`, `git clean`: not allowed, and
  not in your permission list.
- edit or delete a run-1 file under `courses/<course>/results/` or `courses/<course>/derived/`;
- edit the labeller's or examiner's run-2 file;
- re-run a script until its output matches;
- change the expected number in the `run-pipeline` table to match what you got.

A check that fails is information, not an obstacle (AGENTS.md rules 1, 7 and 9).

## Error types

`references/error-types.md` holds the five types `mistakes.md` uses in its "Error type"
column, with what each one looks like in this pipeline. Use those five names and no
others. You never write to `mistakes.md`: propose the text to me instead.
