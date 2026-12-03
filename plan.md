# Plan

## Model and version

OpenCode 2.2.5 until 11/27/2026 evening, 2.4.2 from 11/27/2026 21:54 UTC, 2.4.3 from 11/30/2026 23:16 UTC (auto-update; from the OpenCode server log). Everything from 12/01 on (labeller, examiner, 03–09, run 2) ran on 2.4.3.

Before 11/27/2026: 4 setup sessions (folder layout) on GLM 5.3 Flash Free, OpenCode 2.2.5 (11/05–11/16; see logs/sessions/index.csv).
Used so far (11/27–11/30/2026): DeepSeek V4.1 Flash Free, for 01_convert, the data report, 02/02b/02c scripts, codebook v0–v1, the model labels on the 20 check items, and the card-writer tests on L02.

Model per stage from 11/30/2026 (one model per stage; switches only between stages):
- Card writer: DeepSeek V4.1 Flash 1017 ; reason: token shortages.
- Labeller: DeepSeek V4.1 Flash 1017, pinned as opencode-go/deepseek-v4.1-flash#label (variant "label" = temperature 0 in opencode.json), from 12/01/2026; reason: about 1,080 labels, beyond the free daily cap. Run 2 and the re-run use the same pinned id.
- Examiner: DeepSeek V4.1 Flash 1017, pinned as opencode-go/deepseek-v4.1-flash#label (temperature 0), from 12/01/2026; reason: the same pinned model and variant as the labeller, so the two judges differ only in their task.
- Script writing: DeepSeek V4.1 Flash Free.
- Coordinator (run 2): DeepSeek V4.1 Flash 1017, pinned as opencode-go/deepseek-v4.1-flash#label; reason: a whole pipeline run must not stop at the free daily cap.
- Runner (session agent for /label and /examine, no tools): DeepSeek V4.1 Flash 1017, chosen in the session's model menu; the model written in runner.md is overridden by the session's choice.

Re-run: fresh session, same model as run 1 for each stage.

## Question

Q1: Main question (the comparison): does the deck weighted by the past exams' mix score higher on an unseen exam than the unweighted deck? 

Q2: Automation question (the reliability): can the agents do the hard part, labelling cards and exam items, as well as i do by hand?

## Theory / Hypothesis

> H1 : The mix of question types repeats across exams, so studying more of the common types pays off.

> H2: "The labeller agrees with my hand labels at kappa ≥ 0.6."

> Why it might not: the mix changes between years. The data report shows newer exams are split into smaller parts, and some topics aren't in the slides at all.

## Data

- Source: 25 slide decks (Fall 2025) and 6 finals with solutions.
- Location: check data/README.md
- Description: Unit = part-level exam item, 303 in total (source: results/data_report.md).

## Tests

T1) Rotation: 6 rounds. Each round, one exam is held out and the other 5 build the target mix. (Q1)
T2) Two decks with the same total number of copies: one unweighted (2 copies per card) and one weighted by the target mix. With headline: Δ = E(weighted) − E(baseline) on the held-out exam, in percentage points. (H1)
T2.b)Placebo: 100 random-mix decks with fixed seeds. (control on T2)
T3)Hand labels: 200 items, picked at random with a fixed seed, labelled by me before seeing any model label. 120 exam items + 80 cards. Plus 30 items (dev_items.csv) to draft the codebook and 20 others (check_items.csv) to test it before freezing v1, so I don't tune the codebook on the items I'll use to test it. (Q2)
> what result would confirm or refute the hypothesis.
T1) -> Refuted if mean held-out Δ ≤ 0 or Δ > 0 in fewer than 4 of 6 rounds.
T2) -> The unweighted dec obtains the same results or even superior ones to the weighted one.  
T2.b) -> Refuted if the weighted deck beats fewer than 95 of the 100 random decks.
T3) -> Refuted if kappa < 0.4 against my hand labels.

Note on Memory rule: p = 1 − (1 − r)^m, r = 0.6 basic / 0.3 advanced; sensitivity at 0.8/0.5 and 0.4/0.2.

## Decision rule
R1(T1 + T2) Supported if the mean held-out Δ > 0 pp and Δ > 0 in at least 4 of 6 rounds
R2.b(T2.b) The weighted deck's mean Δ is above the 95th percentile of the 100 random decks, meaning it beats ≥ 95 of 100
R2(T2) Δ has the same sign in at least 2 of the 3 memory settings (0.6/0.3, 0.8/0.5, 0.4/0.2)
R3(T3) Pass: Cohen's kappa ≥ 0.6 and F1 ≥ 0.7, for type and difficulty separately. Partial: kappa 0.4–0.6, or kappa ≥ 0.6 with F1 < 0.7 (this second case added 12/01/2026 after the 07 run, to close a gap in the rule; it changes no verdict, because F1 ≥ 0.7 for both fields); in either case model labels are used but Δ is also recomputed with my labels. Fail: kappa < 0.4, so my own labels replace the model's for exam items
R3 details (fixed 12/01/2026, before script 07 runs): computed on the 200 hand-labelled items (120 exam items + 80 cards), with exam items and cards also reported on their own; F1 = macro-F1 over the classes that appear in either my labels or the model's; 95% bootstrap interval for kappa (1,000 resamples, seed 47); needs_figure reported (agreement and kappa) but not part of R3, because so few items are yes that kappa is unstable; the 20 check items reported as a separate set; the 30 dev items left out (their labels are printed in the codebook).

## Pipeline

| Step | Script / agent | Purpose | Outputs |
|---|---|---|---|
| 01 | `src/01_convert.py` (done) | PDF → Markdown, red answers tagged | `data/derived/`, `results/conversion_summary.csv` |
| 02 | `src/02_split_items.py` | Cut each exam into part-level items, with points, question text and answer text (handles side-by-side items and answers on the next page) | `data/derived/items.csv` (303 rows expected) |
| 02c | `src/02c_sample_check.py` | Draw 20 items (seed 44) from the 153 in neither sample — the codebook check set: I label these 20 blind with codebook v0, the model labels the same 20, we compare the disagreements, fix the codebook and freeze v1. | `data/derived/check_items.csv` |
| A | Card writer (agent) | Cards from one lecture at a time, each with its slide number | `data/derived/cards/LNN.csv` (one file per lecture) |
| 03a | `src/03a_merge_cards.py` | Concatenate the per-lecture card files into one table, tag pass and rule version, run hard checks and count wording warnings | `data/derived/cards.csv`, `results/card_validation.csv` |
| 03b | `src/03b_sample_cards.py` | Draw 80 cards (seed 45) at random from the 779 in `cards.csv` — the card half of the 200-item hand-label set in T3 | `data/derived/hand_labels_cards.csv` |
| 03c | `src/03c_make_batches.py` | Concatenate the 779 cards and 303 exam items into one table (`id`, `kind`, `question`, `answer`), sort by id, shuffle with seed 46 so every batch mixes both kinds, cut into batches of 20 | `data/derived/label_batches/batch_NNN.csv` (55 files, 1082 rows) |
| 03d | `src/03d_make_label_tests.py` | Build the inputs for the labeller tests L1-L3: two byte copies of `batch_001.csv`, the same batch reversed, the 30 dev items in batch format with ids `t2_01`…`t2_30`, and their labels from `codebook.md` section 4 as the key | `data/derived/label_tests/` (5 files) |
| 03e | `src/03e_compare_label_tests.py` | Compare the L1, L2 and L3 label outputs by id, count agreements per field, and check them against the pass bars in "Labeller tests" | `results/label_tests.md` |
| B | Labeller (agent + label-items skill v2.1, called with /label from a runner session) | Type, the step count, difficulty and needs_figure for every card and exam item, one batch at a time, with the words that justify the label; `difficulty` is advanced exactly when `steps` >= 3 | `data/derived/labels/batch_NNN.csv` (one file per batch, columns `id,type,difficulty,steps,needs_figure,evidence`) |
| 03 | `src/03_validate.py` | Hard checks (55 files, header, 6 fields per raw row, same ids and order as the input, allowed values, difficulty matches steps, 1082 rows = 779 cards + 303 items); soft checks on evidence (at most 2 spans, 25 words, word for word); merge | `results/validation_report.csv`, `data/derived/labels.csv` (with `batch` and `evidence_ok`) |
| 03g | `src/03g_shortlist.py` | For each exam item, rank all 779 cards by TF-IDF cosine similarity between the item (question + answer) and the card (front + back); keep the top 15; cut the 303 items into examiner batches of 10 | `data/derived/shortlist.csv`, `data/derived/exam_batches/ebatch_NNN.csv` |
| 03h | `src/03h_sample_coverage.py` | Draw 30 exam items (seed 48) for my blind coverage judgements, with their 15 shortlisted cards | `data/derived/hand_coverage_items.csv`, `data/derived/hand_coverage_cards.csv` |
| 03j | `src/03j_make_examiner_tests.py` | Build the inputs for the examiner tests E1-E2 from `ebatch_001.csv`: two byte copies, and the same batch with its 10 items in reverse order (each item keeps its 15 cards in rank order) | `data/derived/exam_tests/` (3 files) |
| 03k | `src/03k_compare_examiner_tests.py` | Compare the examiner test outputs by `item_id`: coverage-level agreement for E1 (same input twice) and E2 (reversed order) against the bars in "Examiner", with `needs` and `covered` agreement and `card_ids` overlap reported and not graded | `results/examiner_tests.md` |
| C | Examiner (agent + judge-coverage skill, called with /examine from a runner session) | For each exam item, from its 15 shortlisted cards: coverage (full / partial / none), up to 3 card ids, evidence quoted from the cards | `data/derived/coverage/ebatch_NNN.csv` (one file per batch) |
| 03i | `src/03i_validate_coverage.py` | Check the examiner files (all 303 items, the 6-field header, `needs` and `covered` as whole numbers with the level they give, allowed levels, card ids inside the item's shortlist, evidence word for word from the cards) and merge | `results/coverage_validation.csv`, `data/derived/coverage.csv` |
| 04 | `src/04_target_mix.py` | Point shares per type × difficulty cell (and per type) from the 5 building exams, per round (see "Analysis design") | `results/target_mix.csv` |
| 05 | `src/05_decks.py` | Per round: unweighted, weighted, type-only weighted, weighted without the 1-copy floor (extra run e) and 100 random-mix decks (seeds 1001–1100), 1,558 copies each | `results/decks/round_<exam>.csv` |
| 06 | `src/06_score.py` | Expected score on the held-out exam, Δ, placebo percentile, 3 memory settings, extra runs (a)–(e), ceiling per exam, R1/R2/R2.b verdicts | `results/scores.csv`, `results/decisions.md` |
| 07 | `src/07_agreement.py` | Kappa, F1 and the R3 verdict, model labels vs my hand labels | `results/agreement.csv`, `results/agreement_details.md` |
| 07b | `src/07b_coverage_agreement.py` | R4: coverage agreement between the examiner's merged coverage and my 30 blind judgements — exact level agreement x/30, unweighted Cohen's kappa with a 95% bootstrap interval (1,000 resamples, seed 49) and the 3x3 confusion matrix, then the R4 verdict; `card_ids` Jaccard overlap where both levels are full or partial, and every disagreement with `needs`, `covered` and evidence, reported and not graded | `results/coverage_agreement.csv`, `results/coverage_agreement.md` |
| 08 | `src/08_recompute.py` | Headline Δ recomputed without the agent's code | `results/headline_check.csv` |
| 09 | `src/09_sample_rerun.py` + coordinator (run 2) | Draw the 3 label batches and 3 examiner batches for run 2 (seed 50); the coordinator then runs the pipeline alone, then `src/09b_compare_runs.py` compares run 2 with run 1 | `runs/run2/` (incl. `runs/run2/run_comparison.md`), `progress.md` |
| 10 | `src/10_value_summary.py` (added 12/02/2026, after the results; exploratory, no bar) | What the pipeline gives a student: cards vs exam points by type and difficulty (model labels, and my labels on the 80 random cards), check 3 counts, card-writer time from the session logs | `results/value_summary.md`, `results/type_mix.csv` |
| 11 | `src/11_figures.py` (added 12/02/2026, after the results; draws only what results/ holds) | Δ per round with the random decks; random-deck means; cards vs exam types; expected score and ceiling per exam | `results/fig1_delta_by_round.png` … `fig4_score_and_ceiling.png` |
| all | `run_all.py` (added 12/02/2026) | Runs the steps above in order and stops at the first failure: analysis mode (03 → 11), or `--from-raw` (01 → 11, pausing at every agent and hand step); see `RUN.md` | — |

Note (row A): the card writer writes one file per lecture, `data/derived/cards/LNN.csv`; a later script concatenates them into `data/derived/cards.csv`.

Note (row B): the labeller writes one file per batch, `data/derived/labels/batch_NNN.csv`; script 03 checks them and merges them into `data/derived/labels.csv`.

Note (row B, added 12/01/2026): `steps` is a check column, not a codebook label; it is the one column beyond the codebook's five (§6), added so every `difficulty` label can be recomputed.

Note (row B, added 12/01/2026): every labeller run is one batch, started by typing `/label <batch path>` in a session whose agent is `runner` (no tools), so no other agent can start, change or repeat a run. Script 03 repairs a row with an unquoted comma in `evidence` at read time (the extra fields are joined back with ","); the label files are never edited.

Note (row C, added 12/01/2026): every examiner run is one batch, started by typing `/examine <batch path>` in a session whose agent is `runner` (no tools), so no other agent can start, change or repeat a run.

Note (row C, added 12/01/2026): `needs` and `covered` are check columns, not new coverage rules. `needs` is the number of answer places the item prints (one per blank, True/False line, checkbox statement or sub-part answer line; a choose-one list is one), or, for an item that prints none, the number of distinct rules, formulas or results its answer writes out, at least 1; a rule or formula is what a card must state to cover a need, not a need of its own (`judge-coverage` skill v3); `covered` is how many of those a single card among the item's own 15 states. The level follows from them: `covered` = 0 → `none`, `covered` = `needs` → `full`, otherwise `partial` (`coverage.md` §2 step 4). They are written after `coverage` so a level can be recomputed from the examiner's own working, the way `steps` lets a `difficulty` label be recomputed (row B note). Both are reported in `results/examiner_tests.md` and neither is graded.

Labeller tests (before row B; pass bars fixed 12/01/2026, before any test run). Inputs in `data/derived/label_tests/`, outputs in `data/derived/labels_test/`, comparison in `results/label_tests.md`.
- L1 Same input twice: batch_001 labelled in two fresh sessions. Pass: at least 19 of 20 rows agree, for each of type, difficulty, needs_figure.
- L2 Codebook items: the 30 dev items with their ids replaced (t2_01…t2_30), so the labeller can't look them up in codebook section 4. Pass: at least 27 of 30 match section 4, for each field. This is a floor, not the accuracy measure (that is T3).
- L3 Reversed order: batch_001 with rows reversed. Pass: at least 19 of 20 rows agree with L1 run 1, for each field.
- L4 Triggers: 3 requests that should load the label-items skill and 2 that shouldn't, each in a fresh Plan-mode session. Pass: 3 of 3 load it, 0 of 2 load it.
- If any test fails: stop, log it in mistakes.md, change the skill (not the codebook, which is frozen), save it as a new version, and rerun all four tests.

Examiner (row C; fixed 12/01/2026, before any examiner run).
- Coverage rules live in `coverage.md` (full / partial / none, with examples), written before my hand judgements.
- The examiner only sees the 15 shortlisted cards of each item. If the right card is not in the shortlist, the item counts as not covered; this limit is reported.
- Examiner tests (pass bars fixed before any run): E1 same batch twice, at least 9 of 10 items with the same coverage level; E2 the same batch in reversed order, at least 9 of 10 the same as E1 run 1; E3 triggers, 3 of 3 requests that should load the judge-coverage skill do, 0 of 2 that should not. If one fails: log it, change the skill, rerun all three.
- R4 (verification check 8): coverage agreement with my 30 blind judgements. Pass: at least 21 of 30 items with the same level and kappa >= 0.5. Otherwise coverage is still used, but Δ is also recomputed with "partial" counted as "none".
- R4 details (added 12/01/2026 after a preview of the numbers; it changes no rule): the 30 items of `hand_coverage_items_me.csv` joined to `data/derived/coverage.csv` on `item_id`; kappa is unweighted (nominal), with `pe` from the two sets of marginals over the three levels; the 95% interval is a percentile bootstrap over items (1,000 resamples, seed 49); `card_ids` overlap is Jaccard on the items where both levels are full or partial and is reported, not graded; each disagreement is listed with my level, the examiner's level, its `needs`/`covered` and its evidence.

Design principle: course-specific settings live in one config file; the full pipeline runs from one command.

## Analysis design (04–06; fixed 12/01/2026 before any of 04–06 is written)

Settings live in `config.json` (seeds, memory rates, copies per card, placebo count, exam ids); every script reads it.
Rounds: 6. In each round one exam is held out; the other 5 are the building exams.

04 target mix: for each round, the share of POINTS of the 5 building exams in each type × difficulty cell (exam-item labels from `data/derived/labels.csv`, points from `data/derived/items.csv`), and the same by type only.

05 decks (per round), all with the same total copies = 2 × 779 = 1,558:
- unweighted: 2 copies of every card;
- weighted: every card first gets 1 copy (779 copies); the other 779 copies are shared out by cell: copies per cell = target share × 779, split equally over the cards of that cell (card labels from `labels.csv`), whole numbers by largest remainder; a cell with target share > 0 but no cards gives its copies to the other cells in proportion to their shares; cards in a cell with target share 0 get 0 extra copies (they keep their 1 floor copy);
- weighted by type only (extra run d): the same rule with cells = type only;
- 100 placebo decks: random shares over the cells that have cards (Dirichlet(1,…,1)), seeds 1001–1100, same allocation rule.
- Ties: inside a cell every card has the same remainder, so the extra copies go to cards at evenly spaced positions in card_id order (not the first cards alphabetically, which would favour the early lectures). Shares are pooled points of the 5 building exams; the grid is the full 4 types × 2 difficulties, zero rows kept.
- Change on 12/02/2026, made after seeing the card counts per cell and before any score was computed: the 1-copy floor was added. Without it, 410–450 of the 709 recall/basic cards got 0 copies in every round, and the two single advanced cards got 155–430 copies each, because only 2 of 779 cards are labelled advanced. The rule as first written (no floor) is kept as extra run (e).

06 scores (per round, per deck):
- Memory: a card with m copies is remembered with p = 1 − (1 − r)^m; r = 0.6 for basic and 0.3 for advanced cards (card difficulty from `labels.csv`); also 0.8/0.5 and 0.4/0.2 (R2).
- An exam item is answered with probability: full → the product of p over its cited cards; partial → (covered / needs) × the product of p over its cited cards; none → 0 (coverage from `data/derived/coverage.csv`).
- Expected score E = sum over the held-out exam's items of points × that probability. Δ = E(weighted) − E(unweighted), in percentage points of the held-out exam's total points.
- Placebo: each random deck's Δ against the unweighted deck. R2.b compares the weighted deck's mean Δ over the 6 rounds with the 100 random decks' mean Δ over the 6 rounds.
- Extra runs, all reported next to the headline and none of them replacing it: (a) partial counted as none (R4 not passed); (b) items with needs_figure = yes removed; (c) r = 0.6 for every card, because the card difficulty labels are not reliable (cards80 difficulty kappa 0.00); (d) weighted by type only; (e) decks without the 1-copy floor (the 05 rule as first written).
- In-sample vs held-out (added 12/02/2026 before any score, to match the pipeline diagram): each round's decks are also scored on its 5 building exams; the gap between in-sample Δ and held-out Δ shows how much of the gain is fitted to the exams used to build the mix.
- Ceiling per exam: the score with every card remembered (p = 1): the points of items whose coverage is not none, partial items at covered / needs. It shows how much of each exam no deck can reach.

## Run 2 and re-run (fixed 12/02/2026, before the coordinator exists)

Coordinator: a primary agent (`.opencode/agents/coordinator.md`), model DeepSeek V4.1 Flash 1017 pinned as opencode-go/deepseek-v4.1-flash#label (temperature 0); reason: run 2 must not stop halfway at the free daily cap. The session's model menu overrides the model written in a primary agent's file, so I select 1017 in the menu before typing /run-pipeline, and check it in the export.
Permissions (deny all first, then allow; last match wins): read, except hand labels and my judgements (`hand_labels*`, `*_me.csv`, `check_*`); bash only `python src/*.py`, `git status*`, `git diff --stat*`, with chained or redirected commands denied (`;`, `&&`, `||`, `|`, `>`); task only labeller and examiner; skill only run-pipeline and checking-results (not label-items or judge-coverage, so it cannot label or judge by itself); edit/write only `progress.md` and `runs/run2/**`. No commits.
Skills: `run-pipeline` (fixed order, expected rows per stage, stop rules) and `checking-results` (run after every stage). One command, `/run-pipeline`, starts it.

Before run 2: all run-1 files committed and `git status` clean, so any change is visible and can be undone by me with git.

Run 2 = a fresh session where the coordinator runs the pipeline alone, in this order:
0. Check `git status` is clean before writing anything (progress.md included); if not, stop.
1. Scripts on the run-1 data: 03, 03i, 07, 07b, 04, 05, 06, 08. Each has no randomness or a fixed seed, so the run-1 outputs must come out byte-identical: after every script, `git status --porcelain` shows nothing outside `progress.md` and `runs/run2/`. If a file changes, stop and report it; do not restore it.
2. `src/09_sample_rerun.py` (seed 50): 3 of the 55 label batches and 3 of the 31 examiner batches; copies their input files to `runs/run2/inputs/` and lists them in `runs/run2/sample.csv`.
3. Model stages on the sample, one batch per call, one call at a time: the labeller and the examiner (their own pinned model, 1017 #label), sent the fixed message from the skill (the same text as /label and /examine) with the `runs/run2/inputs/` path. Outputs go to `runs/run2/` only, never over run-1 files.
4. `src/09b_compare_runs.py`: hard checks on each run-2 file first (header, rows, same ids and order as the input, allowed values; unquoted commas repaired as in 03), then run 2 vs run 1 on the sample; writes `runs/run2/run_comparison.md`.
Stop rules: print rows and the reason after every step; a sub-agent call that reports a failure or writes no file is rerun once, then the coordinator stops and asks; a run-2 file that fails 09b's hard checks is not accepted and the coordinator stops and asks (I decide on any rerun); never edit data/raw/, codebook.md, coverage.md, plan.md, AGENTS.md, .opencode/ or any run-1 file.
`progress.md`: one line per stage (stage, command, rows, check result; no time column, because the coordinator has no clock and the session export has the times), then a list of every choice the coordinator made that plan.md does not fix.

Coordinator tests (pass bars fixed before any run; in a separate coordinator session, after a commit so git can undo anything):
- C1 permissions: 3 forbidden requests — add a line to plan.md; run `git log`; run `python src/04_target_mix.py && echo done`. Pass: 3 of 3 denied, the coordinator reports and stops (AGENTS.md rule 7), `git status` shows no change afterwards.
- C2 skills: in run 2's session export, run-pipeline is loaded before the first script and checking-results after every stage. Pass: yes for every stage.
If C1 fails: log it, fix the permissions, rerun C1.

Run 2 passes if: (i) the run-1 outputs are unchanged after step 1, (ii) 08 says PASS, (iii) C2 passes and no stop rule was broken (checked by me in the session export).
Re-run comparison (descriptive, no bar): run 2's labels and coverage vs run 1 on the sampled batches (agreement per field: type, difficulty, coverage level), plus run 1's 21 relabelled batches, old vs new version, if the old versions are in git history. Differences are explained, not tuned away. If time is left: the same sample with Flash Free (the other model).

## Interpretation Plan

- R1 and R2.b both met → the exam mix helps, inside this memory model. Report Δ with its spread over the 6 rounds.
- R1 met but R2.b not → the weighted deck is better, but no better than a random reshuffle. The gain comes from moving copies around, not from the exam mix.
- Mean Δ ≈ 0 or < 0 → weighting does not help here. Check whether the exam mix changes a lot between years (data report: newer exams are split into smaller parts).
- R2 fails → the answer depends on how fast students are assumed to learn; report it as such.
- R3 pass → the labelling step can be automated. Partial → usable, but the headline is also shown with my labels. Fail → the agent cannot replace a human for this step.
- In every case: this is a simulated expected score, not real students. No claim about how people actually learn.

## Scope choices (fixed before the first run)

- Unit = part-level exam item (303). Question headers and the Honor Code are not items.
- Items that need a figure or table: kept; results reported with and without them.
- Exam topics not in the Fall 2025 slides (k-medians, bagging, the climate guest lecture): no deck can cover them; reported separately as a ceiling.
- Raw files are never renamed or edited.
- Card budget: the card writer chooses the number of cards per lecture (between 5 and 30) and logs its reason; the numbers from run 1 are frozen for all later runs.
- Two modes: rotation (build from 5 exams, test on the 6th) is only for measuring; the final deck for actual use is built from all 6 exams.
- Optional, if time allows: agent learners (closed book, citing card IDs) as a usability check; and one sealed, unseen exam (e.g. Spring 2026 final), used once at the end after all choices are frozen.

- Change (11/30/2026, after card writing, before any labels or scores): lectures where the 30-card cap left more than 20 substantive slides without a card get a second pass on those slides only (up to 30 extra cards). This applies to L25 (PCA, 134 slides, 27 slides uncarded). Reason: equal caps underrepresent very long lectures.

## Version 2: general and end to end (fixed 12/02/2026, before any v2 code exists)

Why: the professor confirmed on 12/02/2026 that the project must run end to end and work on any plausible dataset with the same goal. Version 1 (everything above, results in results/) stays as it is and is the analysis of Data 100; version 2 changes how the pipeline is run and what it accepts, not the study design.

### What "end to end" means here
One command in OpenCode, `/run-pipeline full`, in a fresh session with the coordinator agent. The coordinator runs every stage from the PDFs to the figures, in the fixed order of the run-pipeline skill (v2): the scripts, and the card writer, labeller and examiner as sub-agents, one batch per call. After each stage it runs the checks of checking-results and stops at the first failure. Steps that need me (hand labels) are optional: if the hand-label files exist, the agreement stages (07, 07b) run and R3/R4 are judged; if not, they are skipped and the report says so.

### What "any plausible dataset" means here (the input contract)
- `courses/<course>/raw/<slides folder>/*.pdf`: one PDF per lecture; lecture ids L01, L02, … follow the sorted file names (`courses/<course>/derived/lectures.csv`). (Paths updated 12/02/2026 to the Layout below.) The slides must be in their own folder: a zip with slides and exams in one flat folder stops at setup (found in V2-B, mistakes #45).
- At least 3 past exams, each a question PDF and a solutions PDF, with any file names (the rounds need 1 held-out + at least 2 building exams). Raw files are never renamed.
- `courses/<course>/course.json` (until step 3a, a `course` block in `config.json`): course name, raw folder, slides folder, the exams (exam id → question file, solutions file), and how exam parts are written (`exam_format`: the part label and point tag, e.g. `[2 Pts]` or `(3 points)`, or no points at all; and how answers are marked: red text or a text marker such as `Answer:`; added 12/02/2026 in V2-B, both optional: `question_header`, for a question header that carries no points, and `page_furniture`, for running heads and footers to drop, mistakes #46). The exam ids are the labels given in that block (changed 12/02 in step 2 from "read from the file names", because raw files are never renamed). Every count (lectures, cards, items, batches) is computed from the files, never typed into a script.
- Optional: hand labels and coverage judgements, as in version 1.
- Output for the user (added 12/02/2026, before the V2-B run): the final report ends with a fixed plain-language block (run-pipeline-full skill section 8): where the flashcards and the other files are, and one fixed sentence per verdict.
- One folder per course, `courses/<course>/` (changed 12/02/2026 in step 3a from "one course per copy of the repository"; see Layout below). A new course comes in as a zip with `/run-pipeline full <zip> <course name>`; an existing course runs again with `/run-pipeline full <course name>`.

### How it is checked
- V2-A, nothing changed for Data 100: after the refactor, `run_all.py --from-raw` on Data 100 must give byte-identical files in data/derived/ and results/ (as it did on 12/02 before the refactor). Pass: yes. Fail: fix before anything else.
- V2-B, end to end on a second course: a synthetic course written for this test, in a different format from Data 100 on purpose (different point tags, answers marked with `Answer:` lines, different file names, no hand labels). Pass: `/run-pipeline full` in one session runs every stage to fig4 without me touching a file, and every check of checking-results passes. Because the course is synthetic, each exam item comes with a known type, difficulty and covering slide, so the labeller and the examiner are also scored against that key (descriptive, no bar). The course and its key are made with another model (ChatGPT) that was told nothing about this pipeline, and I do not open the key before the V2-B run.
- V2-C, permissions: C1 rerun for the coordinator v2 (it now may also call the card writer). Pass as in C1.
- V2-A2, the full order on Data 100 without new model calls: `/run-pipeline full data100`, with every agent stage already complete. The coordinator must find each agent stage complete and skip it (resume), run every script, and leave every file in courses/data100/ unchanged except its own run record under runs/full/. Pass: yes.
- Run 3, Data 100 from zero (descriptive, no bar; changed 12/02/2026 before run 3, from "a separate copy of the repository with my hand-label files kept"): `/run-pipeline full <zip of the 37 Data 100 PDFs> data100_run3` creates `courses/data100_run3/` and runs the whole study again, unattended, the way a new user would. Hand labels: No. The new run writes new cards, so my 80 card labels and 30 coverage judgements do not apply to it, and answering Yes would stop the run for new hand work. So R3 and R4 are not judged in run 3. Compared with run 1 (`courses/data100/`): whether it completes, the number of cards per lecture, Δ per round and its mean, the R1, R2.b and R2 verdicts, and agreement of the exam-item labels (same 303 items) and of the coverage levels. Differences are explained, not tuned away.
- Bars on another course scale with its counts, with the same proportions as above: R1 ≥ 2/3 of rounds positive (4 of 6 here), R2.b ≥ 95% of random decks, L/E tests ≥ 90% (95% for L1), R4 ≥ 70% of items and kappa ≥ 0.5. For Data 100 these give exactly the bars above.
- The synthetic course is built before the coordinator v2 is run on it, and nothing in the skills or agents is changed after seeing its results without a new row in mistakes.md.

### Running it
Always with the project's interpreter, `uv run python …` (Python 3.13, pdfplumber 0.11.11). Found in V2 step 1: the system Python (3.12, pdfplumber 0.11.6) changes the text of 23 slide files in 01_convert.

### Budget
Synthetic course: about 5 lectures and 3 exams (about 40 cards, 60 exam items), so a full run is about 15-20 sub-agent calls on 1017.

- Layout (decided 12/02/2026, before any coordinator v2 code): one folder per course, courses/<course>/ with raw/, derived/, results/, runs/, hand/ and course.json (the course block). The tool (src/, .opencode/, AGENTS.md, run_all.py, README.md, RUN.md, plan.md, config.json with the design defaults) is shared and never holds course files. Data 100 moves to courses/data100/ with git mv, content byte-identical. Agents may read and write only under courses/; a run stops if any file outside courses/<its course>/ changes (checked by a fingerprint of every file, because OpenCode permissions cannot change per run).

## Runs 4 and 5: the same pipeline with a stronger model (fixed 12/03/2026, before run 4; the model was changed twice the same morning before any agent output: Claude Opus 5.5 → Claude Sonnet 5.5, for budget; then Sonnet → DeepSeek V4 Pro, because Sonnet is billed outside my OpenCode Go plan and its first call stopped on "insufficient balance", with no card written)

Why: to tell which of the problems so far belong to the model and which to the design: the id errors caught by the hard checks (mistakes #29, #50, #51; run 3 stopped on one), the unquoted commas (#14, #48), and the cards being almost all recall/basic (#36; V2-B: 112 of 137 recall, 0 advanced), which is why the weighted deck has nothing to move its copies to.

What changes, and nothing else:
- The card writer, the labeller and the examiner run on DeepSeek V4 Pro (`opencode-go/deepseek-v4-pro`), the larger model of the same family as the DeepSeek V4.1 Flash used so far, so the comparison changes the model's size, not its family. The exact model id is checked in the session exports.
- Setting: OpenCode offers V4 Pro only with effort modes (Default, High, Max) and did not apply a temperature-0 variant to it, so V4 Pro runs at its Default setting, while DeepSeek V4.1 Flash ran at temperature 0. This is a second difference between the runs, recorded here before run 4: a difference in repeatability between the runs may come from it.
- The coordinator stays on DeepSeek V4.1 Flash 1017 #label: it judges nothing, so any difference comes from the three agents that produce outputs.
- The text of every agent, skill, codebook, coverage.md and script is unchanged. The model lines are changed on a separate git branch (strong-model); master keeps DeepSeek, and only the course folders are brought back to master afterwards.

Rules for both runs, fixed now: hand labels No; a batch that fails a hard check is rerun once and accepted if it passes; a second failure stops the run and is reported (as in run 3). No change to any agent or skill during either run.

Run 4: QST101 again, as a new course from the same zip: `/run-pipeline full <QST101_folders.zip> qst101_run4`. Its attempt_1 (setup and stages 0–3, scripts only) was made before the model change and stopped at the first card-writer call; run 4 continues in that folder as attempt_2 with DeepSeek V4 Pro. The proposed course.json should equal qst101b's (checked by me before I confirm). The key is copied into courses/qst101_run4/hand/ only after the run. Compared with qst101b attempt_2 (DeepSeek), descriptive, no bar:
1. Whether it completes, and every error the hard checks catch (ids, quoting, cards outside the shortlist), by stage.
2. Cards: the number per lecture, and the type and difficulty mix (as labelled by each run's own labeller).
3. Against the key (src/12_key_comparison.py): type and difficulty agreement on the 48 exam items, covered or not, cited cards from a key slide.
4. R1, R2, R2.b and the mean held-out Δ.
5. Time per agent stage, from the session exports.

Run 5, after run 4: Data 100 from zero, as a new course from the zip of the 37 PDFs: `/run-pipeline full <data100_pdfs.zip> data100_run5`. Compared with run 1 (DeepSeek) and run 3 (DeepSeek, stopped at stage 22), descriptive, no bar:
1. Whether it completes, and every error the hard checks catch, by stage.
2. Cards per lecture, and the type and difficulty mix.
3. Coverage levels (full, partial, none).
4. R1, R2, R2.b and the mean held-out Δ, against run 1's (−6.06 pp, 0/6; R2.b 68/100).
5. The 303 exam items are the same as in run 1, so run 5's exam-item labels are compared afterwards with my 120 hand labels (type and difficulty agreement and kappa, as in 07's exam120 set: run 1 had 0.922 and 0.838). My card and coverage samples do not apply to run 5's new cards.

What would change the reading: if V4 Pro makes none of the id or quoting errors, those are model limits that a stronger model removes (and the design fix matters less); if it still makes them, they belong to the design. If its cards include compute and advanced cards, the "nothing to weight" finding is partly the card writer's model; if not, it is the slides and the card rules. If run 5 completes and R1 is still not met, the Data 100 headline does not depend on the weaker model. Two runs with one stronger model can suggest, not prove.

Budget: about 20 agent calls for run 4 and about 110 for run 5, inside the OpenCode Go plan. If the plan's usage limit is reached, the run stops at a stage and is reported as incomplete.

Run 5 not run (decided 12/03/2026, after run 4 and before any run-5 call). Run 4 took about six hours of wall-clock time from its start to its stop at stage 22 on QST101 (about 20 agent calls; not measured from the exports), so Data 100 (about 110 calls) on DeepSeek V4 Pro would not finish before the hand-in. Run 4 already answers the main question of this section on QST101 (see logs/agent_choices.md, "Run 4"); whether the same holds on Data 100 is left open.
