# Flashcards from lecture slides, weighted by past exams

Individual AI project, 20595 Business Analytics (Bocconi, MSc DSBA).

## Start here

| Read | For |
|---|---|
| [`analysis.md`](analysis.md) | **The analysis**: hypotheses, design, statistical procedure, hand-made benchmarks, results and their interpretation; how the agents work; generalisation and next steps; all limitations (Appendix A) |
| [`reflection.md`](reflection.md) | **The reflection**: where the agents went wrong, how I found out, and what I would do differently |
| [`mistakes.md`](mistakes.md) | **Verification**: all 52 problems found, with who made each, its type, how it was found and what changed |
| [`logs/sessions/`](logs/sessions/) | **Verification**: the exported OpenCode sessions (prompts, tool calls, outputs, model and version), listed in `logs/sessions/index.csv` |
| git history (`.git/`) | **Verification**: when each file was committed and every change since. For example, `git log --stat -- plan.md courses/data100/results/decisions.md` lets you check that the decision rules were committed before the results they judge. The run-4 model settings are on the branch `strong-model`. Online: https://github.com/GiovanniDacchille/my-analysis_3264871 |

**Note on analysis vs reflection.** The line between the two is blurred in this project, because the agents' reliability is itself part of the results. Some parts of `analysis.md` might better suit the reflection: how far the agents' outputs can be trusted (section 1.9), why the pipeline is built the way it is (section 2.4) and what the larger model changed (section 3.1). I kept them in the analysis because the results depend on them, and `reflection.md` points back to `mistakes.md` for the details.

**Question.** If you make flashcards from a course's slides, does it help to study more copies of the kinds of cards that past exams asked about most? I tested this on UC Berkeley Data 100 (25 Fall 2025 lecture decks, 6 past finals with solutions): agents wrote 779 cards from the slides, labelled every card and every exam question by type and difficulty, and judged which cards cover which exam question. A deck weighted by the past exams' mix was then scored against an unweighted deck on an exam it never saw, six times, each exam held out once.

**Answer.** No, not here. The weighted deck scored 6.1 percentage points lower on average and lower in all 6 rounds; it beat only 68 of 100 random reweightings, and all 100 random decks also lost to the unweighted one on average over the 6 rounds (`courses/data100/results/decisions.md`, made by `src/06_score.py`; recomputed by independent code in `src/08_recompute.py`, `courses/data100/results/headline_check.csv`). Two things limit what this means: the model's card labels agree badly with mine (type kappa 0.30, difficulty 0.00 on 80 random cards, `courses/data100/results/agreement.csv`), so the weighting moved copies to the wrong cards; and the slides can reach only 34-45% of any exam's points at all (`courses/data100/results/fig4_score_and_ceiling.png`).

The same result came out on a second course, a synthetic statistics course (QST101) made with another model in a different format: the weighted deck lost in every round (−10.1 pp), and again with a larger model for the agents (−14.6 pp). On both courses the card writer makes almost only recall/basic cards, so the weighting has little to move its copies to.

**The tool.** Version 2 runs the whole study on a course with one command in OpenCode, from a zip of PDFs to the figures: `/run-pipeline full "<zip>" <course name>`. A coordinator agent asks a few setup questions, then runs the scripts and the three working agents (card writer, labeller, examiner), checks every stage and stops on the first problem. How to run it, and what to do when it stops: `RUN.md`.

## Where things are

| | |
|---|---|
| `RUN.md` | how to run it (one command, or script by script), what the input must look like, what to do when a run stops, the settings for a new course |
| `plan.md` | question, theory, tests and decision rules, all written before the runs they judge; version 2, runs 3–5; model and version per stage |
| `mistakes.md` | every place the agents (or I, or the assistant that helped me) went wrong: what, type, how it was found, what changed |
| `logs/agent_choices.md` | per stage and per run: what I decided, the results, what they mean |
| `logs/sessions/` | the OpenCode sessions (prompts, outputs, tool calls, model, version), with `index.csv` |
| `AGENTS.md`, `.opencode/` | the standing rules, the agents (card-writer, labeller, examiner, runner, coordinator), their skills and commands |
| `codebook.md`, `coverage.md` | the label definitions and the coverage rules the agents follow |
| `src/` | the scripts, numbered in the order they run |
| `courses/data100/` | the main study: `README.md` (sources, hashes, every column), `results/` (every table and figure), `runs/run2/` (run 2), `runs/full/` (the one command on the finished course) |
| `courses/qst101b/` | the second course, run end to end; `results/key_comparison.md` scores the agents against its answer key |
| `courses/data100_run3/` | run 3: Data 100 from zero with the one command; stopped at the coverage stage by a rule fixed in advance |
| `courses/qst101_run4/` | run 4: QST101 with a larger model for the agents (DeepSeek V4 Pro; the model lines are on the git branch `strong-model`) |

## The three taxonomies

The agents choose only from fixed lists of labels, each with a definition, so the same item gets the same label and the labels can be counted and checked against mine.

**1. Labels for cards and exam items** (`codebook.md`, frozen before any real labelling; used by the labeller)

| Field | Labels | Rule |
|---|---|---|
| type | `recall` | state or recognise a definition, property or fact |
| | `compute` | work out a number or a formula: numbers or symbols are visibly combined, or the answer is a number |
| | `code` | write or read program text |
| | `other/unclear` | cannot be placed without guessing (text missing or corrupted) |
| difficulty | `basic` / `advanced` | `advanced` exactly when answering takes 3 or more steps |
| needs_figure | `yes` / `no` | `yes` only if the answer cannot be produced from the text alone (it depends on a plot, diagram or table image) |

**2. Coverage levels** (`coverage.md`, written before my hand judgements; used by the examiner)

| Level | Definition |
|---|---|
| `full` | up to 3 cards together state everything the graded answer depends on: every blank, line or statement |
| `partial` | the cards cover some of what the answer needs, but not all |
| `none` | no card states anything the answer needs; shared words alone are not coverage |

**3. Error types in `mistakes.md`** (the course's five types, plus two I added when rows fitted none of them)

| Type | Meaning | Rows |
|---|---|---|
| Wrong method | a step done the wrong way: wrong rule, count, check or code | 28 |
| Design (added) | what we wrote could not work, while the agent did what it was told | 8 |
| Overclaiming | a report that says more than the files or evidence show | 6 |
| Data changed without telling you | a file or value changed with no notice | 5 |
| Process (added) | a workflow rule skipped, with no wrong data | 5 |
| Invented number | a number with no source in the files | 0 |
| Cannot be rerun | a result that cannot be reproduced | 0 |

## Main results (each from a file in `courses/*/results/`)

| Check | Result | File |
|---|---|---|
| R1: weighted beats unweighted on held-out exams | not met: mean -6.06 pp, 0 of 6 rounds positive | `courses/data100/results/decisions.md` |
| R2.b: weighted beats 95 of 100 random decks | not met: 68 of 100 | `courses/data100/results/decisions.md`, `fig2_placebo_means.png` |
| R2: same sign under 3 memory settings | met, all three negative | `courses/data100/results/decisions.md` |
| R3: labeller vs my 200 hand labels | passed on the pool (type kappa 0.73, difficulty 0.68); on cards alone 0.30 / 0.00 | `courses/data100/results/agreement.csv` |
| R4: examiner vs my 30 coverage judgements | not passed: 20 of 30, kappa 0.48 | `courses/data100/results/coverage_agreement.md` |
| Headline recomputed without the agent's code | same numbers | `courses/data100/results/headline_check.csv` |
| Card quality, 30 random cards against their slide (my check) | 28 ok, 2 add something the slide does not say, 0 wrong | `courses/data100/results/card_check_sample.md` |
| Run 2 (coordinator alone) vs run 1 | scripts byte-identical; labels repeat (type, difficulty 100%), coverage level 70% | `courses/data100/runs/run2/run_comparison.md` |
| One command on the finished Data 100 (V2-A2) | every agent stage found, every script rerun, same verdicts, nothing else changed | `courses/data100/runs/full/attempt_2/progress.md` |
| Second course, end to end (V2-B) | completed unattended on the fourth try, after three fixes the test itself found; R1 not met (−10.05 pp, 0/3) | `courses/qst101b/results/decisions.md` |
| Second course vs its answer key | exam-item type kappa 0.87, difficulty 0.67; covered or not 45/48 | `courses/qst101b/results/key_comparison.md` |
| Run 3: Data 100 from zero | stopped at stage 22: one examiner error repeated on rerun; every id error was caught by a hard check | `courses/data100_run3/runs/full/` |
| Run 4: larger model on QST101 | same verdicts (R1 −14.61 pp, 0/3) and the same disagreements with the key, item by item | `courses/qst101_run4/results/` |

## Models

DeepSeek V4.1 Flash Free for most scripts and the first tests; DeepSeek V4.1 Flash 1017 (temperature 0) for the card writer, labeller, examiner and coordinator, because the free daily cap could not cover about 1,100 labels. Run 4 used DeepSeek V4 Pro (Default setting) for the card writer, labeller and examiner. OpenCode 2.2.5, then 2.4.2, then 2.4.3 (auto-update on 11/30); `logs/sessions/index.csv` has the model and version of every session. Details per stage in `plan.md`, "Model and version".
