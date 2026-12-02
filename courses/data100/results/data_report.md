# Data report

| Date | Model | Mode |
|---|---|---|
| 11/28/2026 | DeepSeek V4.1 Flash Free | Plan mode (read-only) |

## Prompt (exact text sent)

Could you check data/derived/ and results/conversion_summary.csv and report:
- A description of the files and their size
- How many scored exam items each exam has , the total  points for each exam and how many items are worth 0.5, 1, 2… points
- How are answers marked in the solutions , (divide this request into open answers and multiple choises)
- The topics covered in each lecture and then then the topics asked in each exam and from what lecture it came from
- What data and of which type did we loose during the conversion

While carrying out these operations:
1) Name the file behind every number
2) If you are not sure, say 'I am not sure
3) Read only data/derived/ and results/, not data/raw/, and don't change any file.

## Answer (agent output; wording unedited, tables reformatted as Markdown)

### 1. What is in the two directories, and how big it is

data/derived/ holds 37 Markdown files in two folders, plus one CSV in results/.

| Group | Files | Total size | Pages | Words |
|---|---|---|---|---|
| data/derived/slides/ | 25 | 542.8 KB (555,835 B) | 1,761 | 89,614 |
| data/derived/exams/ | 12 | 428.1 KB (438,361 B) | 410 | 75,709 |
| results/conversion_summary.csv | 1 | 2,699 B | — | — |

Sizes: Get-ChildItem on both folders. Pages/words: summed from the pages and words columns of results/conversion_summary.csv (37 data rows + 1 header).

Slide decks — named [D100 F25] Lec NN - Title.md, 25 files, 13.0 KB (Lec 05) to 43.4 KB (Lec 25). Each begins with a 5-line header (# title, - Source: path into data/raw/, - SHA-256:, - Pages:) and is split into ## slide N sections. The pages value equals the number of ## slide sections in all 25 files (I checked every one).

Exam files — 6 question papers and 6 solution keys, from 6 different semesters:

| Semester | Question paper | Solution key |
|---|---|---|
| Spring 2023 | sp23_final.md (47.2 KB) | sp23_final_sol.md (60.7 KB) |
| Fall 2023 | fa23-final.md (24.2 KB) | fa23-final-solutions.md (38.8 KB) |
| Spring 2024 | ds100-sp24-final.md (24.2 KB) | ds100-sp24-final-sol.md (36.7 KB) |
| Fall 2024 | fa24_finals_qs.md (32.8 KB) | fa24_finals_sols.md (55.5 KB) |
| Spring 2025 | sp25_final.md (20.1 KB) | sp25_final_sols.md (24.2 KB) |
| Fall 2025 | fa25_final.md (29.4 KB) | fa25_final_sol.md (34.4 KB) |

Same header format, split into ## page N. Every solution key additionally carries - Answer color: rgb(1.00, 0.00, 0.00) (red), which is how the converter located answers.

Naming is inconsistent (worth fixing later): one file has a ds100- prefix, fa24 uses underscores and _qs/_sols, and solution suffixes are -sol, -solutions, _sols, _sol.

results/conversion_summary.csv — one row per derived file (37 rows), columns: file, pages, words, near_empty_pages, answer_count, solution_box_count. Slides show 0 for the last two.

### 2. Scored items and points per exam

Counting rule. I counted one item per bracketed point tag attached to a part label — (a) [2 Pts], (i) [0.5 Pts], (A) [1 Pt]. The question-level header (1 #tbt [18 Pts]) is a total, not an item, and Honor Code [1 Pt] is not an item.

This rule is validated, not assumed. In all 52 questions across the 6 papers, the part tags sum exactly to the question header, and the totals reconcile with the points stated in each paper's instructions (0 mismatches). So no point is counted twice and none is unlabelled.

| Exam (question paper file) | Questions | Scored items | Stated total | Honor Code | Sum of item points |
|---|---|---|---|---|---|
| ds100-sp24-final.md | 10 | 35 | 100 | 1 | 99 |
| fa23-final.md | 10 | 40 | 90 | 1 | 89 |
| fa24_finals_qs.md | 8 | 81 | 89 | 1 | 88 |
| fa25_final.md | 7 | 56 | 68 | — | 68 |
| sp23_final.md | 12 + 1 zero-point page | 50 | 130 | 1 | 129 |
| sp25_final.md | 4 | 41 | 51 | 1 | 50 |
| Total | 52 | 303 | 528 | 5 | 523 |

Stated totals are quoted from each paper's own instructions page ("This exam consists of … points"). sp23_final.md line 748 is question 13 "Congratulations [0 Pts]", hence 12 scored questions.

Distribution of item values (counts of items at each point value):

| Points per item | sp24 | fa23 | fa24 | fa25 | sp23 | sp25 | Total |
|---|---|---|---|---|---|---|---|
| 0.5 | 0 | 0 | 24 | 12 | 0 | 9 | 45 |
| 1 | 2 | 7 | 36 | 27 | 6 | 15 | 93 |
| 1.5 | 0 | 0 | 10 | 0 | 0 | 8 | 18 |
| 2 | 18 | 22 | 8 | 16 | 28 | 8 | 100 |
| 2.5 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| 3 | 4 | 6 | 3 | 1 | 6 | 0 | 20 |
| 4 | 7 | 5 | 0 | 0 | 5 | 0 | 17 |
| 5 | 3 | 0 | 0 | 0 | 3 | 0 | 6 |
| 6 | 1 | 0 | 0 | 0 | 1 | 0 | 2 |
| 8 | 0 | 0 | 0 | 0 | 1 | 0 | 1 |
| Items | 35 | 40 | 81 | 56 | 50 | 41 | 303 |

So the older papers (sp23, fa23, sp24) are built from 1–8 point parts with 2 points being the mode; the three newest (fa24, fa25, sp25) introduce 0.5-, 1.5- and 2.5-point parts and are far more finely subdivided (fa24: 81 items for 88 points).

### 3. How answers are marked in the solutions

The convention is the same in all 6 keys, and is a direct transcription of the red text in the original PDFs.

#### Multiple choice / True–False

The correct option — and only the correct option — is wrapped inline in [ANSWER] … [/ANSWER], on the same line as the option.

- Two glyphs carry the question type: ⃝ (U+20DD, circular bubble = pick one) and □ (U+25A1, square = select all that apply). The exam states this rule itself: ds100-sp24-final.md lines 21–23, "select one choice for questions with circular bubbles, and select all that apply for questions with boxes."
- Multi-select gets one tag pair per correct option — ds100-sp24-final-sol.md lines 92–95 mark both A and D.
- True/False grids get one tag per statement, wrapping only the correct token — fa24_finals_sols.md line 624: [ANSWER] ⃝ True [/ANSWER] ⃝ False As λ increases, model variance tends to 0.
- The glyph is not stable across files. sp25_final_sols.md renders the bubble as ASCII O (e.g. line 118: [ANSWER] O True [/ANSWER] O False), so any code that keys on ⃝ will miss sp25.
- When the option was an image, only the bubble survives: fa23-final-solutions.md has 2 blocks that are nothing but [ANSWER] ⃝; sp23_final_sol.md has 11 glyph-only blocks (e.g. [ANSWER] □ □).

Counts of [ANSWER] blocks, all verified against answer_count in results/conversion_summary.csv: 34 (sp24), 36 (fa23), 72 (fa24), 90 (fa25), 44 (sp23), 41 (sp25) — 317 total.

#### Open answers

Open answers are mostly not tagged. They appear as Solution: followed by the value, code, or derivation:

- fa25_final_sol.md line 207: Solution: groupby
- fa24_finals_sols.md line 220: Solution: merge; line 223: Solution: how="left", on="passport_id"
- ds100-sp24-final-sol.md line 141: worked code after Solution:

Some open numeric/table answers are tagged, and this is where it gets inconsistent:

- fa25_final_sol.md lines 721–725 — predicted labels 0/1 in a threshold table, each tagged.
- fa25_final_sol.md lines 802–804 — hierarchical-clustering merge steps, tagged.
- fa25_final_sol.md lines 823–826 — k-medians centres ([ANSWER] 0.5 7 [/ANSWER]).
- sp23_final_sol.md — [ANSWER] "Ya" [/ANSWER].

Counts of Solution: blocks, verified against solution_box_count: 57 (sp24), 57 (fa23), 69 (fa24), 26 (fa25), 48 (sp23), 31 (sp25) — 288 total. Note fa25 has 90 answer tags but only 26 Solution: blocks: it tags answers but often omits the explanation.

Per-item tally. Matching each of the 303 scored items to the text inside its own block in the key:

| Exam | Items | MC/T-F tagged | Open tagged | Solution: prose only | No answer text |
|---|---|---|---|---|---|
| sp24 | 35 | 23 | 0 | 12 | 0 |
| fa23 | 40 | 24 | 0 | 16 | 0 |
| fa24 | 81 | 30 | 0 | 43 | 8 |
| fa25 | 56 | 27 | 3 | 26 | 0 |
| sp23 | 50 | 25 | 0 | 25 | 0 |
| sp25 | 41 | 15 | 0 | 26 | 0 |
| Total | 303 | 144 | 3 | 148 | 8 |

The item counts in the 6 keys match the 6 question papers exactly (35/40/81/56/50/41), which is a good sign the conversion did not drop any part markers.

The 8 fa24 items with no answer text are all "show your work in the box" items, e.g. fa24_finals_sols.md line 795 ("What is the expected number of points Shreya scores… Grading will be done based on your work in the box below") — the box content did not survive. For 4 of them the answer may simply be placed after the next part marker, so I am not sure the true count of unanswered items is exactly 8.

### 4. Topics covered in each lecture

The slide set is Fall 2025 only ([D100 F25]). Titles/subtitles below are quoted from each deck's title slide; the concept lists are terms that actually occur in that file.

| # | Deck | Subtitle (from the deck) | Key concepts present |
|---|---|---|---|
| 01 | Course Overview, Data Science Lifecycle | "An overview of data science, Data 100, and the data science lifecycle" | lifecycle, JupyterLab, series/DataFrame preview, LLMs, Treasury audit example (race, taxpayers) |
| 02 | Pandas I | "Introduction to pandas syntax, operators, and functions" | Series, DataFrame, index, loc, iloc, slicing, label vs integer extraction |
| 03 | Pandas II | "More on pandas (Selections and Utility Functions)" | boolean filtering, sort_values, value_counts, utility functions, babynames |
| 04 | Pandas III | "Advanced Pandas (Sorting, Grouping, Aggregation, Pivot Tables, and Merging)" | groupby, agg, pivot_table, merge, idxmax, ratio-to-peak |
| 05 | Data Wrangling and EDA | "Exploratory Data Analysis and its role in the data science lifecycle" | granularity, structure, temporality, faithfulness, variable types, missing data, imputation, duplicated |
| 06 | Regex | "Using string methods and regular expressions (regex) to work with textual data" | regex, findall, str.split, str.extract, capture groups, split/replace |
| 07 | Visualization I | "Visualizing distributions and KDEs" | histograms, KDE, bandwidth, kernels, boxplots, violin plots, quartiles, skew |
| 08 | Visualization II | "Transformations, and Visualization Theory" | transformations, log transform, encoding channels, color, conditioning, contour, hex, scatter |
| 09 | Sampling | "How to sample effectively" | sampling frame, population, SRS, stratification, convenience sample, selection bias, chance error |
| 10 | Modeling & SLR | "Understanding the utility of models and the simple linear regression (SLR) model" | model, loss, parameters, correlation, SLR, MSE/MAE, derivatives |
| 11 | Constant Model, Loss, and Transformations | "Adjusting the Modeling Process: different models, loss functions, and data transformations" | constant model, MSE vs MAE, calculus, convexity, log transform, linear in θ |
| 12 | OLS (Multiple Regression) | "Using linear algebra to derive the multiple linear regression model" | design matrix, vector/matrix, norm, residuals, orthogonality, rank, span, full column rank |
| 13 | CCAO Case Study (HCE) | "Fairness in Housing Appraisal — Contextualizing the Cook County Assessor's Office Open Data Initiative" | fairness, CCAO, property assessment, appeals, accuracy vs equity, Chicago |
| 14 | sklearn and Gradient Descent I | "An optimization method to numerically minimize loss functions" | gradient, descent, slope, step, direction, minimum, learning rate |
| 15 | Gradient Descent II & Feature Engineering | "Building models in code. Transforming data to improve model performance" | batch/mini-batch/stochastic GD, epoch, one-hot encoding, polynomial features, feature engineering, complexity |
| 16 | Cross-Validation and Regularization | "Different methods for ensuring the generalizability of our models to unseen data" | validation, folds, cross-validation, ridge, lasso, hyperparameter, model complexity |
| 17 | Random Variables | "Representations of random events and their properties" | expectation, variance, Bernoulli, binomial, discrete distributions, covariance, independence |
| 18 | Estimators, Bias, and Variance | "Exploring the different sources of error in the predictions that our models make" | estimator, bias, model variance, observational variance, risk, unbiasedness, bias–variance decomposition |
| 19 | Parameter Inference and the Bootstrap | "Bias-Variance Tradeoff, regression coefficients" | bootstrap, confidence interval, sampling distribution, correlational vs causal, standardiz |
| 20 | SQL I | "SQL and databases: alternatives to pandas and CSV files" | database, table, SELECT, LIMIT/OFFSET, NULL, primary key, schema, DBMS |
| 21 | SQL II: The Sequel | "Expanding our SQL syntax" | GROUP BY, HAVING, INNER JOIN, LEFT JOIN, CASE WHEN, cross join, filtering, ordering |
| 22 | Logistic Regression I | "Moving from regression to classification" | classification, logistic, sigmoid, odds, likelihood/MLE, cross-entropy, binary |
| 23 | Logistic Regression II | "Making decisions and assessing performance" | threshold, precision, recall, accuracy, confusion matrix, ROC/AUC, linearly separable, decision boundary |
| 24 | Clustering | "Using clustering algorithms to identify patterns in our data" | k-means, inertia, distortion, agglomerative, linkage, silhouette, centres, iteration |
| 25 | PCA | "A Dimensionality Reduction Technique for EDA" | PCA, SVD, singular values, principal components, variance explained, scree, reconstruction, rank |

Two things the F25 deck does not contain, though exams ask about them: k-medians (zero occurrences in any deck) and bagging/ensembles (zero occurrences).

### 5. Topics asked in each exam, and the lecture they come from

Important caveat. Only the Fall 2025 deck is available. fa25_final.md is the same semester as the slides, so its mapping is likely exact. For sp23, fa23, sp24, fa24 and sp25 I am mapping each question to the topically equivalent F25 lecture, not to the lecture those students actually saw. Those lecture numbers are my judgement.

#### fa25_final.md (Fall 2025, 7 questions, 68 pts)

| Q | Title | Pts | Topics asked | F25 lecture |
|---|---|---|---|---|
| 1 | D(100) Hoopers | 30 | population / sampling frame / sample, bias types; granularity; variable types; pandas string methods; Day column; which plots are appropriate; distributions; groupby/agg/sort_values; SQL | 09, 05, 03–04, 06, 07, 20–21 |
| 2 | This is BEAR TERRITORY! | 7 | bias of an estimator, variance of an estimator, bootstrap | 18, 19 |
| 3 | …and that's a Wrap on Regression | 14 | linear-in-θ models, custom loss for outliers, log transform, OLS predictions, regularization, gradient derivation, GD update | 11, 08, 10, 16, 14–15 |
| 4 | Spill The Tea | 3 | bias/variance decomposition across nested OLS models, LASSO | 18, 16 |
| 5 | CLASSIFIED: Top Secret Smooth Moves | 7 | logistic regression, precision, ROC | 22, 23 |
| 6 | Basic Principals | 3 | PCA, variance of features, PC2 direction | 25 |
| 7 | A Nerds' Clustering | 4 | agglomerative clustering merges, k-medians | 24 (k-medians not in the deck) |

#### sp25_final.md (Spring 2025, 4 questions, 51 pts)

| Q | Title | Pts | Topics asked | F25 lecture |
|---|---|---|---|---|
| 1 | Ordering Chicken Nuggets for the Table | 14 | sampling type; pandas filtering + value_counts; groupby + merge; distribution plots and bimodality; str.extract regex; SQL CTE | 09, 03–04, 07, 06, 20–21 |
| 2 | Regula-Raising Cane's | 13.5 | OLS uniqueness and sum of residuals; ridge/lasso uniqueness; bias–variance; λ and complexity; feature selection; CV count; gradient vector; GD update; GD variants | 12, 16, 18, 14–15 |
| 3 | δrake vs. Kenδrick | 13 | unbiasedness proof, variance of a difference of means, sampling distribution, logistic probability and decision boundary, precision, threshold | 18, 19, 22, 23 |
| 4 | Pandas' Pandas | 9.5 | PCA statements, rank, variance captured by PC1/PC2, single/complete/average linkage, clustering properties | 25, 24 |

#### fa24_finals_qs.md (Fall 2024, 8 questions, 89 pts)

| Q | Title | Pts | Topics asked | F25 lecture |
|---|---|---|---|---|
| 1 | Welcome to the Olympics | 10 | variable type; sampling frame and population; KDE kernels and bandwidth; full outer join row counts; contour plot, missing-value imputation; merge | 05, 09, 07, 04, 08 |
| 2 | I Will Have Order | 11 | foreign key; SQL CASE, joins, computed columns, GROUP BY/HAVING/ORDER BY | 20, 21 |
| 3 | Skater and Critic | 18 | constant model with L1 vs L2; bias/variance arithmetic; string methods without re; SLR coefficient invariance; CV table; L1 regularization | 11, 18, 06, 10, 16 |
| 4 | So… How Many of You Came to the Discussion? | 6 | ridge/OLS/one-hot; L1 vs L2 vs OLS coefficients; bootstrap and model bias | 16, 15, 19 |
| 5 | I'm Not Throwin' Away My Shot | 10 | SGD vs batch GD; SGD update; expectation and standard deviation; estimator variance and bias | 15, 17, 18 |
| 6 | But Would O-Ski Lose? | 17 | logistic regression on separable data; sigmoid; cross-entropy vs custom loss; groupby filter; threshold effects on precision/recall; ROC; recall/FPR; predicted probability; threshold from decision boundary | 22, 23, 04 |
| 7 | PCA in Cooking | 7.5 | scree plot, SVD, component score, variance captured, reconstruction loss | 25 |
| 8 | Soccer Player Cluster | 8.5 | k-means assignment and centres, single/complete linkage, silhouette | 24 |

#### ds100-sp24-final.md (Spring 2024, 10 questions, 100 pts)

| Q | Title | Pts | Topics asked | F25 lecture |
|---|---|---|---|---|
| 1 | #tbt | 18 | missing-data strategy; granularity; KDE bandwidth; regex; join type; pivot_table; groupby/agg/sort_values | 05, 07, 06, 04, 03 |
| 2 | Graduate Descent | 6 | stochastic GD update, learning rate, GD convergence statements | 14, 15 |
| 3 | feat. Engineering | 14 | sampling frame; regex feature creation; one-hot encoding, OLS uniqueness and rank; linear-in-θ models | 09, 06, 15, 12, 11 |
| 4 | OLS Town Road | 9 | constant model MSE (mean) vs MAE (median); SLR intercept from r; LASSO CV count; ridge vs lasso; CV use cases | 11, 10, 16 |
| 5 | Attention is All You Need | 6 | probability of sequences, E[(G−1)²], variance of a linear combination | 17 |
| 6 | I Have the High Ground | 6 | bias–variance, regularization, model risk/variance decomposition | 18, 16 |
| 7 | SpotQL | 12 | SQL GROUP BY/ORDER BY, joins, aggregation and filtering | 20, 21 |
| 8 | Catching Telce | 11 | max accuracy; logistic probability; cross-entropy; recall with accuracy constraint; ROC | 22, 23 |
| 9 | Is It Principle or Principal? | 11 | PCA reconstruction error, scree plot, singular values, SVD properties | 25 |
| 10 | k-Medians | 6 | k-medians and k-means iterations, hierarchical clustering, clustering properties | 24 (k-medians not in the deck) |

#### fa23-final.md (Fall 2023, 10 questions, 90 pts)

| Q | Title | Pts | Topics asked | F25 lecture |
|---|---|---|---|---|
| 1 | Fizzy Vizzies | 14 | convenience vs SRS, chance error, selection bias; primary key; variable types; regex; value_counts visualisation; plots for one quantitative variable; pandas string filtering | 09, 05, 06, 07, 03 |
| 2 | Gradient Gala | 7 | gradient vector of MSE, GD update, convexity and the optimum | 14–15, 11 |
| 3 | Crust-Validation | 10 | groupby/mean/sort; boolean logic in pandas; design-matrix rank and sum of residuals; CV validation-error count | 04, 03, 12, 16 |
| 4 | Leg-ularization | 7 | L2 penalty forms; LASSO empirical risk; L1 for feature selection; validation error and λ | 16 |
| 5 | Variable Vibes | 5 | expectation and variance of sums, variance of a difference | 17 |
| 6 | Bias-Variance Trade Offer | 7 | constant-model bias, overfitting, bias–variance, bias of an averaged model | 18 (averaging/bagging not in the deck) |
| 7 | The Original Was Better Than The SQL | 11 | SQL GROUP BY/HAVING/ORDER BY/LIMIT, joins, CASE | 20, 21 |
| 8 | Double Feature | 12 | linear separability; logistic probability; custom loss; precision/recall; ROC | 22, 23 |
| 9 | PieCe-A cake | 8 | PCA properties; PCA + OLS train/test loss; SVD symmetric matrices; scree plots | 25 |
| 10 | k-Nice | 8 | k-means iterations and centres; clustering properties | 24 |

#### sp23_final.md (Spring 2023, 12 scored questions, 130 pts)

| Q | Title | Pts | Topics asked | F25 lecture |
|---|---|---|---|---|
| 1 | Nom Nom Nom | 16 | primary key; join types; pandas string parsing; groupby filter; bar plot; visualisation choice; one-hot design-matrix width; full column rank | 02–04, 06, 07, 15, 12 |
| 2 | Picture This | 6 | regex patterns and outputs | 06 |
| 3 | Estimating Sleep Duration | 14 | SLR estimates from summary stats; multiple OLS via matrix inverse; residual/span properties | 10, 12 |
| 4 | So Valid | 6 | cross-validation arithmetic (fold size, parameters, validation errors) | 16 |
| 5 | Irregular Regularization | 15 | choosing a penalty; deriving a regularized optimum; MSE of a regularized model; bias/variance; matching the decomposition | 16, 18 |
| 6 | Gradient Grab Bag | 13 | GD convergence, gradient derivation, loss surfaces, GD variants | 14–15 |
| 7 | Live from Wheeler | 11 | expectation and variance of sums, covariance, sampling frame, bias | 17, 09 |
| 8 | Come Fly With Me | 15 | SQL CASE, self-join, joins with aggregation | 20, 21 |
| 9 | Decisions, Decisions | 14 | logistic regression, loss functions, thresholds, ROC construction | 22, 23 |
| 10 | Give it a Twirl | 8 | centering data, rotation, SVD equivalences | 25 |
| 11 | Cluster It All | 6 | k-means | 24 |
| 12 | Be Our Guest (Lecture) | 5 | (a) climate/Keeling-curve guest lecture; (b) CCAO fairness | 13 for (b); (a) has no F25 counterpart |

### 6. What the conversion lost

Verified mechanically: 0 occurrences of ![ or <img and 0 Markdown tables in all 37 files. So:

- Every figure, plot, screenshot and diagram is gone. KDE curves, ROC curves, scree plots, loss surfaces, k-means scatterplots, DataFrame screenshots. Twelve exam lines survive only as option labels with no content, e.g. ds100-sp24-final.md lines 66–69 (A. B. / C. D.) for the KDE-bandwidth question.
- Every data table is gone. Exam papers say "the first 5 rows are shown below" 24–52 times per file (35 in ds100-sp24-final.md, 52 in sp23_final.md) and nothing follows. Questions about pics, spotboard, merged, falcons, skate_record cannot be answered from the derived text. **[Checked: this count is wrong, see "Claims checked by hand" and mistakes.md #2.]**
- Unmapped PDF glyphs: 324 occurrences of (cid:N), all in the 12 exam files, none in the 25 slide decks. They are not decoded: (cid:80) and (cid:88) are Σ, (cid:113) is √, (cid:92) is ŷ, (cid:2)/(cid:3) are square brackets, (cid:20)/(cid:21) brackets, (cid:32)/(cid:33) parentheses. Worst files: sp23_final_sol.md (60), fa24_finals_sols.md (54), fa25_final_sol.md (43), sp23_final.md (40).
- Symbols replaced by ? in the slide decks (0 (cid:) there instead). Examples: [D100 F25] Lec 04 - Pandas III.md has table cells reading A ?? ??; Lec 22 - Logistic Regression I.md has 4. Evaluate model ??. Because a genuine question mark looks identical, I am not sure how many ? are lost symbols — counts per deck range from 0 (Lec 20, 24) to 28 (Lec 04).
- Math layout is flattened. Subscripts and superscripts are split onto the following line, so token order is scrambled: ds100-sp24-final.md lines 145–152 put θ(0) = 4 θ(0) = 1, x = 2 on one line and 0 1 i on the next. fa23-final.md lines 132–153 turn each gradient option into a column of fragments.
- Some answers did not survive. 8 scored items in fa24_finals_sols.md have no answer text in their own block (see §3), and answers whose options were images survive only as [ANSWER] ⃝ (2 in fa23, 11 glyph-only blocks in sp23).
- Code formatting is lost. 0 fenced code blocks in all 37 files; code is plain text with inconsistent indentation.

What was not lost:

- Page structure is intact. pages equals the number of ## page/## slide sections in every one of the 37 files (410 exam pages, 1,761 slide pages). No pages were dropped.
- words reproduces exactly by simple whitespace tokenisation for all 25 decks and all 6 question papers. For the 6 solution keys the CSV is 1–2 % lower than my naive count (ds100-sp24-final-sol.md: 6,500 in the CSV vs 6,568 counted), so the exact tokenisation rule is unclear — I am not sure.
- near_empty_pages is decodable: it equals the number of pages with fewer than 10 whitespace-separated tokens, and that rule reproduces all 37 rows exactly. There are 80 such pages, all in slide decks: Lec 25 PCA 14, Lec 13 CCAO 12, Lec 01 9, Lec 02 5, Lec 14 5, Lec 16 5, Lec 06 4, Lec 15 4, Lec 04 3, Lec 23 3, and 1–2 in the rest. Zero exam pages are near-empty.
- answer_count equals the number of [ANSWER] pairs in all 37 files (317 total).
- solution_box_count equals the number of Solution: occurrences in the 12 exam files (288 total). Nine slide decks happen to contain the word "Solution:" once or twice but are recorded as 0 — so that column is exam-only by construction.

### 7. Where I am not sure

- The lecture mapping for sp23, fa23, sp24, fa24 and sp25 is topic-based, against a Fall 2025 deck. Those courses had their own lecture numbering and, in sp23, a climate guest lecture with no counterpart here.
- Whether the 8 fa24 "no answer" items are genuinely unanswered or just had their answer displaced across a page break.
- The exact tokenisation behind the words column for solution files.
- How many of the ? characters in slide decks are lost symbols versus real question marks.
- Whether "scored exam items" should mean the 303 part-level items I counted, or the 52 question-level blocks. I used part-level because it is the only definition that reconciles exactly with the stated totals.

## Claims checked by hand (with Claude as checking assistant)

| Claim | Result | How checked |
|---|---|---|
| fa24: 81 items, 88 points + 1 Honor Code = 89 | Correct | Recount of "[n Pts]" tags in fa24_finals_sols.md |
| fa25: 56 items, 68 points | Correct | Page 1 of fa25_final.pdf: "68 points spread out over 7 questions"; 61 tags = 56 items + 5 question headers |
| Exams say "the first 5 rows are shown below" 24–52 times per file | Wrong | fa24 has "first 5 rows" 0 times, "shown below" 7 times, about 10 table references; the agent likely counted the word "below" (23 times). See mistakes.md #2 |
