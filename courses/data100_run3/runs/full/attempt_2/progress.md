# Full run: data100_run3, attempt_2

Restart after attempt_1 stopped at stage 15 (`03_validate`, two hard `hard_ids_and_order`
failures). Setup is not repeated: `runs/full/` existed, `course.json` re-read, hand-label
choice taken from attempt_1's progress (`hand labels: no`; `00_check_hand --summary`
confirms all four hand files missing). Stages 1–14 stand as recorded in
`attempt_1/progress.md` and are not re-run; the run resumes at stage 15.

| stage | command | rows | check | found/ran |
|---|---|---|---|---|
| 0 start | `uv run python src/00_snapshot.py --write courses/data100_run3/runs/full/attempt_2/before.txt` | before.txt: 1099 files | model: DeepSeek V4.1 Flash 1017 (session menu); restart, attempt_1 last completed row = stage 14 | ran |
| 14 labeller (this attempt) | labeller, one call each for batch_027 and batch_048; the other 52 files read and valid | 54 files `derived/labels/batch_NNN.csv`; 20 rows each, batch_054 has 13; 2 written (027, 048), 52 found | exit 0; 2/2 calls left one file with the exact header and 20 in-order ids; snapshot PASS outside course, 4 added inside | ran |
| 15 03_validate | `uv run python src/03_validate.py --course data100_run3` | 54 label files, 1073 rows read; hard problems 0 (all 9 hard checks pass), soft problems 9 (7 `soft_evidence_rejoined`, 2 `soft_evidence_verbatim`); labels.csv 1073 rows | exit 0; snapshot PASS outside course, 1 changed + 5 added inside | ran |
| 16 07_agreement (first) | `uv run python src/07_agreement.py --course data100_run3 --if-available` | — | `SKIP: hand labels not complete` (hand labels: no) | skipped |
| 17 03g_shortlist | `uv run python src/03g_shortlist.py --course data100_run3` | shortlist.csv 4545 rows (303 × 15); 31 exam batch files, 4545 rows (last 3 items × 15); 0 items with no shared term | exit 0; snapshot PASS outside course, 37 added inside | ran |
| 18 03h_sample_coverage | (not run) | — | hand labels: no | skipped |
| 19 hand coverage check | (not run) | — | hand labels: no | skipped |
| 20 examiner tests | (not called) | — | `results/examiner_tests.md` does not exist | skipped |
| 21 examiner | examiner, one call per batch, ebatch_001…ebatch_031 | 31 files `derived/coverage/ebatch_NNN.csv`; 10 rows each, ebatch_031 has 3 (303 items total); header `item_id,coverage,needs,covered,card_ids,evidence` | exit 0; 31/31 calls left one file with the input's item rows; snapshot PASS outside course, 68 added inside | ran |
| 22 03i_validate_coverage | `uv run python src/03i_validate_coverage.py --course data100_run3` | 31 coverage files, 303 rows read; hard problems 3 (`hard_card_ids_shortlist`: ebatch_005 fa23_q2_c cites L14_C14, ebatch_014 fa24_q6_e cites L23_C15, ebatch_025 sp23_q9_d cites L22_C26 — none of the three cards is in that item's 15); soft problems 4 (`soft_evidence_verbatim` in the same 3 batches plus ebatch_021 fa25_q5_a); `coverage.csv` NOT written | exit code 1 — STOP; error type: Wrong method (examiner cited cards from outside each item's own 15; the evidence quoted for those rows is also not verbatim on the cited card); snapshot PASS outside course, 1 changed + 69 added inside | ran |

## Choices plan.md does not fix

1. Stage 0: resumed at stage 15 rather than re-walking stages 1–14, because the skill's rule is "the next stage is the first stage after the last completed row" and attempt_1's last completed row is stage 14; re-running `03c_make_batches` would have rewritten the 54 batch inputs behind 52 valid label files.
2. Stage 14 (this attempt): `derived/labels/batch_027.csv` and `derived/labels/batch_048.csv` are absent on restart (they existed and failed validation in attempt_1). Per the found/ran rule an absent label file gets the labeller call, so those two batches are labelled again and the other 52 are `found`. I did not create, edit or remove any label file myself.

## Final

(not final: the run stopped at stage 22, see below)

## Stop

Stage 22 `03i_validate_coverage` exited 1 and wrote no `coverage.csv`: three hard
`hard_card_ids_shortlist` failures. In `derived/coverage/ebatch_005.csv` the item
`fa23_q2_c` cites `L14_C14`, in `ebatch_014.csv` the item `fa24_q6_e` cites `L23_C15`, and
in `ebatch_025.csv` the item `sp23_q9_d` cites `L22_C26`; none of those three cards is
among that item's own 15 shortlisted cards, so the guessed id is not one the examiner was
allowed to use. Four soft `soft_evidence_verbatim` failures accompany them (`ebatch_005`,
`ebatch_014`, `ebatch_025`, and `ebatch_021` on `fa25_q5_a`): the quoted evidence is not
found word for word on the card it cites. Error type: Wrong method. Per the skill I did not
edit the coverage files or call the examiner again; the run stops here and waits for the
user's decision.

The run got as far as: stages 1–17 done (stage 15 passing this time, soft problems 9),
stages 18–20 skipped (hand labels: no; no examiner-test file), stage 21 done with 31
coverage files, stage 22 failed. Stages 23–30 have not run.

