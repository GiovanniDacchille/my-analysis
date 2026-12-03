# Run full — qst101_run4 — attempt_2

Restart after attempt_1 stopped at stage 7 (card writer, billing failure). Setup skipped
(`runs/full/` already existed); `course.json` re-read and unchanged; hand-label case from
attempt_1's progress: `hand labels: no`; `00_check_hand --summary` shows all four hand
files missing, consistent with that.

| stage | command | rows | check | found/ran |
|---|---|---|---|---|
| 0 start | `uv run python src/00_snapshot.py --write courses/qst101_run4/runs/full/attempt_2/before.txt` | 1218 files | model DeepSeek V4.1 Flash 1017; `before.txt` written | ran |
| 1 `01_convert` | — | — | completed in attempt_1 (pass, 11/11 SHA match); outputs present, not re-run | found |
| 2 `01b_lectures` | — | 5 rows, L01–L05 | completed in attempt_1 (pass); `derived/lectures.csv` present, not re-run | found |
| 3 `02_split_items` | — | 48 rows, 3 exams × 16 | completed in attempt_1 (pass, 180 = 180); `derived/items.csv` present, not re-run | found |
| 4 `02b_sample` | — | hand labels no | skipped | skipped |
| 5 `02c_sample_check` | — | hand labels no | skipped | skipped |
| 6 hand exam check | — | hand labels no | skipped | skipped |
| 7 card writer, first pass | one call per lecture, L01→L05 | 5 files: 19+27+27+26+23 = 122 cards; headers exact; 5–30 rows each | pass; compare PASS (8 added inside course, 0 outside) | ran |
| 8 card writer, second pass | — | `uncarded_slides` empty for all 5 lectures (none > 20) | no lecture qualifies; no `LNN_extra.csv` exists; 0 calls | ran |
| 9 `03a_merge_cards` | `uv run python src/03a_merge_cards.py --course qst101_run4` | 122 cards, 5 card files, 0 hard problems (1 warning) | pass; compare PASS | ran |
| 10 `03b_sample_cards` | — | hand labels no | skipped | skipped |
| 11 hand card check | — | hand labels no | skipped | skipped |
| 12 `03c_make_batches` | `uv run python src/03c_make_batches.py --course qst101_run4` | 9 files, 170 rows (122 cards + 48 items), last 10 | pass; compare PASS | ran |
| 13 labeller tests | — | `results/label_tests.md` absent | skipped; labeller never called for a test | skipped |
| 14 labeller | one call per batch, batch_001→batch_009 | 9 files; 170 rows (20×8 + 10); headers exact; rows = input rows | pass; compare PASS | ran |
| 15 `03_validate` | `uv run python src/03_validate.py --course qst101_run4` | 170 rows in `labels.csv`; 0 hard, 0 soft; 9 label files | pass; compare PASS | ran |
| 16 `07_agreement` (first) | `uv run python src/07_agreement.py --course qst101_run4 --if-available` | SKIP: hand labels not complete | pass (SKIP, hand labels no) | ran |
| 17 `03g_shortlist` | `uv run python src/03g_shortlist.py --course qst101_run4` | 720 shortlist rows (48 × 15); 5 exam batches, last 120 rows | pass; compare PASS | ran |
| 18 `03h_sample_coverage` | — | hand labels no | skipped | skipped |
| 19 hand coverage check | — | hand labels no | skipped | skipped |
| 20 examiner tests | — | `results/examiner_tests.md` absent | skipped; examiner never called for a test | skipped |
| 21 examiner | one call per ebatch, ebatch_001→ebatch_005 | 5 files; 48 rows (10+10+10+10+8); headers exact; rows = distinct items in input | pass; compare PASS | ran |
| 22 `03i_validate_coverage` | `uv run python src/03i_validate_coverage.py --course qst101_run4` | exit 1; `coverage.csv` NOT written; hard 1, soft 2 | FAIL: `hard_card_ids_shortlist [ebatch_003]: 2024_q2_b: L02_C17 not in the item's 15 cards`; soft: `2023_q1_c: 26 words` (ebatch_001), `2024_q2_b` evidence not verbatim (ebatch_003); error type Wrong method (secondary: Overclaiming) | ran |

## Choices plan.md does not fix

1. Restart (step 0): stages 1–3 were not re-run in this attempt. Their outputs
   (`derived/slides/`, `derived/exams/`, `derived/lectures.csv`, `derived/items.csv`) were
   present and attempt_1 logged them as passed; re-running them would only re-check hashes.
   Logged `found` (the skill's value for an output that exists and was not produced again).
2. Restart (step 0): hand labels taken as `no` from attempt_1's progress (the rule in
   plan.md's Runs 4 and 5), confirmed by `00_check_hand --summary` showing all four hand
   files missing; no question asked, since the shortcut says not to.
3. Stage 8: no second-pass calls, because `derived/card_counts.csv` has an
   `uncarded_slides` column and it is empty for all five lectures (none has more than 20
   uncarded slides).
4. Stages 7, 14 and 21: each agent file was accepted on the exact header, the row count
   against its input, and the first and last data rows read; the full row-by-row check of
   agent output is the validators' job (stages 9, 15, 22), not mine.
5. Stage 22: `03i_validate_coverage` printed `coverage.csv NOT written`; I did not read
   `derived/coverage/` to work out which row was wrong beyond the line the script printed,
   and did not re-send the examiner call, because a failed hard check is not rerun by me.

## Stop

Stage 22, `03i_validate_coverage`, exited 1 and did not write `coverage.csv`. The printed
hard problem:

> HARD hard_card_ids_shortlist [ebatch_003]: 2024_q2_b: L02_C17 not in the item's 15 cards

Two soft problems came with it:

> soft soft_evidence_words [ebatch_001]: 2023_q1_c: 26 words
> soft soft_evidence_verbatim [ebatch_003]: 2024_q2_b: 'P(A ∩ B) = P(B) · P(A | B).'

The examiner's `ebatch_003.csv` cites a card (`L02_C17`) that is not among the 15 cards
shortlisted for `2024_q2_b`, and the evidence quoted for that row is not verbatim in the
cited card. Expected: every cited `card_ids` entry inside the item's own 15 cards, 0 hard
problems. Got: 1 hard problem in 1 of 5 coverage files (1 of 48 rows), 2 soft problems.
Error type: **Wrong method** (the examiner judged with a card outside its input; the
evidence claim is also **Overclaiming**).

Nothing was fixed: no coverage file was edited, no examiner call was re-sent, no script was
re-run, no file was restored. `attempt_2` stays for the next attempt.

State at the stop: cards 122, items 48, labels 170 (0 hard problems), shortlist 720,
coverage 48 rows written but not merged; stages 23–30 not reached; 08 not run; R1, R2,
R2.b, R3, R4 not judged; no figures.
