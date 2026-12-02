# Full run, Data 100, attempt_1

Course: Data 100 (existing course, `courses/data100/`). Setup: `course.json` confirmed unchanged as it stands (user: do not write it, do not add `card_rule_version`, no `02_split_items` test because nothing was corrected). Hand labels: found (exam 120/120, check 20/20, cards 80/80, coverage 30/30); sampling stages skipped, not redrawn.

| stage | command | rows | check | found/ran |
|---|---|---|---|---|
| 0 start | `uv run python src/00_snapshot.py --write courses/data100/runs/full/attempt_1/before.txt` | before.txt, 723 files | attempt_1 opened; model DeepSeek V4.1 Flash 1017 | ran |
| 1 01_convert | `uv run python src/01_convert.py --course data100` | 37/37 converted (25 slides + 12 exams); conversion_summary.csv 37 rows | raw SHA-256 37/37 match before and after; snapshot PASS | ran |
| 2 01b_lectures | `uv run python src/01b_lectures.py --course data100` | 25 rows x 2 columns, L01..L25 sorted | snapshot PASS | ran |
| 3 02_split_items | `uv run python src/02_split_items.py --course data100` | I = 303 rows; 35/40/81/56/50/41 per exam | every exam >=1 item; points+honor = stated on all 6 (100/90/89/68/130/51); snapshot PASS | ran |
| 4 02b_sample | - | - | hand labels found at setup; sample not redrawn | skipped |
| 5 02c_sample_check | - | - | hand labels found at setup | skipped |
| 6 hand exam check | - | - | hand_labels_exam.csv 120/120, check_items_me.csv 20/20 | skipped |
| 7 card writer, first pass | none (read `derived/cards/L01..L25.csv`) | 25 files, header `card_id,lecture,slides,front,back` exact; 30 rows each per `card_counts.csv` | all valid, no call | found |
| 8 card writer, second pass | none (`L25_extra.csv` present) | 1 file, 29 rows | `card_counts.csv` has no `uncarded_slides` column, so the >20 rule cannot be checked; no second pass planned, existing `L25_extra.csv` valid | found |
| 9 03a_merge_cards | `uv run python src/03a_merge_cards.py --course data100` | C = 779 cards from 26 files (750 first pass + 29 second pass) | 0 rows dropped, all 5 fields, 0 hard problems (40 counted warnings); snapshot PASS | ran |
| 10 03b_sample_cards | - | - | hand_labels_cards_me.csv 80/80 | skipped |
| 11 hand card check | - | - | hand cards complete and ids from run 1 sample | skipped |
| 12 03c_make_batches | `uv run python src/03c_make_batches.py --course data100` | B = 55 files; 1082 rows (779 + 303); last batch 2 | 0 rows dropped; 55 mixed batches; snapshot PASS | ran |
| 13 labeller tests | none | `results/label_tests.md` present (L1-L3 3/3 pass, run 1) | not called for a test | found |
| 14 labeller | none (read `derived/labels/batch_001..055.csv`) | 55 files, header `id,type,difficulty,steps,needs_figure,evidence` exact on all | all valid; rows checked by 03_validate | found |
| 15 03_validate | `uv run python src/03_validate.py --course data100` | 1082 rows in labels.csv (779 + 303); 55 label files | 0 hard problems (6 soft: 3 evidence-rejoined, 3 evidence-verbatim); snapshot PASS | ran |
| 16 07_agreement (first) | `uv run python src/07_agreement.py --course data100 --if-available` | 12 rows (4 sets x 3 fields) | R3 all200: type PASS (kappa 0.733), difficulty PASS (kappa 0.678); snapshot PASS | ran |
| 17 03g_shortlist | `uv run python src/03g_shortlist.py --course data100` | 4545 shortlist rows (303 x 15); E = 31 ebatch files, 4545 rows (last 3 items) | 0 items with no shared term; snapshot PASS | ran |
| 18 03h_sample_coverage | - | - | hand_coverage_items_me.csv 30/30 | skipped |
| 19 hand coverage check | - | - | hand coverage complete and ids from run 1 sample | skipped |
| 20 examiner tests | none | `results/examiner_tests.md` present (E1-E2, run 1) | not called for a test | found |
| 21 examiner | none (read `derived/coverage/ebatch_001..031.csv`) | 31 files, header `item_id,coverage,needs,covered,card_ids,evidence` exact on all | all valid; rows checked by 03i_validate | found |
| 22 03i_validate_coverage | `uv run python src/03i_validate_coverage.py --course data100` | 303 rows in coverage.csv; E = 31 coverage files | 0 hard problems (2 soft: needs=0 on fa24_q3_e_i, fa24_q3_e_ii); snapshot PASS | ran |
| 23 07_agreement (second) | `uv run python src/07_agreement.py --course data100 --if-available` | 12 rows | R3 all200 PASS (type kappa 0.733, difficulty kappa 0.678); snapshot PASS | ran |
| 24 07b_coverage_agreement | `uv run python src/07b_coverage_agreement.py --course data100 --if-available` | 30 rows | R4 NOT PASS: 20/30 (66.7%), kappa 0.483; card_ids Jaccard 0.744; snapshot PASS | ran |
| 25 04_target_mix | `uv run python src/04_target_mix.py --course data100` | 72 rows = 6 rounds x (8 cells + 4 types) | 0 items dropped from the join; snapshot PASS | ran |
| 26 05_decks | `uv run python src/05_decks.py --course data100` | 6 deck files; 779 rows x 106 columns each | every deck 1558 copies = 2 x 779; snapshot PASS | ran |
| 27 06_score | `uv run python src/06_score.py --course data100` | 14976 rows x 14 columns; decisions.md 83 lines | rows = 6 x 2 x 104 x 4 x 3; R1 not met, R2 met, R2.b not met; snapshot PASS | ran |
| 28 08_recompute | `uv run python src/08_recompute.py --course data100` | 6 rounds x 5 cells reconciled against deck files | `08 RESULT: PASS - 06 reproduced`; snapshot PASS | ran |
| 29 10_value_summary | `uv run python src/10_value_summary.py --course data100` | expected 42 rows = (4 types + 2 difficulties) x (1 + 6); got 35 | FAIL: `results/type_mix.csv` has 35 rows; the 7 `other/unclear` type rows are absent because no label in labels.csv has that value (type 710 recall / 45 compute / 24 code cards; 139 / 83 / 81 items). `value_summary.md` written; snapshot PASS. Error type: Wrong method | ran |

## Choices plan.md does not fix

1. Setup (stage 0): left `course.json` byte-identical and did not run the setup `02_split_items` test, on the user's instruction; ran `02_split_items` only as the run's stage 3, where the fixed order requires it.
2. Stage 7: checked the 26 existing card files by reading each header and taking each file's row count from `derived/card_counts.csv` (the card writer's own count), then confirmed the total against the 779-card merge, rather than reading every 30-row file in full.
3. Stages 14 and 21: checked the 55 label files and 31 coverage files by reading line 1 of each (exact header), and left row equality with the input batches to `03_validate` and `03i_validate_coverage`, which report it as a hard check.
4. Stage 29: accepted no substitution when the count did not match; stopped instead of writing or re-running anything.

## Stop

Stage 29 `10_value_summary` wrote `results/type_mix.csv` with 35 rows where the stage table expects `(4 + 2) × (1 + N)` = 42. The file has rows for the 3 type values present in `labels.csv` (code, compute, recall) and 2 difficulty values, for 7 scopes each: 5 × 7 = 35. The 7 missing rows are the `other/unclear` type, which no card or item in this course carries. `value_summary.md` was written; the snapshot compare passed; `08` had printed PASS at stage 28. Nothing was changed or re-run. Per the check rules I stopped before stage 30 (`11_figures`).
