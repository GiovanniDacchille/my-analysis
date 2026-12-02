# Full run — qst101b — attempt_2

Restart of an existing course (`/run-pipeline full qst101b`). Setup was done in
`attempt_1` and is not repeated: `course.json` is unchanged (3 exams 2023/2024/2025, 5
slide decks, text answers with marker `Answer:`, part labels `(a)`, point tags
`(N points)`, stated total `Total: N points`). `attempt_1` stopped at stage 9
(`03a_merge_cards`) because six card rows in three card-writer files held 6 fields where
the 5-field header says 5; its five card files and `card_counts.csv` were kept in
`runs/full/attempt_1/cards_v2.2_invalid/`, and `derived/cards/` is empty.

Setup notes: hand labels: no (`00_check_hand.py --summary`: all four hand files missing).
No sample was drawn; R3 and R4 are not judged and the final report carries the sentence
"model labels not checked against a human". Hand-label stages 4–6, 10–11 and 18–19 are
skipped.

| stage | command | rows | check | found/ran |
|---|---|---|---|---|
| 0 start | `uv run python src/00_snapshot.py --write courses/qst101b/runs/full/attempt_2/before.txt` | 820 files | attempt_2 created; before.txt written; model DeepSeek V4.1 Flash 1017 (1017) | ran |
| 1 01_convert | `uv run python src/01_convert.py --course qst101b` | 11 files (5 slides + 6 exams); conversion_summary.csv 11 rows | raw SHA-256 11/11 match before and after; 48 solution boxes; snapshot PASS | ran |
| 2 01b_lectures | `uv run python src/01b_lectures.py --course qst101b` | L = 5 rows | L01…L05 in sorted order; 0 PDFs dropped; snapshot PASS | ran |
| 3 02_split_items | `uv run python src/02_split_items.py --course qst101b` | I = 48 items (16 per exam) | points + honor = stated (60) in 3/3 exams; 48 solution answers; snapshot PASS | ran |
| 4 02b_sample | — | — | hand labels: no | skipped |
| 5 02c_sample_check | — | — | hand labels: no | skipped |
| 6 hand exam check | — | — | hand labels: no | skipped |
| 7 card writer, first pass | one call per row of `lectures.csv` (5 calls) | 137 cards: L01 23, L02 29, L03 28, L04 28, L05 29 | 5 files, header exact, 5–30 rows each; snapshot PASS | ran |
| 8 card writer, second pass | none | — | `card_counts.csv` has `uncarded_slides`; empty for all 5 lectures, so no lecture has more than 20 uncarded slides | skipped |
| 9 03a_merge_cards | `uv run python src/03a_merge_cards.py --course qst101b` | C = 137 cards from 5 files; card_validation.csv 5 rows | 137/137 data rows have exactly 5 fields; 0 hard problems; 0 warnings; snapshot PASS | ran |
| 10 03b_sample_cards | — | — | hand labels: no | skipped |
| 11 hand card check | — | — | hand labels: no | skipped |
| 12 03c_make_batches | `uv run python src/03c_make_batches.py --course qst101b` | B = 10 files; C + I = 185 rows; last batch 5 | ceil(185/20) = 10 files; every batch has its input rows; snapshot PASS | ran |
| 13 labeller tests | none | — | `results/label_tests.md` absent → skipped; labeller never called for a test | skipped |
| 14 labeller | one call per `batch_*.csv` (10 calls) | 10 files: 9 × 20 rows + batch_010 5 rows = 185 | header exact on all 10; rows equal each batch's input rows; snapshot PASS | ran |
| 15 03_validate | `uv run python src/03_validate.py --course qst101b` | 185 rows in labels.csv; 10 label files; validation_report.csv 106 rows | 0 hard problems, 0 soft problems; snapshot PASS | ran |
| 16 07_agreement (first) | `uv run python src/07_agreement.py --course qst101b --if-available` | — | `SKIP: hand labels not complete`; nothing written; snapshot PASS | ran |
| 17 03g_shortlist | `uv run python src/03g_shortlist.py --course qst101b` | 720 shortlist rows (48 × 15); E = 5 exam batches, 4 × 150 + 120 rows | ceil(48/10) = 5 files; every file has 15 cards per item; snapshot PASS | ran |
| 18 03h_sample_coverage | — | — | hand labels: no | skipped |
| 19 hand coverage check | — | — | hand labels: no | skipped |
| 20 examiner tests | none | — | `results/examiner_tests.md` absent → skipped; examiner never called for a test | skipped |
| 21 examiner | one call per `ebatch_*.csv` (5 calls) | 5 files: 10 + 10 + 10 + 10 + 8 = 48 items | header exact on all 5; one row per distinct input `item_id`; snapshot PASS | ran |
| 22 03i_validate_coverage | `uv run python src/03i_validate_coverage.py --course qst101b` | 48 rows in coverage.csv; 5 coverage files; coverage_validation.csv 105 rows | 0 hard problems, 0 soft problems; levels all 33 full / 6 partial / 9 none; snapshot PASS | ran |
| 23 07_agreement (second) | `uv run python src/07_agreement.py --course qst101b --if-available` | — | `SKIP: hand labels not complete`; nothing written; snapshot PASS | ran |
| 24 07b_coverage_agreement | `uv run python src/07b_coverage_agreement.py --course qst101b --if-available` | — | `SKIP: hand coverage judgements not found`; nothing written; snapshot PASS | ran |
| 25 04_target_mix | `uv run python src/04_target_mix.py --course qst101b` | 36 rows = 3 rounds × 12 (8 cells + 4 types) | 48 items joined, 0 dropped; self-test 11 checks; shares sum to 1 per round; snapshot PASS | ran |
| 26 05_decks | `uv run python src/05_decks.py --course qst101b` | 3 deck files, 137 cards × 106 columns each (6 + 100 placebo) | 104 decks per round; every deck totals 274 = 2 × 137; self-test 23 checks; snapshot PASS | ran |
| 27 06_score | `uv run python src/06_score.py --course qst101b` | 7488 deck-scores = scores.csv 7488 × 14; decisions.md 83 lines | printed product 3 × 2 × 4 × 3 × 104 = 7488 rows; self-test 14 checks; verdicts R1 not met, R2 met, R2.b not met; snapshot PASS | ran |
| 28 08_recompute | `uv run python src/08_recompute.py --course qst101b` | headline_check.csv, 3 rounds | `08 RESULT: PASS - 06 reproduced`; every delta matches 06 within 0.0002 pp; snapshot PASS | ran |
| 29 10_value_summary | `uv run python src/10_value_summary.py --course qst101b` | 20 rows = K × 4, K = 5 (3 types + 2 difficulties); value_summary.md | all 4 scopes (all, 2023, 2024, 2025) carry the same 5 rows; snapshot PASS | ran |
| 30 11_figures | `uv run python src/11_figures.py --course qst101b` | 4 PNG files: fig1…fig4 | all four written to results/; snapshot PASS | ran |

## Choices plan.md does not fix

1. Stage 0 (restart): a new attempt's `progress.md` starts empty, so I re-ran stages 1–3
   (`01_convert`, `01b_lectures`, `02_split_items`) from raw instead of treating
   attempt_1's completed rows as done. The skill fixes the stage order but not what a
   restart re-runs.
2. Stage 7: the card writer was called again for all five lectures because
   `derived/cards/` was empty. attempt_1's five card files and `card_counts.csv` stayed
   untouched in `runs/full/attempt_1/cards_v2.2_invalid/`; none of them was edited,
   re-quoted or reused.
3. Stage 29: `K` was read as 3 types + 2 difficulties = 5 ("at most 4 + 2"), which gives
   20 rows over 4 scopes; the other reading (5 occurring type/difficulty cells) would
   give 16.
4. Stages 26–30 bookkeeping: the stage 30 snapshot was written twice (once in a combined
   command before the figures call, once after it) so that the four PNGs sit inside the
   compared state; the second `PASS` is the one recorded in row 30.
5. Hand labels: the `no` answered at setup in attempt_1 was carried over, not asked again
   (the skill's restart shortcut), so no sample was drawn and R3 and R4 are not judged.

## Final

- Course: `qst101b`, existing course (`/run-pipeline full qst101b`); setup done in
  `attempt_1`, `course.json` unchanged.
- Attempt folder: `courses/qst101b/runs/full/attempt_2`.
- Setup choices: 5 slide decks (L01–L05); exams 2023, 2024, 2025, each question +
  solutions; part labels `(a)`; point tags `(N points)`; text answers with marker
  `Answer:`; stated total `Total: N points`; hand labels: no.
- Stages: found: none (no agent output existed at any call; the second pass had no
  lecture to run). Ran: 1, 2, 3, 7, 9, 12, 14, 15, 16, 17, 21, 22, 23, 24, 25, 26, 27,
  28, 29, 30. Skipped: 4, 5, 6, 8, 10, 11, 13, 18, 19, 20.
- 08 said `PASS`.
- R1: not met (mean held-out Δ -10.046 pp; positive in 0 of 3 rounds). R2: met (same
  sign in 3 of 3 memory settings; the shared sign is negative). R2.b: not met (the
  weighted deck beat 53 of 100 random decks).
- R3 and R4: not judged.
- The four figures: `fig1_delta_by_round.png`, `fig2_placebo_means.png`,
  `fig3_cards_vs_exam_types.png`, `fig4_score_and_ceiling.png`, all four written.
- model labels not checked against a human
- skill tests (L1-L4, E1-E3) not run on this course

## For the student

**Where your files are** (all under `courses/qst101b/`):

- **Flashcards:** `derived/cards.csv`, one row per card (`card_id`, `lecture`, `slides`,
  `front`, `back`); 137 cards in total. The same cards, one file per lecture, are in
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
- **What this run did, stage by stage:** `runs/full/attempt_2/progress.md`.

**What the results mean:**

- R1 not met: "Spending more study on the kinds of questions past exams asked did **not**
  give a higher expected score on an unseen exam than spreading study evenly over all
  cards (mean difference: -10.046 percentage points; higher in 0 of 3 exams)."
- R2.b not met: "The past-exam deck did no better than most decks with random weights
  (it beat 53 of 100)."
- R2 met: "The direction of this result is the same whether students are assumed to learn
  fast, at a medium pace or slowly."
- R3 not judged: "The agents' labels were not checked against a person."
- R4 not judged: "The coverage judgements were not checked against a person."
- Always: "These are expected scores from a simple memory model, not results from real
  students."
