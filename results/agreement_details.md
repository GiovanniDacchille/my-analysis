# Agreement: model labels vs my hand labels

Made by `src/07_agreement.py` from `data/derived/labels.csv` and the three hand-label files. Sets and measures: `plan.md`, "R3 details", fixed 12/01/2026. Kappa is unweighted Cohen's kappa; the interval is a 95% percentile bootstrap over items (1,000 resamples, seed 47); macro-F1 is over the classes that appear in either labeller's labels.

## The four sets side by side

R3 is decided on `all200` only; the other three sets are reported so that a pass does not hide where it comes from.

### `type`

| set | items | agreement | kappa | 95% CI | macro-F1 | R3 verdict (all200 only) |
|---|---|---|---|---|---|---|
| `all200` | 200 | 169/200 (84.5%) | 0.733 | 0.642–0.820 | 0.847 | PASS |
| `exam120` | 120 | 114/120 (95.0%) | 0.922 | 0.857–0.975 | 0.955 | — (not assessed) |
| `cards80` | 80 | 55/80 (68.8%) | 0.297 | 0.135–0.464 | 0.536 | — (not assessed) |
| `check20` | 20 | 20/20 (100.0%) | 1.000 | 1.000–1.000 | 1.000 | — (not assessed) |

### `difficulty`

| set | items | agreement | kappa | 95% CI | macro-F1 | R3 verdict (all200 only) |
|---|---|---|---|---|---|---|
| `all200` | 200 | 175/200 (87.5%) | 0.678 | 0.553–0.791 | 0.837 | PASS |
| `exam120` | 120 | 111/120 (92.5%) | 0.838 | 0.728–0.929 | 0.919 | — (not assessed) |
| `cards80` | 80 | 64/80 (80.0%) | 0.000 | 0.000–0.000 | 0.444 | — (not assessed) |
| `check20` | 20 | 19/20 (95.0%) | 0.886 | 0.615–1.000 | 0.943 | — (not assessed) |

## R3 verdict

Bars (`plan.md`, R3 and "R3 details", fixed 12/01/2026): PASS needs kappa ≥ 0.6 **and** macro-F1 ≥ 0.7; PARTIAL is kappa 0.4–0.6, or kappa ≥ 0.6 with macro-F1 < 0.7 (clause added 12/01/2026); FAIL is kappa < 0.4. `needs_figure` gets no verdict.

- **`type`: PASS** — kappa 0.733 (95% CI 0.642–0.820), macro-F1 0.847, agreement 169/200 (84.5%).
- **`difficulty`: PASS** — kappa 0.678 (95% CI 0.553–0.791), macro-F1 0.837, agreement 175/200 (87.5%).
- **Overall R3: PASS** (the worse of the two fields).

What the verdict is based on: `all200` mixes 120 exam items with 80 cards, and the two halves are not equally hard for the labeller. See `exam120` and `cards80` above before reading the verdict as "the labeller is as good as I am".

## All numbers

| set | items | field | agreements | kappa | 95% CI | macro-F1 | classes | verdict |
|---|---|---|---|---|---|---|---|---|
| `all200` | 200 | `type` | 169/200 (84.5%) | 0.733 | 0.642–0.820 | 0.847 | 3 | PASS |
| `all200` | 200 | `difficulty` | 175/200 (87.5%) | 0.678 | 0.553–0.791 | 0.837 | 2 | PASS |
| `all200` | 200 | `needs_figure` | 193/200 (96.5%) | 0.810 | 0.661–0.937 | 0.905 | 2 | — |
| `exam120` | 120 | `type` | 114/120 (95.0%) | 0.922 | 0.857–0.975 | 0.955 | 3 | — |
| `exam120` | 120 | `difficulty` | 111/120 (92.5%) | 0.838 | 0.728–0.929 | 0.919 | 2 | — |
| `exam120` | 120 | `needs_figure` | 114/120 (95.0%) | 0.821 | 0.662–0.940 | 0.910 | 2 | — |
| `cards80` | 80 | `type` | 55/80 (68.8%) | 0.297 | 0.135–0.464 | 0.536 | 3 | — |
| `cards80` | 80 | `difficulty` | 64/80 (80.0%) | 0.000 | 0.000–0.000 | 0.444 | 2 | — |
| `cards80` | 80 | `needs_figure` | 79/80 (98.8%) | 0.000 | 0.000–0.000 | 0.497 | 2 | — |
| `check20` | 20 | `type` | 20/20 (100.0%) | 1.000 | 1.000–1.000 | 1.000 | 3 | — |
| `check20` | 20 | `difficulty` | 19/20 (95.0%) | 0.886 | 0.615–1.000 | 0.943 | 2 | — |
| `check20` | 20 | `needs_figure` | 19/20 (95.0%) | 0.643 | 0.000–1.000 | 0.820 | 2 | — |

## Confusion matrices and per-class scores

Rows are my labels, columns are the model's labels; every cell is a count of items. The per-class table below each matrix uses that class as the positive class, so precision = TP / (TP + FP) and recall = TP / (TP + FN); "support" is the number of items I gave the class, "predicted" the number the model gave it. A class one labeller never used has F1 0 and still counts in macro-F1.

### `all200` (120 exam items + 80 cards)

#### `type` — kappa 0.733, macro-F1 0.847

| mine \ model | `code` | `compute` | `recall` | total |
|---|---|---|---|---|
| `code` | 29 | 0 | 5 | 34 |
| `compute` | 0 | 40 | 25 | 65 |
| `recall` | 0 | 1 | 100 | 101 |
| **total** | 29 | 41 | 130 | 200 |

| class | support | predicted | precision | recall | F1 |
|---|---|---|---|---|---|
| `code` | 34 | 29 | 1.000 | 0.853 | 0.921 |
| `compute` | 65 | 41 | 0.976 | 0.615 | 0.755 |
| `recall` | 101 | 130 | 0.769 | 0.990 | 0.866 |

#### `difficulty` — kappa 0.678, macro-F1 0.837

| mine \ model | `advanced` | `basic` | total |
|---|---|---|---|
| `advanced` | 39 | 23 | 62 |
| `basic` | 2 | 136 | 138 |
| **total** | 41 | 159 | 200 |

| class | support | predicted | precision | recall | F1 |
|---|---|---|---|---|---|
| `advanced` | 62 | 41 | 0.951 | 0.629 | 0.757 |
| `basic` | 138 | 159 | 0.855 | 0.986 | 0.916 |

#### `needs_figure` — kappa 0.810, macro-F1 0.905

| mine \ model | `no` | `yes` | total |
|---|---|---|---|
| `no` | 176 | 1 | 177 |
| `yes` | 6 | 17 | 23 |
| **total** | 182 | 18 | 200 |

| class | support | predicted | precision | recall | F1 |
|---|---|---|---|---|---|
| `no` | 177 | 182 | 0.967 | 0.994 | 0.981 |
| `yes` | 23 | 18 | 0.944 | 0.739 | 0.829 |

### `exam120` (120 exam items)

#### `type` — kappa 0.922, macro-F1 0.955

| mine \ model | `code` | `compute` | `recall` | total |
|---|---|---|---|---|
| `code` | 27 | 0 | 0 | 27 |
| `compute` | 0 | 34 | 5 | 39 |
| `recall` | 0 | 1 | 53 | 54 |
| **total** | 27 | 35 | 58 | 120 |

| class | support | predicted | precision | recall | F1 |
|---|---|---|---|---|---|
| `code` | 27 | 27 | 1.000 | 1.000 | 1.000 |
| `compute` | 39 | 35 | 0.971 | 0.872 | 0.919 |
| `recall` | 54 | 58 | 0.914 | 0.981 | 0.946 |

#### `difficulty` — kappa 0.838, macro-F1 0.919

| mine \ model | `advanced` | `basic` | total |
|---|---|---|---|
| `advanced` | 39 | 7 | 46 |
| `basic` | 2 | 72 | 74 |
| **total** | 41 | 79 | 120 |

| class | support | predicted | precision | recall | F1 |
|---|---|---|---|---|---|
| `advanced` | 46 | 41 | 0.951 | 0.848 | 0.897 |
| `basic` | 74 | 79 | 0.911 | 0.973 | 0.941 |

#### `needs_figure` — kappa 0.821, macro-F1 0.910

| mine \ model | `no` | `yes` | total |
|---|---|---|---|
| `no` | 97 | 0 | 97 |
| `yes` | 6 | 17 | 23 |
| **total** | 103 | 17 | 120 |

| class | support | predicted | precision | recall | F1 |
|---|---|---|---|---|---|
| `no` | 97 | 103 | 0.942 | 1.000 | 0.970 |
| `yes` | 23 | 17 | 1.000 | 0.739 | 0.850 |

### `cards80` (80 cards)

#### `type` — kappa 0.297, macro-F1 0.536

| mine \ model | `code` | `compute` | `recall` | total |
|---|---|---|---|---|
| `code` | 2 | 0 | 5 | 7 |
| `compute` | 0 | 6 | 20 | 26 |
| `recall` | 0 | 0 | 47 | 47 |
| **total** | 2 | 6 | 72 | 80 |

| class | support | predicted | precision | recall | F1 |
|---|---|---|---|---|---|
| `code` | 7 | 2 | 1.000 | 0.286 | 0.444 |
| `compute` | 26 | 6 | 1.000 | 0.231 | 0.375 |
| `recall` | 47 | 72 | 0.653 | 1.000 | 0.790 |

#### `difficulty` — kappa 0.000, macro-F1 0.444

| mine \ model | `advanced` | `basic` | total |
|---|---|---|---|
| `advanced` | 0 | 16 | 16 |
| `basic` | 0 | 64 | 64 |
| **total** | 0 | 80 | 80 |

| class | support | predicted | precision | recall | F1 |
|---|---|---|---|---|---|
| `advanced` | 16 | 0 | 0.000 | 0.000 | 0.000 |
| `basic` | 64 | 80 | 0.800 | 1.000 | 0.889 |

#### `needs_figure` — kappa 0.000, macro-F1 0.497

| mine \ model | `no` | `yes` | total |
|---|---|---|---|
| `no` | 79 | 1 | 80 |
| `yes` | 0 | 0 | 0 |
| **total** | 79 | 1 | 80 |

| class | support | predicted | precision | recall | F1 |
|---|---|---|---|---|---|
| `no` | 80 | 79 | 1.000 | 0.988 | 0.994 |
| `yes` | 0 | 1 | 0.000 | 0.000 | 0.000 |

### `check20` (20 codebook check items)

#### `type` — kappa 1.000, macro-F1 1.000

| mine \ model | `code` | `compute` | `recall` | total |
|---|---|---|---|---|
| `code` | 6 | 0 | 0 | 6 |
| `compute` | 0 | 5 | 0 | 5 |
| `recall` | 0 | 0 | 9 | 9 |
| **total** | 6 | 5 | 9 | 20 |

| class | support | predicted | precision | recall | F1 |
|---|---|---|---|---|---|
| `code` | 6 | 6 | 1.000 | 1.000 | 1.000 |
| `compute` | 5 | 5 | 1.000 | 1.000 | 1.000 |
| `recall` | 9 | 9 | 1.000 | 1.000 | 1.000 |

#### `difficulty` — kappa 0.886, macro-F1 0.943

| mine \ model | `advanced` | `basic` | total |
|---|---|---|---|
| `advanced` | 6 | 1 | 7 |
| `basic` | 0 | 13 | 13 |
| **total** | 6 | 14 | 20 |

| class | support | predicted | precision | recall | F1 |
|---|---|---|---|---|---|
| `advanced` | 7 | 6 | 1.000 | 0.857 | 0.923 |
| `basic` | 13 | 14 | 0.929 | 1.000 | 0.963 |

#### `needs_figure` — kappa 0.643, macro-F1 0.820

| mine \ model | `no` | `yes` | total |
|---|---|---|---|
| `no` | 18 | 1 | 19 |
| `yes` | 0 | 1 | 1 |
| **total** | 18 | 2 | 20 |

| class | support | predicted | precision | recall | F1 |
|---|---|---|---|---|---|
| `no` | 19 | 18 | 1.000 | 0.947 | 0.973 |
| `yes` | 1 | 2 | 0.500 | 1.000 | 0.667 |

## Disagreements on `all200`

63 disagreement(s) across the three fields, with the model's `evidence` copied from `data/derived/labels.csv`. Pipes inside evidence are escaped so the table holds; nothing else is changed.

| id | field | my label | model label | model evidence |
|---|---|---|---|---|
| `sp24_q1_d` | `needs_figure` | `yes` | `no` | Fill in the blank A by choosing the RegEx patterns which could be emoji_pattern / Select all that apply |
| `sp24_q6_b` | `type` | `compute` | `recall` | Which of the following are reasonable values for this newer model? Select all that apply. / □ B. Model Variance: 10, Observational Variance: 3 |
| `sp24_q7_a` | `needs_figure` | `yes` | `no` | Fill in the blanks to write a query / (i) Fill in Blank A: (ii) Fill in Blank B: (iii) Fill in Blank C: |
| `sp24_q10_a` | `difficulty` | `advanced` | `basic` | Has k-Medians clustering converged after this first iteration? |
| `fa23_q1_c` | `needs_figure` | `yes` | `no` | Which variable type best describes each of the following columns of staff_poll? |
| `fa23_q6_c_2` | `type` | `compute` | `recall` | What is the model’s bias squared of the f(x) model in terms of B and n? / ⃝ A. B2 |
| `fa23_q7_a` | `difficulty` | `advanced` | `basic` | (i) Fill in Blank A: / The first 5 rows of both tables are shown below: |
| `fa23_q8_b` | `difficulty` | `advanced` | `basic` | what is the probability that the person represented / = σ(7) = |
| `fa24_q3_e_iii` | `type` | `compute` | `recall` | which pair of hyperparameters (λ,d) is expected to lead to the highest model variance? |
| `fa24_q5_d_i` | `type` | `recall` | `compute` | Express and simplify your answer in terms of n |
| `fa24_q6_h` | `difficulty` | `basic` | `advanced` | what’s the predicted probability that the team in Datapoint F doesn’t win? / 1 − σ(2.5) = 1 + e−2.5 |
| `fa24_q8_a_iii_i` | `difficulty` | `advanced` | `basic` | write the centers of each cluster when the algorithm converges / A (0,5) (1,3) B (6,0) (4,2.5) |
| `fa25_q5_b` | `difficulty` | `advanced` | `basic` | compute the probability p that the One-Hot wonders win the competition |
| `fa25_q5_c_ii` | `difficulty` | `advanced` | `basic` | What is the precision of Ella’s model / Their model estimates the probabilities listed in the table below |
| `fa25_q6_b` | `type` | `compute` | `recall` | What is the variance of Dataset A in the PC1 dimension? / She visualizes the datasets using scatterplots, which are show below |
| `sp23_q2_b` | `needs_figure` | `yes` | `no` | pattern = r"[A-Z][a-z]+" |
| `sp23_q3_c` | `needs_figure` | `yes` | `no` | Which of the following is incorrect about the OLS model in part (b), fitted to this specific dataset? |
| `sp23_q9_b` * | `difficulty` | `advanced` | `basic` | 1+e−θ1(1)−θ2(0) / what are weights θ = [θ ,θ that minimize mean cross entropy loss? |
| `sp23_q9_f` | `type` | `compute` | `recall` | The TPR and FPR for the majority of thresholds have been computed for you / select the correct values for the remaining entries |
| `sp25_q1_f_iv_A` | `needs_figure` | `yes` | `no` | Fill blank (A) with an expression that computes the observed sample / c.count/t.total_count |
| `sp25_q3_a` | `difficulty` | `basic` | `advanced` | 0 − 0 = 0 / In other words, prove that |
| `L01_C18` | `needs_figure` | `no` | `yes` | Which two entry points does the lifecycle diagram on slide 62 highlight? / the slide explicitly notes the two distinct entry points. |
| `L01_C22` | `difficulty` | `advanced` | `basic` | How robust are our conclusions and can we trust the predictions? |
| `L02_C29` | `type` | `code` | `recall` | elections["Candidate"] extracts the column as a Series |
| `L03_C17` | `type` | `code` | `recall` | .shape provides the dimensions as a tuple |
| `L04_C02` | `difficulty` | `advanced` | `basic` | Step 1: Split, Step 2: Apply, Step 3: Combine. |
| `L04_C28` | `type` | `code` | `recall` | Which arguments of `pd.merge` join two tables on differently named columns? |
| `L05_C27` | `type` | `compute` | `recall` | Is a recorded 0 always a real zero? / No — the slide asks whether a value is a real zero |
| `L09_C18` | `type` | `compute` | `recall` | Why is the every-10th-student roster scheme not a simple random sample? |
| `L09_C24` | `difficulty` | `advanced` | `basic` | Why are non-representative samples common in practice? |
| `L10_C09` | `type` | `compute` | `recall` | The origin; and if r = 1 we have perfect prediction. |
| `L11_C25` | `type` | `compute` | `recall` | Exponentiate the log(Age) predictions. |
| `L11_C28` | `difficulty` | `advanced` | `basic` | how many parameters does the model have? / Three: an intercept parameter, a parameter for length and a parameter for weight. |
| `L12_C30` | `type` | `compute` | `recall` | It tends to increase as fitted values get closer to the true y values |
| `L12_C30` | `difficulty` | `advanced` | `basic` | It tends to increase as fitted values get closer to the true y values |
| `L14_C07` | `difficulty` | `advanced` | `basic` | Face the path of least resistance, move in that direction a little bit |
| `L14_C28` | `type` | `compute` | `recall` | O(nd^2): n dot products for each of d rows. |
| `L15_C15` | `difficulty` | `advanced` | `basic` | What is feature engineering? / The process of transforming raw features into more informative features for use in modeling |
| `L15_C19` | `type` | `compute` | `recall` | what does the day_Fri coefficient of 0.75 mean? |
| `L17_C16` | `type` | `compute` | `recall` | Var(X) = p(1 - p). |
| `L17_C16` | `difficulty` | `advanced` | `basic` | Var(X) = p(1 - p). |
| `L18_C02` | `type` | `compute` | `recall` | Variance is multiplied by a squared, so Var(aX)=a^2Var(X) |
| `L19_C04` | `type` | `compute` | `recall` | By randomly sampling with replacement from the observed bag |
| `L19_C10` | `type` | `compute` | `recall` | Large random samples; a larger sample is more likely to resemble the population |
| `L19_C10` | `difficulty` | `advanced` | `basic` | Large random samples; a larger sample is more likely to resemble the population |
| `L21_C08` | `type` | `code` | `recall` | What is the difference between `COUNT(cute)` and `COUNT(*)`? |
| `L21_C28` | `type` | `code` | `recall` | Is the `AS` keyword required when aliasing a table in a join? |
| `L22_C06` | `type` | `compute` | `recall` | The probability that Y=1 in that bin |
| `L22_C09` | `type` | `compute` | `recall` | log is strictly increasing |
| `L22_C09` | `difficulty` | `advanced` | `basic` | log is strictly increasing |
| `L22_C10` | `type` | `compute` | `recall` | Which function maps (-∞, ∞) inputs to values between 0 and 1? |
| `L22_C10` | `difficulty` | `advanced` | `basic` | Which function maps (-∞, ∞) inputs to values between 0 and 1? |
| `L22_C18` | `type` | `compute` | `recall` | Which quantity in a logistic regression model is linear in the features? |
| `L23_C05` | `difficulty` | `advanced` | `basic` | There exists a hyperplane among the input features x that separates the two classes y |
| `L23_C20` | `type` | `compute` | `recall` | a high threshold gives mostly 0 predictions and many false negatives |
| `L23_C20` | `difficulty` | `advanced` | `basic` | a high threshold gives mostly 0 predictions and many false negatives |
| `L24_C26` | `type` | `compute` | `recall` | Can a silhouette score be negative? |
| `L24_C30` | `type` | `compute` | `recall` | Run the clustering for K = 3 and for K = 5 |
| `L24_C30` | `difficulty` | `advanced` | `basic` | Run the clustering for K = 3 and for K = 5 |
| `L25_C23` | `difficulty` | `advanced` | `basic` | what are the rows of W and the columns of Z? |
| `L25_C30` | `difficulty` | `advanced` | `basic` | It centers the data by subtracting each column mean |
| `L25_C44` | `type` | `compute` | `recall` | Because the rank of the 100 x 4 matrix is 3 |
| `L25_C50` | `type` | `compute` | `recall` | Without the constraint the loss could be reduced by making w really big |

* `evidence_ok = no` in `labels.csv`: the evidence did not appear verbatim in the item. The row is kept as it was labelled; see `results/validation_report.csv`.

## Degenerate cases and resamples

- `cards80` / `difficulty`: the model's labels use a single class, so kappa is 0.0 by construction (chance agreement is already at the observed level).
- `cards80` / `needs_figure`: my labels use a single class, so kappa is 0.0 by construction (chance agreement is already at the observed level).
- `cards80` / `needs_figure`: 379 of 1000 bootstrap resamples held one class on both sides (no kappa); each was recorded as 0.0.
- `check20` / `difficulty`: 1 of 1000 bootstrap resamples held one class on both sides (no kappa); each was recorded as 0.0.
- `check20` / `needs_figure`: 119 of 1000 bootstrap resamples held one class on both sides (no kappa); each was recorded as 0.0.

## How this file was made

`src/07_agreement.py` reads the four files with `utf-8-sig`, matches rows by id (never by position), requires every hand-labelled id in `labels.csv` with the right `kind`, rejects empty or illegal label values, and writes this file and `results/agreement.csv` only when every check passes. Kappa and F1 are computed from counts, by hand; the only randomness is the bootstrap, seeded 47, one stream per set. A self-test with six hand-computed cases runs before the real computation. No model calls.

## What this file does not tell you

- **The verdict is on `all200`, not on the halves.** The mix is 60% exam items and 40% cards; the per-set rows show whether the pass survives on each kind.
- **`check20` is not a second test of v1.** I labelled those 20 with codebook v0; the model labels in `labels.csv` come from the v1 labeller, so the difference mixes my labels, the model's labels and the codebook change. `plan.md` keeps it as a separate set for that reason.
- **`needs_figure` kappa is unstable.** The hand-labelled cards are all `no` and `check20` has one `yes`, so a kappa near 0 there means "almost no variation", not "no skill". `plan.md` excludes the field from R3.
- **This is agreement, not accuracy.** There is no third labeller, so a shared mistake counts as agreement. The codebook's own §7 note that one of my check labels was wrong is one example; my label is kept frozen there on purpose.
- **No causal claim.** These are two sets of labels, not a measure of how well anyone learns.
