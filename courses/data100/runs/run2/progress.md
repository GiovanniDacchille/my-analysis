# Run 2 progress

| stage | command | rows | check |
|---|---|---|---|
| 0 | `git status --porcelain` | 0 | clean tree, no output; model shown by the session: DeepSeek V4.1 Flash 1017 |
| 1a 03_validate | `python src/03_validate.py` | 55 label files, 1082 rows; report 556 x 5; labels 1082 x 9 | pass: exit 0, hard problems 0 (6 soft evidence warnings, unchanged output, no `M` line) |
| 1b 03i_validate_coverage | `python src/03i_validate_coverage.py` | 31 coverage files, 303 items; report 625 x 5; coverage 303 x 8 | pass: exit 0, hard problems 0 (2 soft `needs=0` warnings, unchanged output, no `M` line) |
| 1c 07_agreement | `python src/07_agreement.py` | agreement 12 x 14 (4 sets x 3 fields); details.md | pass: exit 0, R3 all200 type PASS / difficulty PASS, unchanged output |
| 1d 07b_coverage_agreement | `python src/07b_coverage_agreement.py` | coverage_agreement 30 x 12; .md | pass: exit 0, R4 NOT PASS 20/30 kappa 0.483 (run-1 result, unchanged output) |
| 1e 04_target_mix | `python src/04_target_mix.py` | target_mix 72 x 9 (6 rounds x 12 groups) | pass: exit 0, unchanged output |
| 1f 05_decks | `python src/05_decks.py` | 6 deck files, 779 x 106 each, 1558 copies per deck | pass: exit 0, unchanged output |
| 1g 06_score | `python src/06_score.py` | scores 14976 x 14; decisions.md 83 lines | pass: exit 0, unchanged output |
| 1h 08_recompute | `python src/08_recompute.py` | headline_check 10 lines x 7 | pass: exit 0, prints `08 RESULT: PASS - 06 reproduced`, unchanged output |
| 2 09_sample_rerun | `python src/09_sample_rerun.py --dry-run` then `python src/09_sample_rerun.py` | 6 inputs (3 label, 3 exam); sample 6 x 5 | pass: 3 `label` + 3 `exam` rows, `?? progress.md` and `?? runs/` only |
| 3a labeller batch_018 | labeller call 1 | `runs/run2/labels/batch_018.csv`, 20 rows | pass: 1 file, 20 rows, header 6 columns, nothing outside `runs/run2/` |
| 3b labeller batch_032 | labeller call 2 | `runs/run2/labels/batch_032.csv`, 20 rows | pass: 1 file, 20 rows, header 6 columns, nothing outside `runs/run2/` |
| 3c labeller batch_055 | labeller call 3 | `runs/run2/labels/batch_055.csv`, 2 rows | pass: 1 file, 2 rows, header 6 columns, nothing outside `runs/run2/` |
| 3d examiner ebatch_012 | examiner call 1 | `runs/run2/coverage/ebatch_012.csv`, 10 items | pass: 1 file, 10 rows, header 6 columns, nothing outside `runs/run2/` |
| 3e examiner ebatch_021 | examiner call 2 | `runs/run2/coverage/ebatch_021.csv`, 10 items | pass: 1 file, 10 rows, header 6 columns, nothing outside `runs/run2/` |
| 3f examiner ebatch_029 | examiner call 3 | `runs/run2/coverage/ebatch_029.csv`, 10 items | pass: 1 file, 10 rows, header 6 columns, nothing outside `runs/run2/`; 6 files in all |
| 4 09b_compare_runs | `python src/09b_compare_runs.py` | `runs/run2/run_comparison.md`, 258 lines | pass: hard checks 0 problems in 6 files. Run 2 vs run 1 (paired by id): type 42/42 100.0%, difficulty 42/42 100.0%, steps 13/42 31.0%; coverage 21/30 70.0%, needs 24/30 80.0%, covered 21/30 70.0%, card_ids Jaccard 1.0 20/30 66.7%. Old vs new, 21 relabelled batches: type 392/402 97.5%, difficulty 396/402 98.5%, steps 260/402 64.7%. 2 repaired rows in run 2 (batch_032 L04_C03, L14_C19) |

## Choices plan.md does not fix

1. Stage 1a and 1b: I treated the soft-check warnings as a pass — 03's 6 `soft_evidence_*` failures (batches 011, 021, 038) and 03i's 2 `soft_needs_at_least_one` failures (ebatch_012). `plan.md` and both skills set a bar only for hard problems, the expected row counts matched, and `git status` showed no `M` line, so the output is byte-identical to run 1; nothing in the plan says a soft warning is a stop.
2. Stage 1d: I treated `07b`'s `R4 NOT PASS` (20/30 agree, kappa 0.4828) as a run-1 result to reproduce, not a stop, because no stop rule names R4 and the script wrote both expected files.
3. Stage 3: to confirm each model call left one file at the right path with the right header I read the first one or two lines of each of the six run-2 outputs with the read tool. I did not read further, and I did not assess any label or coverage value; step 4 did the checks.
4. Stage 4 and `progress.md`: I put the comparison figures in the stage-4 `check` cell, because the skill fixes the table's columns but not where in the file those numbers go. I added no other section.
