# Decisions (06)

Made by `src/06_score.py` from `results/scores.csv`; every number below is computed by that script, and no number is typed by hand. Verdicts R1, R2 and R2.b use the held-out sample only.

## Inputs

| File | Rows used | Note |
|---|---|---|
| `config.json` | 3 exams | rates, flat_r, seeds |
| `derived/labels.csv` | 137 cards + 48 items | difficulty, needs_figure |
| `derived/items.csv` | 48 items | 180.0 points |
| `derived/coverage.csv` | 48 items | none 9, partial 6, full 33 |
| `results/decks/round_*.csv` | 104 decks x 3 rounds | 274 copies each |

## Headline

Weighted deck against the unweighted deck, rate set base, held-out exam, Δ in pp of the exam's points.

| Round | Held out | E(weighted) | E(unweighted) | Total points | Δ (pp) |
|---|---|---|---|---|---|
| 1 | 2023 | 27.025 | 33.213 | 60.0 | -10.313 |
| 2 | 2024 | 29.764 | 36.950 | 60.0 | -11.977 |
| 3 | 2025 | 29.034 | 33.742 | 60.0 | -7.847 |

Mean Δ -10.046 pp (sd 2.078, min -11.977, max -7.847), positive in 0 of 3 rounds.

## R1

Bar, quoted from `plan.md`: "R1(T1 + T2) Supported if the mean held-out Δ > 0 pp and Δ > 0 in at least 4 of 6 rounds"

Mean held-out Δ = -10.046 pp; Δ > 0 in 0 of 3 rounds. **R1: not met.**

## R2

Bar, quoted from `plan.md`: "R2(T2) Δ has the same sign in at least 2 of the 3 memory settings (0.6/0.3, 0.8/0.5, 0.4/0.2)"

| Rate set | r basic/advanced | Mean Δ (pp) | sd | Min | Max | Rounds > 0 |
|---|---|---|---|---|---|---|
| base | 0.6/0.3 | -10.046 | 2.078 | -11.977 | -7.847 | 0 |
| high | 0.8/0.5 | -9.426 | 0.481 | -9.946 | -8.997 | 0 |
| low | 0.4/0.2 | -5.560 | 3.209 | -8.457 | -2.111 | 0 |

Base sign negative; 3 of 3 settings share it (base, high, low). **R2: met.**

R2 asks only whether the sign is stable across the three settings, not whether it is positive: here the shared sign is negative, so no learning speed reverses the headline result. The direction itself is R1's question.

## R2.b

Bar, quoted from `plan.md`: "R2.b(T2.b) The weighted deck's mean Δ is above the 95th percentile of the 100 random decks, meaning it beats ≥ 95 of 100"

The test's own refutation line: "T2.b) -> Refuted if the weighted deck beats fewer than 95 of the 100 random decks."

| Round | Held out | Weighted Δ | Rank | Placebos above | Placebos below | Placebo median Δ |
|---|---|---|---|---|---|---|
| 1 | 2023 | -10.313 | 54 | 53 | 47 | -10.090 |
| 2 | 2024 | -11.977 | 50 | 49 | 51 | -12.032 |
| 3 | 2025 | -7.847 | 38 | 37 | 63 | -9.682 |

Three-round means: weighted -10.046 pp; placebos min -18.531, median -10.558, 95th percentile (nearest rank) -0.891, max +1.049. The weighted deck beats 53 of 100 placebos; 47 placebo means sit above it.

**R2.b: not met** (needs at least 95 of 100; the weighted mean is not above the 95th percentile).

## Held-out against in-sample

The in-sample score puts each round's decks on the five building exams; the in-sample Δ is in pp of those exams' points (in run (b) the denominator is the points that remain after the drop). Rate set base, headline run, Δ against the unweighted deck of the same sample. These rows are descriptive: no verdict uses them.

| Deck | Held-out mean Δ | sd | Rounds > 0 | In-sample mean Δ | sd | Rounds > 0 | In-sample − held-out |
|---|---|---|---|---|---|---|---|
| weighted | -10.046 | 2.078 | 0 | -9.266 | 1.050 | 0 | +0.780 |
| weighted_type | -11.444 | 1.326 | 0 | -10.660 | 2.561 | 0 | +0.783 |
| weighted_nofloor | -31.871 | 5.284 | 0 | -33.320 | 1.765 | 0 | -1.449 |

| Round | Held out | weighted held-out | weighted_type held-out | weighted_nofloor held-out | weighted in-sample | weighted_type in-sample | weighted_nofloor in-sample |
|---|---|---|---|---|---|---|---|
| 1 | 2023 | -10.313 | -11.481 | -33.358 | -9.423 | -11.826 | -31.377 |
| 2 | 2024 | -11.977 | -12.751 | -36.252 | -8.146 | -7.723 | -34.826 |
| 3 | 2025 | -7.847 | -10.099 | -26.003 | -10.229 | -12.432 | -33.758 |

## Extra runs

None of these replaces the headline. Run (a) counts partial as none, (b) removes the items whose `needs_figure` is yes (the denominator drops to those items' points), (c) sets r = 0.6 for every card, (d) is the deck weighted by type only, (e) is the deck without the 1-copy floor.

| Run | Deck | Rate set | Held-out mean Δ | sd | Min | Max | Rounds > 0 | vs headline | In-sample mean Δ |
|---|---|---|---|---|---|---|---|---|---|
| headline | weighted | base | -10.046 | 2.078 | -11.977 | -7.847 | 0 | +0.000 | -9.266 |
| (a) partial as none | weighted | base | -9.978 | 1.875 | -11.377 | -7.847 | 0 | +0.067 | -8.699 |
| (b) needs_figure removed | weighted | base | -10.046 | 2.078 | -11.977 | -7.847 | 0 | +0.000 | -9.266 |
| (c) r = 0.6 every card | weighted | flat | -10.046 | 2.078 | -11.977 | -7.847 | 0 | +0.000 | -9.266 |
| (d) weighted by type | weighted_type | base | -11.444 | 1.326 | -12.751 | -10.099 | 0 | -1.398 | -10.660 |
| (e) no 1-copy floor | weighted_nofloor | base | -31.871 | 5.284 | -36.252 | -26.003 | 0 | -21.825 | -33.320 |

## Ceiling per exam

The score with every card remembered (p = 1): a full item counts in full, a partial item at covered / needs, a none item at 0. It shows how much of each exam no deck can reach.

| Exam | Reachable points | Exam points | Share reachable |
|---|---|---|---|
| 2023 | 44.0 | 60.0 | 73.3% |
| 2024 | 48.5 | 60.0 | 80.8% |
| 2025 | 46.0 | 60.0 | 76.7% |

## Where the copies sit

Descriptive, no verdict: the share of each deck's 274 copies that sit on cards cited by at least one item of that round's held-out exam. The last column counts cited cards left with 0 copies.

| Round | Held out | Cited cards | unweighted share | weighted share | weighted_type share | weighted_nofloor share | 0-copy cited cards (nofloor) |
|---|---|---|---|---|---|---|---|
| 1 | 2023 | 19 | 13.9% | 17.9% | 16.4% | 21.5% | 7 |
| 2 | 2024 | 20 | 14.6% | 17.9% | 16.8% | 20.4% | 8 |
| 3 | 2025 | 20 | 14.6% | 17.9% | 17.2% | 21.2% | 6 |

Advanced-card citations over all 48 items: . Per round, cited by held-out items: round 1 ; round 2 ; round 3 .

## Data notes and limits

- Cited card ids: 50 distinct, all cards in `labels.csv` and all present in every deck file; no cited id is missing, and no full or partial item has an empty card list.
- `needs` = 0: 0 item(s) (), each coverage none with 0 points, so no division is made and they add nothing.
- `covered` > `needs`: 0 rows; duplicate cited ids: 0 rows.
- The examiner writes at most 3 card ids, so 3 full or partial items cite fewer cards than `covered` (e.g. 2023_q1_b full, covered 2 of 2, 1 ids, 2023_q3_a full, covered 4 of 4, 2 ids, 2025_q1_a full, covered 2 of 2, 1 ids). Their probability is the product over the cited cards only, so it is larger than a product over all covered parts would be; the rules are followed as written and this is not corrected.
- Only zero cards are labelled advanced (), which is why run (c) and the no-floor deck (e) are reported.
- Items with `needs_figure` = yes: 0, removed only in run (b).

This is a simulated expected score, not real students; no claim is made about how people learn. Rounding: Δ to 3 decimals in this file, full precision in `results/scores.csv`.
