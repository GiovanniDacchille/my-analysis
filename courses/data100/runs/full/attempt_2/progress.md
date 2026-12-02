# Full run, Data 100, attempt_2

Course: Data 100 (existing course, `courses/data100/`). Setup: restart — `runs/full/` already exists, so section 2 was skipped; `course.json` was read, not written (byte-identical, no `card_rule_version`, no setup `02_split_items` test). Hand labels: found (`00_check_hand.py --summary`: exam 120/120, check 20/20, cards 80/80, coverage 30/30), so stages 4–6, 10–11, 18–19 are skipped, not redrawn.

Attempt_1 stopped at stage 29. This attempt runs the fixed order in `run_all.py` from stage 1 again (V2-A2 in plan.md: run every script, find every agent stage complete); agent outputs are re-read and logged `found`, never rewritten.

| stage | command | rows | check | found/ran |
|---|---|---|---|---|
| 0 start | `uv run python src/00_snapshot.py --write courses/data100/runs/full/attempt_2/before.txt` | before.txt, 726 files | attempt_2 opened; model DeepSeek V4.1 Flash 1017 | ran |
| 1 01_convert | `uv run python src/01_convert.py --course data100` | 37/37 converted (25 slides + 12 exams); conversion_summary.csv 37 rows | raw SHA-256 37/37 match before and after; 0 files changed inside; snapshot PASS | ran |
| 2 01b_lectures | `uv run python src/01b_lectures.py --course data100` | 25 rows x 2 columns, L01..L25 in sorted order, 0 dropped | 0 files changed inside; snapshot PASS | ran |
| 3 02_split_items | `uv run python src/02_split_items.py --course data100` | I = 303 rows; 35/40/81/56/50/41 per exam | every exam >= 1 item; points+honor = stated on all 6 (100/90/89/68/130/51); snapshot PASS | ran |
| 4 02b_sample | - | - | hand labels found at setup; sample not redrawn | skipped |
| 5 02c_sample_check | - | - | hand labels found at setup | skipped |
| 6 hand exam check | - | - | hand_labels_exam.csv 120/120, check_items_me.csv 20/20 | skipped |
| 7 card writer, first pass | none (read `derived/cards/L01..L25.csv`) | 25 files, header `card_id,lecture,slides,front,back` exact on all 25; row counts from `card_counts.csv`: 30 each (750) | all valid, no call | found |
| 8 card writer, second pass | none (`L25_extra.csv` present) | 1 file, 29 rows, same exact header | `card_counts.csv` has no `uncarded_slides` column (the Data 100 case), so the >20 rule cannot be checked; no second pass planned, existing `L25_extra.csv` valid; snapshot after 7-8: 0 changed, 2 added inside, PASS outside | found |
| 9 03a_merge_cards | `uv run python src/03a_merge_cards.py --course data100` | C = 779 cards from 26 files (750 first pass + 29 second pass); 0 rows dropped, all 5 fields | 0 hard problems (40 counted warnings); 0 files changed inside; snapshot PASS | ran |
| 10 03b_sample_cards | - | - | hand_labels_cards_me.csv 80/80 | skipped |
| 11 hand card check | - | - | hand cards complete and ids from run 1 sample | skipped |
| 12 03c_make_batches | `uv run python src/03c_make_batches.py --course data100` | B = 55 files; 1082 rows (779 + 303); last batch 2 | 0 rows dropped, 55 mixed; 0 files changed inside; snapshot PASS | ran |
| 13 labeller tests | none | `results/label_tests.md` present (L1-L3 3/3 pass, run 1) | not called for a test | found |
| 14 labeller | none (read `derived/labels/batch_001..055.csv`) | 55 files, header `id,type,difficulty,steps,needs_figure,evidence` exact on all 55 | all valid; row equality left to 03_validate's hard check | found |
| 15 03_validate | `uv run python src/03_validate.py --course data100` | 1082 rows in labels.csv (779 + 303); 55 label files, 20 rows each, last 2 | 0 hard problems (6 soft: 3 evidence-rejoined, 3 evidence-verbatim); 0 files changed inside; snapshot PASS | ran |
| 16 07_agreement (first) | `uv run python src/07_agreement.py --course data100 --if-available` | 12 rows (4 sets x 3 fields) | R3 all200: type PASS (kappa 0.733), difficulty PASS (kappa 0.678); 0 files changed inside; snapshot PASS | ran |
| 17 03g_shortlist | `uv run python src/03g_shortlist.py --course data100` | 4545 shortlist rows (303 x 15); E = 31 ebatch files, 4545 rows (last 3 items) | 0 items with no shared term; 0 files changed inside; snapshot PASS | ran |
| 18 03h_sample_coverage | - | - | hand_coverage_items_me.csv 30/30 | skipped |
| 19 hand coverage check | - | - | hand coverage complete and ids from run 1 sample | skipped |
| 20 examiner tests | none | `results/examiner_tests.md` present (E1-E2, run 1) | not called for a test | found |
| 21 examiner | none (read `derived/coverage/ebatch_001..031.csv`) | 31 files, header `item_id,coverage,needs,covered,card_ids,evidence` exact on all 31 | all valid; rows checked by 03i_validate | found |
| 22 03i_validate_coverage | `uv run python src/03i_validate_coverage.py --course data100` | 303 rows in coverage.csv; E = 31 coverage files, 10 items each, last 3 | 0 hard problems (2 soft: needs=0 on fa24_q3_e_i, fa24_q3_e_ii); 0 files changed inside; snapshot PASS | ran |
| 23 07_agreement (second) | `uv run python src/07_agreement.py --course data100 --if-available` | 12 rows | R3 all200 PASS (type kappa 0.733, difficulty kappa 0.678); 0 files changed inside; snapshot PASS | ran |
| 24 07b_coverage_agreement | `uv run python src/07b_coverage_agreement.py --course data100 --if-available` | 30 rows | R4 NOT PASS: 20/30 (66.7%), kappa 0.483; card_ids Jaccard 0.744; 0 files changed inside; snapshot PASS | ran |
| 25 04_target_mix | `uv run python src/04_target_mix.py --course data100` | 72 rows = 6 rounds x (8 cells + 4 types) | 0 items dropped from the join; 0 files changed inside; snapshot PASS | ran |
| 26 05_decks | `uv run python src/05_decks.py --course data100` | 6 deck files; 779 rows x 106 columns each; 104 decks per round | every deck 1558 copies = 2 x 779; floor decks min 1 copy; 0 files changed inside; snapshot PASS | ran |
| 27 06_score | `uv run python src/06_score.py --course data100` | 14976 rows x 14 columns; decisions.md 83 lines | rows = 6 x 2 x 104 x 4 x 3; R1 not met, R2 met, R2.b not met; 0 files changed inside; snapshot PASS | ran |
| 28 08_recompute | `uv run python src/08_recompute.py --course data100` | 6 rounds x 5 cells reconciled against deck files | `08 RESULT: PASS - 06 reproduced`; 0 files changed inside; snapshot PASS | ran |
| 29 10_value_summary | `uv run python src/10_value_summary.py --course data100` | 35 rows = K 5 x (1 + 6 scopes), K = 3 types (code, compute, recall) + 2 difficulties (basic, advanced) present in labels.csv; each of the 7 scopes has the same 5 rows; value_summary.md written | count matches the table's K x (1 + N) with K read from labels.csv (no other/unclear label exists, so no row); 0 files changed inside; snapshot PASS | ran |
| 30 11_figures | `uv run python src/11_figures.py --course data100` | 4 PNG files: fig1_delta_by_round, fig2_placebo_means, fig3_cards_vs_exam_types, fig4_score_and_ceiling | all 4 written; 0 files changed inside; snapshot PASS | ran |

## Choices plan.md does not fix

1. Stage 0 (restart): `current_attempt.txt` read `attempt_1`, and one `attempt_<digits>` folder existed, so this attempt is `attempt_2`. I left `attempt_1` untouched and did not run section 2 (setup) again, because `runs/full/` already existed.
2. Stages 1-28: attempt_1 had run these and stopped at 29. I ran the fixed order from stage 1 again in this attempt (plan.md V2-A2: "run every script", agent stages found) instead of copying attempt_1's rows into this attempt's progress; every agent stage (7, 8, 13, 14, 20, 21) was re-read from its files and logged `found`, never rewritten, and every script rewrote only its own output, byte-identically (the snapshot reports 0 files changed inside `courses/data100/`).
3. Stage 0 check: the model the session shows is DeepSeek V4.1 Flash 1017, written in the stage 0 row.
4. Stages 7-8: checked the 26 card files by reading every header and taking each file's row count from `derived/card_counts.csv` (the card writer's own count), then confirming the total against the 779-card merge, rather than reading every card file in full. Ran the snapshot compare once after stage 8 for both stages, because both are read-only.
5. Stages 14 and 21: checked the 55 label files and the 31 coverage files by reading line 1 of each (exact header) and left row equality with the input batches to `03_validate` and `03i_validate_coverage`, which report it as a hard check in the next stage.
6. Stage 29: the stage table's expected count is `K x (1 + N)` with `K` at most 6 and "a type no card or item carries has no row", so I read `K` from `derived/labels.csv` (3 types: code, compute, recall; 2 difficulties: basic, advanced; K = 5) and 35 = 5 x 7 matched, with the same 5 rows in each of the 7 scopes. attempt_1 had read the expected count as a fixed `(4 + 2) x 7 = 42` and stopped at 35; the script's output here is byte-identical to attempt_1's (snapshot: 0 changed inside), so no file differs and nothing was rerun to change a result.

## Stop

None in this attempt.

## Final

- Course: Data 100, `courses/data100/` — existing course, no zip; `course.json` byte-identical (nothing written, no `card_rule_version` added, setup `02_split_items` test not run because nothing was corrected).
- Attempt folder: `courses/data100/runs/full/attempt_2/` (restart; attempt_1 kept as it stopped).
- Setup choices: `course.json` confirmed as it stands; hand labels found (exam 120/120, check 20/20, cards 80/80, coverage 30/30), so stages 4-6, 10-11, 18-19 were skipped, not redrawn.
- Stages: 30 stages. Ran: 0, 1, 2, 3, 9, 12, 15, 16, 17, 22, 23, 24, 25, 26, 27, 28, 29, 30. Found: 7, 8, 13, 14, 20, 21. Skipped: 4, 5, 6, 10, 11, 18, 19.
- Counts: L = 25 lectures; C = 779 cards; I = 303 items; N = 6 exams; B = 55 label batches; E = 31 examiner batches; P = 100 placebos.
- `08_recompute`: `08 RESULT: PASS - 06 reproduced`; every snapshot compare ended `PASS: nothing outside courses/data100/ changed`.
- R1: **not met** (mean held-out Δ -6.063 pp, positive in 0/6 rounds).
- R2: **met** (same sign in 3/3 memory settings; the shared sign is negative: -6.063 / -4.929 / -4.349 pp).
- R2.b: **not met** (weighted beats 68/100 placebo decks; needs ≥ 95).
- R3: **PASS** — all200 type kappa 0.733 (F1 0.847), difficulty kappa 0.678 (F1 0.837).
- R4: **not judged as pass — NOT PASS** — 20/30 items agree (66.7%), kappa 0.483 [0.250, 0.728]; card_ids Jaccard 0.744.
- Figures: `results/fig1_delta_by_round.png`, `fig2_placebo_means.png`, `fig3_cards_vs_exam_types.png`, `fig4_score_and_ceiling.png` (all 4 written).
- Skill tests (L1-L4, E1-E3) not run on this course: `results/label_tests.md` (L1-L3) and `results/examiner_tests.md` (E1-E2) exist from run 1 and were logged `found`, not called.
