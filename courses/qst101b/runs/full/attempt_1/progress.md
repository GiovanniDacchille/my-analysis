# Full run — qst101b — attempt_1

Course came in as an existing course (`/run-pipeline full qst101b`). `course.json`
confirmed unchanged during setup; the 11 PDFs are 5 slide decks and 3 question/solution
pairs; `runs/full/` did not exist before this attempt.

Setup notes: hand labels: no (every hand file missing; no sample drawn, so R3 and R4 are
not judged and the final report carries the sentence "model labels not checked against a
human"). Hand-label stages 4–6, 10–11 and 18–19 are skipped.

| stage | command | rows | check | found/ran |
|---|---|---|---|---|
| 0 start | `uv run python src/00_snapshot.py --write courses/qst101b/runs/full/attempt_1/before.txt` | 811 files | attempt_1 created; before.txt written; model DeepSeek V4.1 Flash 1017 (1017) | ran |
| 1 01_convert | `uv run python src/01_convert.py --course qst101b` | 11 files (5 slides + 6 exams), conversion_summary.csv 11 rows | raw SHA-256 11/11 match before and after; 48 solution boxes; snapshot PASS | ran |
| 2 01b_lectures | `uv run python src/01b_lectures.py --course qst101b` | L = 5 rows | L01…L05 in sorted order; 0 PDFs dropped; snapshot PASS | ran |
| 3 02_split_items | `uv run python src/02_split_items.py --course qst101b` | I = 48 items (16 per exam) | points + honor = stated (60) in 3/3 exams; 48 solution answers; snapshot PASS | ran |
| 4 02b_sample | — | — | hand labels: no | skipped |
| 5 02c_sample_check | — | — | hand labels: no | skipped |
| 6 hand exam check | — | — | hand labels: no | skipped |
| 7 card writer, first pass | one call per row of `lectures.csv` (5 calls) | 138 cards: L01 29, L02 22, L03 29, L04 30, L05 28 | 5 files, header exact, 5–30 rows each; snapshot PASS | ran |
| 8 card writer, second pass | none | — | `card_counts.csv` has `uncarded_slides`; empty for all 5 lectures, so no lecture has more than 20 uncarded slides | skipped |
| 9 03a_merge_cards | `uv run python src/03a_merge_cards.py --course qst101b` | expected 138 cards from 5 files; got 9 hard-check errors, no files written | FAIL, exit 1: rows with 6 fields where 5 were expected, unquoted comma in `front` — `L02.csv` line 14 (`L02_C13`), line 19 (`L02_C18`), line 21 (`L02_C20`); `L03.csv` line 18 (`L03_C17`), line 28 (`L03_C27`); `L05.csv` line 18 (`L05_C17`); plus 3 follow-on "no first-pass card file" errors for L02, L03, L05. Error type: Wrong method (agent output does not match the 5-field format it claims) | ran |

## Stop

Stage 9 `03a_merge_cards` exited 1 and wrote nothing. Six card rows in three card-writer
files have 6 fields where the file's 5-field header says 5, because the `front` text
contains a comma and is not quoted: `courses/qst101b/derived/cards/L02.csv` line 14
(`L02_C13`), line 19 (`L02_C18`), line 21 (`L02_C20`); `L03.csv` line 18 (`L03_C17`),
line 28 (`L03_C27`); `L05.csv` line 18 (`L05_C17`). The three other errors ("no
first-pass card file") are a consequence of those files failing the hard check. Expected
138 cards from 5 files; got none merged. Error type: Wrong method.

I did not edit, re-quote or re-run any card file: the card writer's output is not mine to
change, and a re-run of the stage is your decision. The stop is written here and nowhere
else.

## Choices plan.md does not fix

1. At start, a `shell` call and a `read` of the `courses` directory were denied; I used the
   read tool on the named files instead, which the skill's setup requires.

## Final

(pending)
