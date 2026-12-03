# Decisions (06)

Made by `src/06_score.py` from `results/scores.csv`; every number below is computed by that script, and no number is typed by hand. Verdicts R1, R2 and R2.b use the held-out sample only.

## Inputs

| File | Rows used | Note |
|---|---|---|
| `config.json` | 3 exams | rates, flat_r, seeds |
| `derived/labels.csv` | 122 cards + 48 items | difficulty, needs_figure |
| `derived/items.csv` | 48 items | 180.0 points |
| `derived/coverage.csv` | 48 items | none 9, partial 7, full 32 |
| `results/decks/round_*.csv` | 104 decks x 3 rounds | 244 copies each |

## Headline

Weighted deck against the unweighted deck, rate set base, held-out exam, Δ in pp of the exam's points.

| Round | Held out | E(weighted) | E(unweighted) | Total points | Δ (pp) |
|---|---|---|---|---|---|
| 1 | 2023 | 25.765 | 34.965 | 60.0 | -15.333 |
| 2 | 2024 | 28.069 | 35.520 | 60.0 | -12.417 |
| 3 | 2025 | 25.301 | 34.942 | 60.0 | -16.068 |

Mean Δ -14.606 pp (sd 1.931, min -16.068, max -12.417), positive in 0 of 3 rounds.

## R1

Bar, quoted from `plan.md`: "R1(T1 + T2) Supported if the mean held-out Δ > 0 pp and Δ > 0 in at least 4 of 6 rounds"

Mean held-out Δ = -14.606 pp; Δ > 0 in 0 of 3 rounds. **R1: not met.**

## R2

Bar, quoted from `plan.md`: "R2(T2) Δ has the same sign in at least 2 of the 3 memory settings (0.6/0.3, 0.8/0.5, 0.4/0.2)"

| Rate set | r basic/advanced | Mean Δ (pp) | sd | Min | Max | Rounds > 0 |
|---|---|---|---|---|---|---|
| base | 0.6/0.3 | -14.606 | 1.931 | -16.068 | -12.417 | 0 |
| high | 0.8/0.5 | -12.774 | 2.040 | -14.863 | -10.788 | 0 |
| low | 0.4/0.2 | -9.921 | 2.787 | -13.135 | -8.167 | 0 |

Base sign negative; 3 of 3 settings share it (base, high, low). **R2: met.**

R2 asks only whether the sign is stable across the three settings, not whether it is positive: here the shared sign is negative, so no learning speed reverses the headline result. The direction itself is R1's question.

## R2.b

Bar, quoted from `plan.md`: "R2.b(T2.b) The weighted deck's mean Δ is above the 95th percentile of the 100 random decks, meaning it beats ≥ 95 of 100"

The test's own refutation line: "T2.b) -> Refuted if the weighted deck beats fewer than 95 of the 100 random decks."

| Round | Held out | Weighted Δ | Rank | Placebos above | Placebos below | Placebo median Δ |
|---|---|---|---|---|---|---|
| 1 | 2023 | -15.333 | 94 | 93 | 7 | -11.671 |
| 2 | 2024 | -12.417 | 32 | 31 | 69 | -14.183 |
| 3 | 2025 | -16.068 | 34 | 33 | 67 | -18.718 |

Three-round means: weighted -14.606 pp; placebos min -19.137, median -15.116, 95th percentile (nearest rank) -6.808, max -4.594. The weighted deck beats 52 of 100 placebos; 48 placebo means sit above it.

**R2.b: not met** (needs at least 95 of 100; the weighted mean is not above the 95th percentile).

## Held-out against in-sample

The in-sample score puts each round's decks on the five building exams; the in-sample Δ is in pp of those exams' points (in run (b) the denominator is the points that remain after the drop). Rate set base, headline run, Δ against the unweighted deck of the same sample. These rows are descriptive: no verdict uses them.

| Deck | Held-out mean Δ | sd | Rounds > 0 | In-sample mean Δ | sd | Rounds > 0 | In-sample − held-out |
|---|---|---|---|---|---|---|---|
| weighted | -14.606 | 1.931 | 0 | -14.327 | 0.404 | 0 | +0.279 |
| weighted_type | -14.855 | 3.068 | 0 | -14.538 | 1.189 | 0 | +0.317 |
| weighted_nofloor | -42.242 | 6.506 | 0 | -44.335 | 6.023 | 0 | -2.092 |

| Round | Held out | weighted held-out | weighted_type held-out | weighted_nofloor held-out | weighted in-sample | weighted_type in-sample | weighted_nofloor in-sample |
|---|---|---|---|---|---|---|---|
| 1 | 2023 | -15.333 | -11.593 | -38.116 | -14.144 | -15.895 | -42.007 |
| 2 | 2024 | -12.417 | -15.290 | -38.868 | -14.790 | -14.042 | -51.174 |
| 3 | 2025 | -16.068 | -17.682 | -49.743 | -14.048 | -13.677 | -39.823 |

## Extra runs

None of these replaces the headline. Run (a) counts partial as none, (b) removes the items whose `needs_figure` is yes (the denominator drops to those items' points), (c) sets r = 0.6 for every card, (d) is the deck weighted by type only, (e) is the deck without the 1-copy floor.

| Run | Deck | Rate set | Held-out mean Δ | sd | Min | Max | Rounds > 0 | vs headline | In-sample mean Δ |
|---|---|---|---|---|---|---|---|---|---|
| headline | weighted | base | -14.606 | 1.931 | -16.068 | -12.417 | 0 | +0.000 | -14.327 |
| (a) partial as none | weighted | base | -12.197 | 1.398 | -13.727 | -10.986 | 0 | +2.409 | -11.689 |
| (b) needs_figure removed | weighted | base | -14.606 | 1.931 | -16.068 | -12.417 | 0 | +0.000 | -14.327 |
| (c) r = 0.6 every card | weighted | flat | -16.271 | 1.655 | -18.019 | -14.727 | 0 | -1.665 | -15.933 |
| (d) weighted by type | weighted_type | base | -14.855 | 3.068 | -17.682 | -11.593 | 0 | -0.249 | -14.538 |
| (e) no 1-copy floor | weighted_nofloor | base | -42.242 | 6.506 | -49.743 | -38.116 | 0 | -27.636 | -44.335 |

## Ceiling per exam

The score with every card remembered (p = 1): a full item counts in full, a partial item at covered / needs, a none item at 0. It shows how much of each exam no deck can reach.

| Exam | Reachable points | Exam points | Share reachable |
|---|---|---|---|
| 2023 | 49.6 | 60.0 | 82.7% |
| 2024 | 48.8 | 60.0 | 81.4% |
| 2025 | 46.5 | 60.0 | 77.5% |

## Where the copies sit

Descriptive, no verdict: the share of each deck's 244 copies that sit on cards cited by at least one item of that round's held-out exam. The last column counts cited cards left with 0 copies.

| Round | Held out | Cited cards | unweighted share | weighted share | weighted_type share | weighted_nofloor share | 0-copy cited cards (nofloor) |
|---|---|---|---|---|---|---|---|
| 1 | 2023 | 20 | 16.4% | 31.1% | 19.7% | 47.5% | 10 |
| 2 | 2024 | 20 | 16.4% | 31.1% | 20.1% | 45.5% | 10 |
| 3 | 2025 | 19 | 15.6% | 12.3% | 13.1% | 9.0% | 11 |

Advanced-card citations over all 48 items: `L03_C15` 1, `L04_C16` 2. Per round, cited by held-out items: round 1 L03_C15 1, L04_C16 1; round 2 L03_C15 0, L04_C16 1; round 3 L03_C15 0, L04_C16 0.

## Data notes and limits

- Cited card ids: 47 distinct, all cards in `labels.csv` and all present in every deck file; no cited id is missing, and no full or partial item has an empty card list.
- `needs` = 0: 0 item(s) (), each coverage none with 0 points, so no division is made and they add nothing.
- `covered` > `needs`: 0 rows; duplicate cited ids: 0 rows.
- The examiner writes at most 3 card ids, so 4 full or partial items cite fewer cards than `covered` (e.g. 2023_q3_a full, covered 4 of 4, 2 ids, 2023_q4_b full, covered 2 of 2, 1 ids, 2023_q4_c partial, covered 4 of 5, 3 ids). Their probability is the product over the cited cards only, so it is larger than a product over all covered parts would be; the rules are followed as written and this is not corrected.
- Only two cards are labelled advanced (`L03_C15`, `L04_C16`), which is why run (c) and the no-floor deck (e) are reported.
- Items with `needs_figure` = yes: 0, removed only in run (b).

This is a simulated expected score, not real students; no claim is made about how people learn. Rounding: Δ to 3 decimals in this file, full precision in `results/scores.csv`.
