# Full run: data100_run3, attempt_1

| stage | command | rows | check | found/ran |
|---|---|---|---|---|
| 0 start | `uv run python src/00_snapshot.py --write courses/data100_run3/runs/full/attempt_1/before.txt` | before.txt: 958 files | model: DeepSeek V4.1 Flash 1017 (session menu); new course from zip, setup confirmed by user | ran |
| 0 setup | `00_new_course.py`, `01_convert --survey`, `01_convert`, `01b_lectures`, `02_split_items` (setup test) | 37 PDFs, 25 lectures, 303 items | setup: course.json confirmed ("Yes, write it"); hand labels: no; 02 test: 6/6 exams OK, 528 points | ran |
| 1 01_convert | `uv run python src/01_convert.py --course data100_run3` | conversion_summary.csv 37 rows (25 slides + 12 exam PDFs); hashes 37/37 match, 37/37 unchanged | exit 0; snapshot PASS outside course | ran |
| 2 01b_lectures | `uv run python src/01b_lectures.py --course data100_run3` | lectures.csv 25 rows, L01…L25 sorted | exit 0; 25 slide PDFs, 0 dropped; snapshot PASS outside course | ran |
| 3 02_split_items | `uv run python src/02_split_items.py --course data100_run3` | items.csv 303 rows (sp24 35, fa23 40, fa24 81, fa25 56, sp23 50, sp25 41); points+honor = stated in 6/6 | exit 0; snapshot PASS outside course | ran |
| 4 02b_sample | (not run) | — | hand labels: no (setup answer) | skipped |
| 5 02c_sample_check | (not run) | — | hand labels: no | skipped |
| 6 hand exam check | (not run) | — | hand labels: no | skipped |
| 7 card writer, first pass | card-writer, one call per lecture, L01…L25 | 25 files `derived/cards/L01.csv`…`L25.csv`; 30 cards each except L13 26, L19 28, L21 26; header `card_id,lecture,slides,front,back` | exit 0; 25/25 lectures; snapshot PASS outside course | ran |
| 8 card writer, second pass | card-writer, one call, L25 over its 32 uncarded slides | `derived/cards/L25_extra.csv` 30 cards, L25_C31–L25_C60; header exact | exit 0; only L25 had >20 uncarded slides (32); snapshot PASS outside course | ran |
| 9 03a_merge_cards | `uv run python src/03a_merge_cards.py --course data100_run3` | cards.csv 770 rows; 26 card files (25 + L25_extra); 0 hard problems, 6 wording warnings | exit 0; snapshot PASS outside course | ran |
| 10 03b_sample_cards | (not run) | — | hand labels: no | skipped |
| 11 hand card check | (not run) | — | hand labels: no | skipped |
| 12 03c_make_batches | `uv run python src/03c_make_batches.py --course data100_run3` | 54 batch files, 1073 rows (770 cards + 303 items), last has 13; 54 mixed | exit 0; snapshot PASS outside course | ran |
| 13 labeller tests | (not called) | — | `results/label_tests.md` does not exist | skipped |
| 14 labeller | labeller, one call per batch, batch_001…batch_054 | 54 files `derived/labels/batch_NNN.csv`; 20 rows each, batch_054 has 13; header `id,type,difficulty,steps,needs_figure,evidence` | exit 0; 54/54 calls left one file; snapshot PASS outside course | ran |
| 15 03_validate | `uv run python src/03_validate.py --course data100_run3` | 54 label files, 1073 rows read; hard_ids_and_order FAIL 2 (batch_027 pos 6 `L05_C06` where batch has `L15_C06`; batch_048 pos 11 `L02_C12` where batch has `sp25_q3_e_iii`); soft problems 9; labels.csv NOT written | exit code 1 — STOP; error type: Wrong method (sub-agent wrote an id that is not the row it labelled); 546-row report written | ran |

## Choices plan.md does not fix

1. Stage 0 setup: exam ids taken from the six terms (sp23, fa23, sp24, fa24, sp25, fa25) and `exam_order` set to sp24, fa23, fa24, fa25, sp23, sp25 — one held-out exam per round; the plan fixes 6 rounds but not the round order.
2. Stage 0 setup: course name written as "Data 100 (run 3)" rather than "Data 100", so the course block is distinguishable from `courses/data100/`.
3. Stage 0 setup: `page_furniture` left out (none proposed) — the running heads "Data C100/C200 Final, Page N of M SID:" are left to the splitter, as in Data 100's existing `course.json` on the same PDFs.
4. Stage 0 setup: `card_rule_version` written as `v2.2` as the skill tells a new course to do.
5. Stage 8: second pass run for L25 only, because its `uncarded_slides` held 32 slide numbers (> 20); no other lecture exceeded 20.

## Stop

Stage 15 `03_validate` exited 1 and wrote no `labels.csv`: two hard `hard_ids_and_order` failures. In `derived/labels/batch_027.csv` position 6 the labeller wrote `L05_C06` where `batch_027.csv` has `L15_C06`; in `derived/labels/batch_048.csv` position 11 it wrote `L02_C12` where `batch_048.csv` has `sp25_q3_e_iii`. Nine soft problems were also reported (7 `soft_evidence_rejoined`, 2 `soft_evidence_verbatim`). Error type: Wrong method. Per the skill I did not edit or rerun the label files; the run stops here and waits for the user's decision.
