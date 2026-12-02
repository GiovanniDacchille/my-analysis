# Flashcards from lecture slides, weighted by past exams

Individual AI project, 20595 Business Analytics (Bocconi, MSc DSBA).

**Question.** If you make flashcards from a course's slides, does it help to study more copies of the kinds of cards that past exams asked about most? I tested this on UC Berkeley Data 100 (25 Fall 2025 lecture decks, 6 past finals with solutions): agents wrote 779 cards from the slides, labelled every card and every exam question by type and difficulty, and judged which cards cover which exam question. A deck weighted by the past exams' mix was then scored against an unweighted deck on an exam it never saw, six times, each exam held out once.

**Answer.** No, not here. The weighted deck scored 6.1 percentage points lower on average and lower in all 6 rounds; it beat only 68 of 100 random reweightings, and all 100 random decks also lost to the unweighted one on average over the 6 rounds (`courses/data100/results/decisions.md`, made by `src/06_score.py`; recomputed by independent code in `src/08_recompute.py`, `courses/data100/results/headline_check.csv`). Two things limit what this means: the model's card labels agree badly with mine (type kappa 0.30, difficulty 0.00 on 80 random cards, `courses/data100/results/agreement.csv`), so the weighting moved copies to the wrong cards; and the slides can reach only 34-45% of any exam's points at all (`courses/data100/results/fig4_score_and_ceiling.png`).

## Where things are

| | |
|---|---|
| `plan.md` | question, theory, tests and decision rules, all written before the runs they judge; model and version per stage |
| `mistakes.md` | every place the agents (or I, or the assistant that helped me) went wrong: what, type, how it was found, what changed |
| `logs/agent_choices.md` | per stage: what I decided, the results, what they mean |
| `logs/sessions/` | all 305 OpenCode sessions (prompts, outputs, tool calls, model, version), with `index.csv` |
| `RUN.md` | how to rerun everything, and what to change for another course |
| `AGENTS.md`, `.opencode/` | the standing rules, the five agents (card-writer, labeller, examiner, runner, coordinator), their skills and commands |
| `codebook.md`, `coverage.md` | the label definitions and the coverage rules the agents follow |
| `courses/data100/README.md` | the dataset: sources, hashes, every column |
| `src/` | the scripts, numbered in the order they run |
| `courses/data100/results/` | every table and figure, each made by one script |
| `courses/data100/runs/run2/` | run 2: the coordinator running the pipeline alone (log in `progress.md`) |

## Main results (each from a file in `courses/data100/results/`)

| Check | Result | File |
|---|---|---|
| R1: weighted beats unweighted on held-out exams | not met: mean -6.06 pp, 0 of 6 rounds positive | `courses/data100/results/decisions.md` |
| R2.b: weighted beats 95 of 100 random decks | not met: 68 of 100 | `courses/data100/results/decisions.md`, `courses/data100/results/fig2_placebo_means.png` |
| R2: same sign under 3 memory settings | met, all three negative | `courses/data100/results/decisions.md` |
| R3: labeller vs my 200 hand labels | passed on the pool (type kappa 0.73, difficulty 0.68); on cards alone 0.30 / 0.00 | `courses/data100/results/agreement.csv` |
| R4: examiner vs my 30 coverage judgements | not passed: 20 of 30, kappa 0.48 | `courses/data100/results/coverage_agreement.md` |
| Headline recomputed without the agent's code | same numbers | `courses/data100/results/headline_check.csv` |
| Card quality, 30 random cards against their slide (my check) | 28 ok, 2 add something the slide does not say, 0 wrong | `courses/data100/results/card_check_sample.md` |
| Run 2 (coordinator alone) vs run 1 | scripts byte-identical; labels repeat (type, difficulty 100%), coverage level 70% | `courses/data100/runs/run2/run_comparison.md` |

## Models

DeepSeek V4.1 Flash Free for most scripts and the first tests; DeepSeek V4.1 Flash 1017 (temperature 0) for the card writer, labeller, examiner and coordinator, because the free daily cap could not cover about 1,100 labels.  OpenCode 2.2.5, then 2.4.2, then 2.4.3 (auto-update on 11/30); `logs/sessions/index.csv` has the model and version of every session.
