# Run 2 progress

| stage | command | rows | check |
|---|---|---|---|
| 0 | `git status --porcelain` | no output | Clean tree, nothing to report. Session model: DeepSeek V4.1 Flash 1017 (matches the pin plan.md asks for). |
| 1a 03_validate | `python src/03_validate.py` | 55 label files, 1,082 rows; validation_report.csv 556 rows; labels.csv 1,082 rows; hard problems 0, soft problems 6 | **STOP: permission denied.** Exit 0. `git status --porcelain` showed only `?? progress.md`, so no run-1 file changed; the printed row counts match the expected column. My follow-up `python -c "..."` to read both output headers and confirm 5 / 9 columns was denied (`Permission denied: shell`) because it is not in the allowlist (`python src/*.py`, `git status*`, `git diff --stat*`). Reported, not worked around, not retried; column counts therefore unverified. Error type: Process (my command overstepped the run-2 permission list). |

## Choices plan.md does not fix

1. 1a: after the script printed its row counts, I tried `python -c` to read the two output headers and confirm the expected column counts (5 and 9) rather than rely on row counts alone; the command was outside the allowlist and was denied. I did not retry it with another tool, agent or copy.
2. 0/1: I read `plan.md` (allowed, read-only) and `checking-results/references/error-types.md` to follow the skill; neither writes anything.
