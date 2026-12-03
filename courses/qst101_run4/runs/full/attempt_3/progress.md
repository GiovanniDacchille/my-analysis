# Run full — qst101_run4 — attempt_3

Restart after attempt_2 stopped at stage 22 (`03i_validate_coverage`, hard problem in
`derived/coverage/ebatch_003.csv`). Setup skipped (`runs/full/` already existed);
`course.json` re-read and unchanged; hand-label case from attempt_2's progress: `hand
labels: no`; `00_check_hand --summary` shows all four hand files missing, consistent
with that. `derived/coverage/ebatch_003.csv` is now absent (the other four coverage
files remain), so the examiner stage is incomplete and continues from that one call.

| stage | command | rows | check | found/ran |
|---|---|---|---|---|
| 0 start | `uv run python src/00_snapshot.py --write courses/qst101_run4/runs/full/attempt_3/before.txt` | 1261 files | model DeepSeek V4.1 Flash 1017; `before.txt` written | ran |
| 1 `01_convert` | — | — | completed in attempt_1 (pass, 11/11 SHA match); outputs present, not re-run | found |
| 2 `01b_lectures` | — | 5 rows, L01–L05 | completed in attempt_1 (pass); `derived/lectures.csv` present, not re-run | found |
| 3 `02_split_items` | — | 48 rows, 3 exams × 16 | completed in attempt_1 (pass, 180 = 180); `derived/items.csv` present, not re-run | found |
| 4 `02b_sample` | — | hand labels no | skipped | skipped |
| 5 `02c_sample_check` | — | hand labels no | skipped | skipped |
| 6 hand exam check | — | hand labels no | skipped | skipped |
| 7 card writer, first pass | — | 5 files, 122 cards | completed in attempt_2 (pass); `derived/cards/` present, not re-run | found |
| 8 card writer, second pass | — | `uncarded_slides` empty for all 5 lectures | no lecture qualifies; no `LNN_extra.csv` exists; 0 calls | ran |
| 9 `03a_merge_cards` | — | 122 cards, 5 card files, 0 hard problems | completed in attempt_2 (pass); `derived/cards.csv` present, not re-run | found |
| 10 `03b_sample_cards` | — | hand labels no | skipped | skipped |
| 11 hand card check | — | hand labels no | skipped | skipped |
| 12 `03c_make_batches` | — | 9 files, 170 rows (122 + 48) | completed in attempt_2 (pass); `derived/label_batches/` present, not re-run | found |
| 13 labeller tests | — | `results/label_tests.md` absent | skipped; labeller never called for a test | skipped |
| 14 labeller | — | 9 files, 170 rows | completed in attempt_2 (pass); `derived/labels/` present, not re-run | found |
| 15 `03_validate` | — | 170 rows in `labels.csv`; 0 hard problems | completed in attempt_2 (pass); `derived/labels.csv` present, not re-run | found |
| 16 `07_agreement` (first) | — | SKIP: hand labels not complete | completed in attempt_2 (SKIP, hand labels no); no file re-run | ran |
| 17 `03g_shortlist` | — | 720 shortlist rows (48 × 15); 5 exam batches | completed in attempt_2 (pass); `derived/shortlist.csv` present, not re-run | found |
| 18 `03h_sample_coverage` | — | hand labels no | skipped | skipped |
| 19 hand coverage check | — | hand labels no | skipped | skipped |
| 20 examiner tests | — | `results/examiner_tests.md` absent | skipped; examiner never called for a test | skipped |
| 21 examiner | one call, `ebatch_003` (the other 4 files found) | 5 files; 48 rows (10+10+10+10+8); headers exact; rows = distinct items in input | pass; compare PASS (3 added inside course, 0 outside) | ran |
| 22 `03i_validate_coverage` | `uv run python src/03i_validate_coverage.py --course qst101_run4` | 48 rows in `coverage.csv`; 5 coverage files; hard 0, soft 1 (`2023_q1_c: 26 words`) | pass; compare PASS (1 changed, 4 added inside course, 0 outside) | ran |
| 23 `07_agreement` (second) | `uv run python src/07_agreement.py --course qst101_run4 --if-available` | SKIP: hand labels not complete | pass (SKIP, hand labels no); compare PASS, nothing added | ran |
| 24 `07b_coverage_agreement` | `uv run python src/07b_coverage_agreement.py --course qst101_run4 --if-available` | SKIP: hand coverage judgements not found | pass (SKIP, hand labels no); compare PASS, nothing added | ran |
| 25 `04_target_mix` | `uv run python src/04_target_mix.py --course qst101_run4` | 36 rows = 3 rounds × (8 cells + 4 types); 48 items, 180 points | pass; compare PASS (1 changed, 5 added inside course, 0 outside) | ran |
| 26 `05_decks` | `uv run python src/05_decks.py --course qst101_run4` | 3 deck files, 122 rows × 106 columns (6 + 100 placebo); every deck 244 copies | pass; compare PASS (1 changed, 8 added inside course, 0 outside) | ran |
| 27 `06_score` | `uv run python src/06_score.py --course qst101_run4` | `scores.csv` 7488 × 14 = 3 rounds × 2 samples × 104 decks × 4 rate sets × 3 runs; `decisions.md` 83 lines | pass; R1 not met, R2 met, R2.b not met; compare PASS (1 changed, 10 added inside course, 0 outside) | ran |
| 28 `08_recompute` | `uv run python src/08_recompute.py --course qst101_run4` | 3 rounds reproduced, every cell `ok`; `08 RESULT: PASS - 06 reproduced` | pass; compare PASS (1 changed, 11 added inside course, 0 outside) | ran |
| 29 `10_value_summary` | `uv run python src/10_value_summary.py --course qst101_run4` | `type_mix.csv` 20 rows = K(5: 3 types + 2 difficulties) × (1 + 3 scopes); every scope 5 rows; `value_summary.md` written | pass; compare PASS (1 changed, 13 added inside course, 0 outside) | ran |
| 30 `11_figures` | `uv run python src/11_figures.py --course qst101_run4` | 4 PNG files: fig1–fig4 | pass; compare PASS (1 changed, 17 added inside course, 0 outside) | ran |

## Choices plan.md does not fix

1. Restart (step 0): stages 1–20 of attempt_3 were not re-run. Their outputs were
   present and attempts 1–2 logged them as passed; re-running them would only repeat
   work. Logged `found` (the skill's value for an output that exists and was not
   produced again).
2. Restart (step 0): hand labels taken as `no` from attempt_2's progress, confirmed by
   `00_check_hand --summary` showing all four hand files missing; no question asked,
   since the restart shortcut says not to.
3. Stage 21: `derived/coverage/ebatch_003.csv` was absent at the start of this attempt
   (the other four coverage files remained). I read the four present files (header
   exact, row counts equal to the batch item counts: 10+10+10+8) and sent one examiner
   call for `ebatch_003` only, not for the four that were valid.
4. Stage 22: `03i_validate_coverage` printed 0 hard problems and 1 soft problem
   (`2023_q1_c: 26 words`, evidence one word over the soft limit). The stage table asks
   for "0 hard problems" only, so the run continued; the soft problem was not fixed.
5. Stage 8: no second-pass calls, because `derived/card_counts.csv` has an
   `uncarded_slides` column and it is empty for all five lectures.
6. Stages 21 and 22: agent and script output accepted on the exact header, the row
   counts against the input, and the first and last data rows read; the full row-by-row
   check of agent output is the validators' job, not mine.

## Final

- Course: `qst101_run4`, existing course (no zip; `runs/full/` already existed, so setup
  was skipped and `course.json` was re-read unchanged).
- Attempt folder: `courses/qst101_run4/runs/full/attempt_3` (restart after attempt_1
  stopped at stage 7 and attempt_2 stopped at stage 22; both kept).
- Setup choices: none made in this session; hand labels: no (all four hand files
  missing).
- Stages found: 1, 2, 3, 7, 9, 12, 14, 15, 17 (outputs from earlier attempts, not
  re-run). Stages run: 0, 8, 21 (one examiner call for `ebatch_003`), 22–30. Stages
  skipped: 4–6, 10–11, 18–19 (hand labels no); 13 and 20 (no test files).
- 08 said `PASS` (`08 RESULT: PASS - 06 reproduced`).
- R1: not met (mean held-out Δ -14.606 pp; Δ > 0 in 0 of 3 rounds). R2: met (same sign
  in 3 of 3 memory settings). R2.b: not met (weighted deck beats 52 of 100 placebos).
- R3 and R4: not judged.
- Figures: `results/fig1_delta_by_round.png`, `results/fig2_placebo_means.png`,
  `results/fig3_cards_vs_exam_types.png`, `results/fig4_score_and_ceiling.png`.
- **model labels not checked against a human**
- **skill tests (L1-L4, E1-E3) not run on this course**

## For the student

**Where your files are** (all under `courses/qst101_run4/`):

- **Flashcards:** `derived/cards.csv`, one row per card (`card_id`, `lecture`, `slides`,
  `front`, `back`); 122 cards in total. The same cards, one file per lecture, are in
  `derived/cards/LNN.csv`. The CSV can be imported into a flashcard app such as Anki
  (front and back as the two fields).
- **What kind of card or exam question each one is:** `derived/labels.csv`: `type`
  (recall, compute, code, other) and `difficulty` (basic, advanced) for every card and
  every past exam item.
- **Which cards answer which past exam question:** `derived/coverage.csv`: for each exam
  item, `full`, `partial` or `none`, and the cards that cover it. Items marked `none` are
  things the past exams asked that no card covers.
- **The answer to the study question, in words:** `results/decisions.md`.
- **The pictures:** `results/fig1_delta_by_round.png` (weighted deck vs even deck, per
  exam held out), `results/fig2_placebo_means.png` (the weighted deck against random
  decks), `results/fig3_cards_vs_exam_types.png` (what the cards cover vs what the exams
  ask), `results/fig4_score_and_ceiling.png` (expected score and the most the cards could
  reach on each exam).
- **Cards vs exam points by type, and what the exams ask that the slides do not cover:**
  `results/value_summary.md`.
- **What this run did, stage by stage:** `runs/full/attempt_3/progress.md`.

**What the results mean:**

- "Spending more study on the kinds of questions past exams asked did **not** give a
  higher expected score on an unseen exam than spreading study evenly over all cards
  (mean difference: -14.606 percentage points; higher in 0 of 3 exams)."
- "The past-exam deck did no better than most decks with random weights (it beat 52 of
  100)."
- "The direction of this result is the same whether students are assumed to learn fast,
  at a medium pace or slowly."
- "The agents' labels were not checked against a person."
- "The coverage judgements were not checked against a person."
- "These are expected scores from a simple memory model, not results from real
  students."

