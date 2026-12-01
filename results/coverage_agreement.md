# Coverage agreement: the examiner vs my blind judgements

Made by `src/07b_coverage_agreement.py` from `data/derived/coverage.csv` (the examiner's merged coverage, made by `src/03i_validate_coverage.py`) and `data/derived/hand_coverage_items_me.csv` (my 30 blind judgements). Bars and measures: `plan.md`, "Examiner", R4 and "R4 details". Kappa is unweighted Cohen's kappa over the three levels; the interval is a 95% percentile bootstrap over items (1000 resamples, seed 49).

## R4 verdict

Bars (`plan.md`, R4): PASS needs at least 21 of 30 items with the same level **and** kappa >= 0.5; otherwise NOT PASS.

- **R4: NOT PASS** — 20/30 (66.7%) levels agree; kappa 0.4828 (95% CI 0.2498–0.7283).
- Bar(s) not met: agreement 20/30 is below 21; kappa 0.4828 is below 0.5.

When R4 is not passed, `plan.md` says coverage is still used but the headline is also recomputed with "partial" counted as "none". That recomputation belongs to the 04-06 design and is not computed here.

## Numbers

| items | agreements | percent | kappa | 95% CI | undefined resamples |
|---|---|---|---|---|---|
| 30 | 20 | 66.7% | 0.4828 | 0.2498–0.7283 | 0 of 1000 |

## Levels on each side

| level | my labels | examiner |
|---|---|---|
| `full` | 5 | 5 |
| `partial` | 16 | 10 |
| `none` | 9 | 15 |

## Confusion matrix

Rows are my levels, columns are the examiner's levels; every cell is a count of items out of 30.

| mine \ examiner | `full` | `partial` | `none` | total |
|---|---|---|---|---|
| `full` | 2 | 1 | 2 | 5 |
| `partial` | 3 | 9 | 4 | 16 |
| `none` | 0 | 0 | 9 | 9 |
| **total** | 5 | 10 | 15 | 30 |

## `card_ids` overlap (reported, not graded)

Jaccard = |both cite| / |either cites|, on the items where my level and the examiner's are both full or partial. `evidence` and the counts are the examiner's; my file has no `needs`, `covered` or evidence column.

Items both full or partial: 15, of which 15 have a defined Jaccard; mean 0.7444.

| id | my level | examiner level | my cards | examiner cards | Jaccard |
|---|---|---|---|---|---|
| `fa23_q9_b` | `partial` | `partial` | `L15_C25` | `L15_C25` | 1.0000 |
| `fa24_q2_d_iv` | `partial` | `full` | `L20_C15;L21_C07` | `L20_C15` | 0.5000 |
| `fa24_q3_a_i` | `partial` | `partial` | `L11_C20;L10_C22` | `L11_C20` | 0.5000 |
| `fa24_q3_f` | `partial` | `partial` | `L16_C30` | `L16_C30` | 1.0000 |
| `fa24_q4_b` | `partial` | `partial` | `L16_C01;L16_C05` | `L16_C01;L16_C05` | 1.0000 |
| `fa24_q7_c_ii` | `full` | `full` | `L25_C27` | `L25_C27` | 1.0000 |
| `fa24_q7_c_iii` | `partial` | `full` | `L25_C11` | `L25_C11` | 1.0000 |
| `fa25_q3_d` | `partial` | `partial` | `L16_C23;L16_C30` | `L16_C23;L16_C30` | 1.0000 |
| `sp23_q7_e` | `partial` | `partial` | `L09_C14;L09_C15;L09_C12` | `L09_C14` | 0.3333 |
| `sp24_q3_d` | `partial` | `partial` | `L22_C01;L15_C15` | `L22_C01;L15_C15` | 1.0000 |
| `sp24_q9_a` | `full` | `partial` | `L25_C55;L25_C21` | `L25_C21` | 0.5000 |
| `sp24_q9_c` | `partial` | `partial` | `L25_C27;L25_C21` | `L25_C27;L25_C58` | 0.3333 |
| `sp24_q9_d` | `partial` | `partial` | `L25_C25` | `L25_C25` | 1.0000 |
| `sp25_q1_f_iii` | `full` | `full` | `L21_C04` | `L21_C03` | 0.0000 |
| `sp25_q2_c_ii` | `partial` | `full` | `L16_C29` | `L16_C29` | 1.0000 |

## Disagreements

10 of 30 item(s) disagree on the level, with the examiner's `needs`, `covered` and evidence copied from `data/derived/coverage.csv`. A `*` marks `evidence_ok = no`.

| id | my level | examiner level | needs | covered | examiner evidence |
|---|---|---|---|---|---|
| `fa23_q3_b` | `partial` | `none` | 4 | 0 | no card on boolean-mask row selection or these code lines |
| `fa24_q2_d_iv` | `partial` | `full` | 1 | 1 | adding DESC after the column sorts in descending order |
| `fa24_q7_c_iii` | `partial` | `full` | 1 | 1 | d principal components; together they form a new set of uncorrelated axes |
| `fa25_q2_a_i` | `partial` | `none` | 1 | 0 | no card states linearity of expectation or E[sample mean] = alpha |
| `sp23_q9_d` | `partial` | `none` | 1 | 0 | no card states the cross-entropy loss formula or how to compare losses across points |
| `sp24_q8_a` | `full` | `none` | 1 | 0 | no card states the accuracy rule and the linear boundary that limit it to 4 of 5 |
| `sp24_q9_a` | `full` | `partial` | 3 | 2 | What defines the i-th principal component v_i? / maximizes the variance along that projection |
| `sp25_q2_c_ii` | `partial` | `full` | 1 | 1 | The lowest loss is often achieved at a corner of the constraint diamond, where some parameters are exactly zero |
| `sp25_q2_f` | `partial` | `none` | 4 | 0 | no card explains how increasing the learning rate changes GD on a quadratic loss |
| `sp25_q2_g` | `full` | `none` | 1 | 0 | no card gives the gradient computation counts per epoch for all three paradigms |

## How this file was made

`src/07b_coverage_agreement.py` reads both files with `utf-8-sig`, matches items by `item_id` (never by position), requires every one of my 30 items in `coverage.csv` and every level to be full, partial or none, and writes this file and `results/coverage_agreement.csv` only when every check passes. Kappa is computed from counts, by hand; the only randomness is the bootstrap, seeded 49. A self-test with hand-computed values runs before the real computation. No model calls.

## What this file does not tell you

- **This is agreement, not accuracy.** There is no third judge, so a shared mistake counts as agreement; my 30 labels are one reading of `coverage.md` v1, made blind.
- **The examiner saw only 15 cards per item.** If the right card was not shortlisted, the item counts as not covered for the examiner but not for me; `plan.md` reports this limit separately.
- **`needs` and `covered` have no counterpart in my file.** The disagreement table shows the examiner's working; my judgement records only the level and the cards, so a level match can hide different reasoning.
- **30 items give a wide interval.** The bootstrap interval above is the honest width of this estimate; a single item moves the agreement by 3.3 points.
- **No causal claim.** These are two sets of judgements about cards and items, not a measure of how well anyone learns.
