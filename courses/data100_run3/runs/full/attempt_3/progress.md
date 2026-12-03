# Full run: data100_run3, attempt_3

Restart after attempt_2 stopped at stage 22 (`03i_validate_coverage`, three hard
`hard_card_ids_shortlist` failures). Setup is not repeated: `runs/full/` existed,
`course.json` re-read, hand-label choice taken from attempt_1 and attempt_2 progress
(`hand labels: no`; `00_check_hand --summary` confirms all four hand files missing).
Stages 1–21 stand as recorded in `attempt_1/progress.md` and `attempt_2/progress.md` and
are not re-run; the run resumes at stage 22. The three coverage files attempt_2 found
invalid (`ebatch_005.csv`, `ebatch_014.csv`, `ebatch_025.csv`) are no longer present in
`derived/coverage/` (28 of 31 files present), so those three get the examiner call and the
other 28 are `found`.

| stage | command | rows | check | found/ran |
|---|---|---|---|---|
| 0 start | `uv run python src/00_snapshot.py --write courses/data100_run3/runs/full/attempt_3/before.txt` | before.txt: 1169 files | model: DeepSeek V4.1 Flash 1017 (session menu); restart, attempt_2 last completed row = stage 21 | ran |
| 21 examiner (this attempt) | examiner, one call each for ebatch_005, ebatch_014, ebatch_025 (the other 28 files found) | 31 files `derived/coverage/ebatch_NNN.csv`; 10 rows each, ebatch_031 has 3 (303 items); 3 written (005, 014, 025), 28 found | exit 0; 3/3 calls left one file with the input's item rows; snapshot (below) PASS outside course | ran |
| 22 03i_validate_coverage | `uv run python src/03i_validate_coverage.py --course data100_run3` | 31 coverage files, 303 rows read; hard problems 1 (`hard_card_ids_shortlist`: ebatch_025 `sp23_q9_d` cites L22_C26, not among that item's 15); soft problems 2 (`soft_evidence_verbatim`: the same row, and ebatch_021 `fa25_q5_a`); levels all 303 rows full 101 / partial 70 / none 132; `coverage.csv` NOT written | exit code 1 — STOP; error type: Wrong method (examiner cited a card outside the item's own 15 and quoted evidence not verbatim on it); snapshot PASS outside course, 1 changed + 5 added inside | ran |

## Choices plan.md does not fix

1. Stage 0: resumed at stage 22 rather than re-walking stages 1–21, because the skill's rule is "the next stage is the first stage after the last completed row" and attempt_2's last completed row is stage 21. Re-running `03c_make_batches` or `03g_shortlist` would have rewritten inputs behind 54 valid label files and 31 valid coverage files.
2. Stage 21 (this attempt): the three coverage files absent after attempt_2 (`ebatch_005.csv`, `ebatch_014.csv`, `ebatch_025.csv`) got the examiner call again; the 28 present and valid files are `found`. I did not create, edit or remove any coverage file.
3. Stage 22: the validator's one hard and two soft failures are reported as they printed; I did not edit the coverage files or call the examiner again (a full-run output that fails its hard check is never rerun by me).

## Final

(not final: the run stopped at stage 22, see below)

## Stop

Stage 22 `03i_validate_coverage` exited 1 and wrote no `coverage.csv`: one hard
`hard_card_ids_shortlist` failure. In `derived/coverage/ebatch_025.csv` the item
`sp23_q9_d` cites `L22_C26`, which is not among that item's 15 shortlisted cards, so the
card id is not one the examiner was allowed to use. Two soft `soft_evidence_verbatim`
failures accompany it: the same `sp23_q9_d` row (evidence "When the model estimates a low
probability for Class 1." not found word for word on the cited card) and `ebatch_021`
`fa25_q5_a` ("With two features it is a line"). This is the same item and the same card id
attempt_2 failed on, so the examiner made the same mistake again after a fresh call; its
own report claimed its cited ids were within each item's 15, which the validator shows is
not true for this row. Error type: Wrong method. Per the skill I did not edit the coverage
files or call the examiner again; the run stops here and waits for your decision.

The run got as far as: stages 1–21 done (stage 21's three re-made coverage files written),
stages 4–6, 10–11 and 18–20 skipped (hand labels: no; no labeller- or examiner-test file),
stage 22 failed. Stages 23–30 have not run.
