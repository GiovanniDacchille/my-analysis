# Decisions (06)

Made by `src/06_score.py` from `results/scores.csv`; every number below is computed by that script, and no number is typed by hand. Verdicts R1, R2 and R2.b use the held-out sample only.

## Inputs

| File | Rows used | Note |
|---|---|---|
| `config.json` | 6 exams | rates, flat_r, seeds |
| `data/derived/labels.csv` | 779 cards + 303 items | difficulty, needs_figure |
| `data/derived/items.csv` | 303 items | 523.0 points |
| `data/derived/coverage.csv` | 303 items | none 129, partial 81, full 93 |
| `results/decks/round_*.csv` | 104 decks x 6 rounds | 1558 copies each |

## Headline

Weighted deck against the unweighted deck, rate set base, held-out exam, Δ in pp of the exam's points.

| Round | Held out | E(weighted) | E(unweighted) | Total points | Δ (pp) |
|---|---|---|---|---|---|
| 1 | sp23 | 32.233 | 42.144 | 129.0 | -7.683 |
| 2 | fa23 | 22.147 | 26.189 | 89.0 | -4.541 |
| 3 | sp24 | 25.475 | 32.904 | 99.0 | -7.504 |
| 4 | fa24 | 28.082 | 31.065 | 88.0 | -3.389 |
| 5 | sp25 | 10.564 | 13.269 | 50.0 | -5.410 |
| 6 | fa25 | 17.975 | 23.313 | 68.0 | -7.849 |

Mean Δ -6.063 pp (sd 1.886, min -7.849, max -3.389), positive in 0 of 6 rounds.

## R1

Bar, quoted from `plan.md`: "R1(T1 + T2) Supported if the mean held-out Δ > 0 pp and Δ > 0 in at least 4 of 6 rounds"

Mean held-out Δ = -6.063 pp; Δ > 0 in 0 of 6 rounds. **R1: not met.**

## R2

Bar, quoted from `plan.md`: "R2(T2) Δ has the same sign in at least 2 of the 3 memory settings (0.6/0.3, 0.8/0.5, 0.4/0.2)"

| Rate set | r basic/advanced | Mean Δ (pp) | sd | Min | Max | Rounds > 0 |
|---|---|---|---|---|---|---|
| base | 0.6/0.3 | -6.063 | 1.886 | -7.849 | -3.389 | 0 |
| high | 0.8/0.5 | -4.929 | 1.282 | -6.323 | -3.284 | 0 |
| low | 0.4/0.2 | -4.349 | 2.034 | -6.457 | -1.300 | 0 |

Base sign negative; 3 of 3 settings share it (base, high, low). **R2: met.**

R2 asks only whether the sign is stable across the three settings, not whether it is positive: here the shared sign is negative, so no learning speed reverses the headline result. The direction itself is R1's question.

## R2.b

Bar, quoted from `plan.md`: "R2.b(T2.b) The weighted deck's mean Δ is above the 95th percentile of the 100 random decks, meaning it beats ≥ 95 of 100"

The test's own refutation line: "T2.b) -> Refuted if the weighted deck beats fewer than 95 of the 100 random decks."

| Round | Held out | Weighted Δ | Rank | Placebos above | Placebos below | Placebo median Δ |
|---|---|---|---|---|---|---|
| 1 | sp23 | -7.683 | 39 | 38 | 62 | -8.369 |
| 2 | fa23 | -4.541 | 31 | 30 | 70 | -5.539 |
| 3 | sp24 | -7.504 | 28 | 27 | 73 | -8.607 |
| 4 | fa24 | -3.389 | 17 | 16 | 84 | -5.224 |
| 5 | sp25 | -5.410 | 26 | 25 | 75 | -7.099 |
| 6 | fa25 | -7.849 | 38 | 37 | 63 | -8.248 |

Six-round means: weighted -6.063 pp; placebos min -9.488, median -7.193, 95th percentile (nearest rank) -3.411, max -2.353. The weighted deck beats 68 of 100 placebos; 32 placebo means sit above it.

**R2.b: not met** (needs at least 95 of 100; the weighted mean is not above the 95th percentile).

## Held-out against in-sample

The in-sample score puts each round's decks on the five building exams; the in-sample Δ is in pp of those exams' points (in run (b) the denominator is the points that remain after the drop). Rate set base, headline run, Δ against the unweighted deck of the same sample. These rows are descriptive: no verdict uses them.

| Deck | Held-out mean Δ | sd | Rounds > 0 | In-sample mean Δ | sd | Rounds > 0 | In-sample − held-out |
|---|---|---|---|---|---|---|---|
| weighted | -6.063 | 1.886 | 0 | -6.422 | 0.352 | 0 | -0.359 |
| weighted_type | -3.693 | 0.978 | 0 | -4.275 | 0.703 | 0 | -0.581 |
| weighted_nofloor | -19.573 | 4.371 | 0 | -20.580 | 0.921 | 0 | -1.007 |

| Round | Held out | weighted held-out | weighted_type held-out | weighted_nofloor held-out | weighted in-sample | weighted_type in-sample | weighted_nofloor in-sample |
|---|---|---|---|---|---|---|---|
| 1 | sp23 | -7.683 | -5.271 | -25.601 | -6.203 | -4.820 | -22.210 |
| 2 | fa23 | -4.541 | -2.701 | -16.171 | -6.312 | -3.669 | -20.638 |
| 3 | sp24 | -7.504 | -2.677 | -20.742 | -6.151 | -3.720 | -20.899 |
| 4 | fa24 | -3.389 | -3.579 | -16.259 | -7.036 | -5.247 | -19.611 |
| 5 | sp25 | -5.410 | -3.730 | -15.140 | -6.182 | -4.592 | -20.066 |
| 6 | fa25 | -7.849 | -4.202 | -23.526 | -6.647 | -3.601 | -20.054 |

## Extra runs

None of these replaces the headline. Run (a) counts partial as none, (b) removes the items whose `needs_figure` is yes (the denominator drops to those items' points), (c) sets r = 0.6 for every card, (d) is the deck weighted by type only, (e) is the deck without the 1-copy floor.

| Run | Deck | Rate set | Held-out mean Δ | sd | Min | Max | Rounds > 0 | vs headline | In-sample mean Δ |
|---|---|---|---|---|---|---|---|---|---|
| headline | weighted | base | -6.063 | 1.886 | -7.849 | -3.389 | 0 | +0.000 | -6.422 |
| (a) partial as none | weighted | base | -3.812 | 1.951 | -6.631 | -1.458 | 0 | +2.250 | -3.685 |
| (b) needs_figure removed | weighted | base | -5.733 | 2.396 | -9.129 | -2.201 | 0 | +0.330 | -6.049 |
| (c) r = 0.6 every card | weighted | flat | -6.483 | 1.629 | -8.577 | -4.837 | 0 | -0.421 | -6.822 |
| (d) weighted by type | weighted_type | base | -3.693 | 0.978 | -5.271 | -2.677 | 0 | +2.369 | -4.275 |
| (e) no 1-copy floor | weighted_nofloor | base | -19.573 | 4.371 | -25.601 | -15.140 | 0 | -13.510 | -20.580 |

## Ceiling per exam

The score with every card remembered (p = 1): a full item counts in full, a partial item at covered / needs, a none item at 0. It shows how much of each exam no deck can reach.

| Exam | Reachable points | Exam points | Share reachable |
|---|---|---|---|
| sp23 | 53.0 | 129.0 | 41.1% |
| fa23 | 32.8 | 89.0 | 36.9% |
| sp24 | 42.6 | 99.0 | 43.0% |
| fa24 | 39.8 | 88.0 | 45.3% |
| sp25 | 17.0 | 50.0 | 34.0% |
| fa25 | 30.1 | 68.0 | 44.3% |

## Where the copies sit

Descriptive, no verdict: the share of each deck's 1,558 copies that sit on cards cited by at least one item of that round's held-out exam. The last column counts cited cards left with 0 copies.

| Round | Held out | Cited cards | unweighted share | weighted share | weighted_type share | weighted_nofloor share | 0-copy cited cards (nofloor) |
|---|---|---|---|---|---|---|---|
| 1 | sp23 | 35 | 4.5% | 3.5% | 4.3% | 2.4% | 22 |
| 2 | fa23 | 29 | 3.7% | 17.0% | 4.3% | 30.2% | 13 |
| 3 | sp24 | 32 | 4.1% | 3.9% | 4.8% | 3.6% | 13 |
| 4 | fa24 | 46 | 5.9% | 19.0% | 6.4% | 32.0% | 20 |
| 5 | sp25 | 22 | 2.8% | 2.6% | 3.0% | 2.3% | 7 |
| 6 | fa25 | 37 | 4.7% | 16.8% | 4.2% | 28.8% | 18 |

Advanced-card citations over all 303 items: `L17_C30` 0, `L24_C05` 6. Per round, cited by held-out items: round 1 L17_C30 0, L24_C05 0; round 2 L17_C30 0, L24_C05 1; round 3 L17_C30 0, L24_C05 0; round 4 L17_C30 0, L24_C05 4; round 5 L17_C30 0, L24_C05 0; round 6 L17_C30 0, L24_C05 1.

## Data notes and limits

- Cited card ids: 134 distinct, all cards in `labels.csv` and all present in every deck file; no cited id is missing, and no full or partial item has an empty card list.
- `needs` = 0: 2 item(s) (fa24_q3_e_i, fa24_q3_e_ii), each coverage none with 0 points, so no division is made and they add nothing.
- `covered` > `needs`: 0 rows; duplicate cited ids: 0 rows.
- The examiner writes at most 3 card ids, so 26 full or partial items cite fewer cards than `covered` (e.g. fa23_q1_a full, covered 4 of 4, 3 ids, fa23_q4_a partial, covered 3 of 4, 2 ids, fa23_q9_d full, covered 4 of 4, 1 ids). Their probability is the product over the cited cards only, so it is larger than a product over all covered parts would be; the rules are followed as written and this is not corrected.
- Only two cards are labelled advanced (`L17_C30`, `L24_C05`), which is why run (c) and the no-floor deck (e) are reported.
- Items with `needs_figure` = yes: 44, removed only in run (b).

The in-sample scoring was requested on 12/02/2026. As of this run `plan.md` does not yet hold that line; `src/06_score.py` reports it and does not edit the plan.

This is a simulated expected score, not real students; no claim is made about how people learn. Rounding: Δ to 3 decimals in this file, full precision in `results/scores.csv`.
