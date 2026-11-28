# sp25_final

- Source: `data/raw/data100/exams/sp25_final.pdf`
- SHA-256: `6F4C027578C8241223FE532346E770B7DE646F9076B4E041160C05633E40B07C`
- Pages: 19

## page 1

Data C100/200 Final
Spring 2025
Name:
Email: @berkeley.edu
Student ID:
Name and SID of the person on your left:
Name and SID of the person on your right:
Exam Room: Seat Number:
Instructions:
This exam consists of 51 points spread out over 4 questions and the Honor Code certification.
The exam must be completed in 170 minutes unless you have accommodations supported by a
DSP letter. Note that you should:
• Note that some questions have circular bubbles to select a choice. This means that you
should only select one choice. Other questions have boxes. This means you should select
all that apply. Please shade in the circle/box fully to mark your answer.
• Blank answers and incorrect answers are graded identically, so it’s in your best interest to
answer every question.
• For all coding questions, you may use commas and/or one or more function calls in each
blank.
• You MUST write your Student ID number at the top of each page.
• You should not use a calculator, scratch paper, or notes you own other than the reference
sheets distributed at the beginning of the exam.
For all Python questions, you may assume Pandas has been imported as pd, NumPy as np, the
Python RegEx library as re, matplotlib.pyplot as plt, and seaborn as sns.
Honor Code [1 Pt]:
As a member of the UC Berkeley community, I act with honesty, integrity, and respect
for others. I am the person whose name is on the exam, and I completed this exam in
accordance with the Honor Code.
Signature:
1

## page 2

Data C100/C200 Final, Page 2 of 19 SID:
This page has been intentionally left blank.

## page 3

Data C100/C200 Final, Page 3 of 19 SID:
1 Ordering Chicken Nuggets for the Table [14 Pts]
A chicken nugget fan samples nuggets from various fast food chains across Berkeley and records
the data in a DataFrame called nuggets. The columns of nuggets are:
• chain: Name of the fast food chain visited by the chicken nugget fan (type = str).
• location: Full address in Berkeley where the nugget was purchased, formatted as:
"StreetNumber StreetName, 5DigitZIPCode" (type = str).
Note : The character " " represents a single space.
• shape: Possible nugget shapes: "circle", "oval", "square", or "crown" (type =
str).
• weight: Nugget weight in ounces (type = np.float64).
The first 5 rows of nuggets are shown below:
(a) [1 Pt] The fan only purchased nuggets from fast food locations near their apartment in Berke-
ley. What type of sampling is this?
(b) Fill in the blanks to output the chain that sold the most nuggets with weight less than 0.6
ounces. Your output should be a String. There is exactly one chain with the highest count.
nuggets[__(i)__][__(ii)__].value_counts()__(iii)__
(i) [0.5 Pts] Fill in blank (i):
(ii) [0.5 Pts] Fill in blank (ii):
(iii) [0.5 Pts] Fill in blank (iii):

## page 4

Data C100/C200 Final, Page 4 of 19 SID:
The ANA (American Nugget Association) releases the expected price_per_ounce of
chicken nuggets sold at each fast food chain in a DataFrame called expected_prices.
The first 5 rows of expected_prices The first 5 rows of nuggets are shown again
are shown below: here for your convenience:
(c) Fill in the blanks to create a DataFrame with one row per chain and a column
avg_price_per_nugget, showing the average price of a single nugget at each chain,
irrespective of shape.
Hint: The average price per nugget for a given chain is the product of the average weight per
nugget in that chain and the price per ounce of nuggets from expected_prices.
# Step 1: Compute average weight for each chain.
avg_weights = nuggets____(i)____["weight"].mean()
# Step 2: Convert to DataFrame and rename the column.
avg_weights = pd.DataFrame(avg_weights).reset_index()
avg_weights = avg_weights.rename(columns={"chain" : "chain",
"weight" : "average_weight"})
# Step 3: Merge with expected prices.
merged = avg_weights.____(ii)____
# Step 4: Compute average price per nugget.
merged["avg_price_per_nugget"] = ____(iii)____
(i) [0.5 Pts] Fill in blank (i):
(ii) [1 Pt] Fill in blank (ii):
(iii) [1 Pt] Fill in blank (iii):
Reminder: The average price per nugget for a given chain is the product of the average
weight per nugget in that chain and the price per ounce of nuggets from expected_prices.

## page 5

Data C100/C200 Final, Page 5 of 19 SID:
(d) [2 Pts] The fan creates the following plot to visualize the distribution of nugget weights ag-
gregated by shape, across all chains in the sample.
Which of the following alternative plot types could be used to determine whether the distri-
bution of nugget weights is bimodal for a given shape?
⃝ True ⃝ False Overlaid histograms.
⃝ True ⃝ False Bar chart of mean weight by shape.
⃝ True ⃝ False Overlaid Kernel Density Estimates (KDEs).
⃝ True ⃝ False Stacked horizontal boxplots.
(e) [2 Pts] Fill in the blank to extract the street name from each location in the nuggets
DataFrame. Store the resulting values in a new column called street.
nuggets["street"] = nuggets["location"].str.extract(r"______")
Note 1: Each location is formatted as:
"StreetNumber StreetName, 5DigitZIPCode"
The character " " represents a single space, and you may use it in your response.
Note 2: StreetNumber contains only digits (i.e., no letters, , punctuation, or special charac-
ters). StreetNumber can start with any digit, including 0. There will always be at least one
digit in every StreetNumber.
Note 3: StreetName only contains uppercase and lowercase letters in the English alphabet and
(i.e., no numbers, punctuation, or special characters). There will always be at least one letter in
every StreetName.
Example:
• location: "123 San Pablo Ave, 94702"
• street: "San Pablo Ave"
Fill in the blank with the appropriate RegEx pattern:

## page 6

Data C100/C200 Final, Page 6 of 19 SID:
(f) The ANA publishes the expected proportion of each nugget shape sold across all restaurants
in the United States. They report these values in a DataFrame called official_data.
The first 5 rows of nuggets are shown below:
official_data is shown below:
The observed sample proportion for a given nugget shape is the number of rows in nuggets
containing that shape, divided by the total number of rows in nuggets.
Fill in the blanks to write a SQL query that returns, for each nugget shape, the difference
between its observed sample proportion and its expected_proportion.
Store this difference in a column called proportion_diff. Your output should look like
the table below:
For this SQL question, assume that duckdb is imported and nuggets and official_data
can be queried as SQL tables. Treat DataFrame names as SQL table names in your query.
WITH total AS (
SELECT ___(i)___ AS total_count
FROM nuggets),
counts AS (
SELECT ___(ii)___
FROM nuggets
GROUP BY ___(iii)___)
SELECT
c.shape,
( ___(A)___- o.expected_proportion) ___(B)___
FROM
total AS t,
counts AS c
JOIN official_data AS o
ON ___(C)___;

## page 7

Data C100/C200 Final, Page 7 of 19 SID:
(i) [0.5 Pts] Fill blank (i) such that total is a table with the total number of nuggets.
total should look like this:
(ii) [1.5 Pts] Fill blank (ii) [and (iii) in the subpart below], such that counts is
a table that groups the nuggets by shape and counts how many of each shape are in
nuggets. counts should look like this:
(iii) [0.5 Pts] Fill blank (iii) such that counts looks like the output above.
(iv) Fill blanks (A), (B), (C), such that the final output of the SQL query looks like this:
(A) [1 Pt] Fill blank (A) with an expression that computes the observed sample pro-
portion.

## page 8

Data C100/C200 Final, Page 8 of 19 SID:
(B) [0.5 Pts] Fill blank (B) to name the column of differences
proportion_diff.
(C) [1 Pt] Fill blank (C) to join relevant tables.

## page 9

Data C100/C200 Final, Page 9 of 19 SID:
2 Regula-Raising Cane’s [13.5 Pts]
Raising Cane’s plans to open in Berkeley! To estimate profits, the owner builds a linear model.
(a) [2.5 Pts] The owner collects n = 30 observations and fits an Ordinary Least Squares (OLS)
model with 29 features (e.g., foot traffic, temperature, etc.) with an intercept (30 parameters
total). The model is:
ˆ ˆ ˆ ˆ
yˆ = θ + θ x + θ x + ··· + θ x
i 0 1 i1 2 i2 29 i29
Which of the following is always true?
⃝ True ⃝ False If the design matrix columns are linearly independent, the OLS solu-
tion is unique.
⃝ True ⃝ False The sum of the residuals is 0.
⃝ True ⃝ False Adding more features (i.e., exceeding 30 parameters) yields a unique
OLS solution.
⃝ True ⃝ False With L2 regularization (λ > 0), the OLS solution is guaranteed to be
unique.
⃝ True ⃝ False With L1 regularization (λ > 0), the OLS solution is guaranteed to be
unique.
(b) [1.5 Pts] The owner selects 10 features from part (a) to build a new model, without modifying
or transforming the 10 features. The owner observes that the training error increases, but
the validation error decreases.
Which of the following must be true?
⃝ True ⃝ False The observational variance is lower relative to the model in part (a).
⃝ True ⃝ False The model (bias)2 is lower relative to the model in part (a).
⃝ True ⃝ False The model variance is lower relative to the model in part (a).
⃗
(c) To reduce model complexity, the owner computes the optimal θ by minimizing the following
regularized loss function:
⃗ ⃗ )2 ⃗
L(θ ) = (||Y − Xθ || + λg(θ )
2
⃗ ⃗
where g(θ) is a non-constant function of θ and λ ≥ 0. If the magnitude of any θ increases,
i
⃗
g(θ) will also increase.
(i) [1 pt] Which of the following options reduces model complexity?
⃝ Decreasing λ.
⃝ Increasing λ.
⃝ Changing λ has no effect on model complexity.

## page 10

Data C100/C200 Final, Page 10 of 19 SID:
⃗
(ii) [1 pt] Which g(θ) is best for feature selection (i.e., eliminating irrelevant features and
⃗
keeping useful ones)? Note: p is the total number of parameters in θ.
⃗ (cid:80)p
⃝ g(θ ) = log(θ )
i=1 i
⃗ (cid:80)p
⃝ g(θ ) = θ
i=1 i
⃗ (cid:80)p
⃝ g(θ ) = |θ |
i=1 i
⃗ (cid:80)p θ2
⃝ g(θ ) =
i=1 i
(d) [1.5 Pts] The Raising Cane’s team uses 4-fold cross-validation for hyperparameter tuning.
Which of the following is always true?
⃝ True ⃝ False Cross-validation folds are created by sampling with replacement
from the original data.
⃝ True ⃝ False Each data point is in the validation set exactly once across the 4 folds.
⃝ True ⃝ False With 4 folds, each data point is used for training exactly 4 times.
(e) As part of a market expansion, Raising Cane’s tests a custom profit forecasting model for
Berkeley, using a custom objective function to optimize predicted monthly profits.
The objective function is defined as:
n (cid:18) (cid:19)
1 (cid:88) ln(θ )
0
L(θ ,θ ) = y − − θ x + θ θ
0 1 i 1 i 0 1
n θ
0
i=1
(cid:34) (cid:35)
n −1−ln(θ0)
1 (cid:88) + θ
∇L(θ ,θ ) = θ2 1
0 1 0
n (A)
i=1
(i) [1 pt] Complete the gradient vector by calculating blank (A).
θ(0) = 1 θ(0) = 2, α = 0.5.
(ii) [2 pt] The owner initializes and and sets Given this
0 1
information, what is θ after one batch gradient descent step?
0

## page 11

Data C100/C200 Final, Page 11 of 19 SID:
(f) [2 Pts] The plots below show Gradient Descent (GD) on a quadratic loss function with a fixed
learning rate over 10 updates. The starting point is labeled with an S in the plots below.
Select all outcomes that could occur if only the learning rate increases, with the loss function
and all other gradient descent inputs unchanged.
⃝ True ⃝ False
⃝ True ⃝ False
⃝ True ⃝ False
⃝ True ⃝ False

## page 12

Data C100/C200 Final, Page 12 of 19 SID:
(g) [1 Pt] Three different training paradigms are used to optimize a model. Each runs for 5
epochs.
Paradigm Number of Data Points
Paradigm 1 (Batch GD) 120
Paradigm 2 (Mini-batch GD) 100
Paradigm 3 (Stochastic GD) 10
Which ordering correctly ranks the paradigms by total number of gradient computations
across all epochs?
Note: Paradigm 2 uses a batch size of 20.
⃝ Paradigm 1 < Paradigm 2 < Paradigm 3
⃝ Paradigm 2 < Paradigm 1 < Paradigm 3
⃝ Paradigm 3 < Paradigm 2 < Paradigm 1
⃝ Paradigm 2 < Paradigm 3 < Paradigm 1

## page 13

Data C100/C200 Final, Page 13 of 19 SID:
3 δrake vs. Kenδrick [13 Pts]
After the Kendrick vs. Drake feud, you want to answer: Who do UC Berkeley students listen to
more? You collect two independent random samples of UC Berkeley students using their Spotify
Data 100 playlist listening data:
• A sample of m students who listened to Drake more than Kendrick (Drake fans). For each
student, we record their weekly hours listening to Drake as D for i = 1,...,m.
i
• A sample of n students who listened to Kendrick more than Drake (Kendrick fans). For
each student, we record their weekly hours listening to Kendrick as K for j = 1,...,n.
j
Note: Each sampled student listens more to Kendrick or Drake. They never listen to both equally.
Assume the following:
• The Drake listening times (in hours), D , are independent and identically distributed (i.i.d.)
i
with mean µ and variance σ2 .
D D
• The Kendrick listening times (in hours), K , are i.i.d. with mean µ and variance σ2 .
j K K
• The two samples are independent of each other.
You’re interested in whether UC Berkeley students listen to Kendrick and Drake equally, so you
decide to estimate the difference in their mean listening times:
δ = µ − µ
K D
and use the estimator:
n m
1 (cid:88) 1 (cid:88)
ˆ ¯ ¯ ¯ ¯
δ = K − D, where K = K , D = D .
j i
n m
j=1 i=1
ˆ E[δ ˆ
(a) [1.5 Pts] Show that δ is an unbiased estimator for δ. In other words, prove that ] = δ.
¯ ¯
Note: K is an unbiased estimator of µ , and D is an unbiased estimator of µ . This result
K D
may be used directly in your calculations—you do not need to prove it.
ˆ σ2 σ2
(b) [1.5 Pts] Compute the variance of δ in terms of , , n, and m.
K D

## page 14

Data C100/C200 Final, Page 14 of 19 SID:
Using the estimator in part (a), you compute the difference in sample means:
ˆ ¯ ¯
δ = K − D
obs
ˆ
You estimate the variability in δ by bootstrapping the Kendrick and Drake samples. You
obs
¯ ¯
record K − D for each pair of bootstrap samples. Below is the bootstrap distribution. The
null hypothesis is µ = µ .
K D
(c) [1.5 Pts] Based on the plot, which statements are true?
ˆ
⃝ True ⃝ False δ lies in the middle 95% of the bootstrap distribution, so we would
obs
fail to reject the null hypothesis at the 0.05 significance level.
⃝ True ⃝ False The bootstrap distribution shows the variability we might expect in
¯ ¯
K − D across different random samples of the population.
⃝ True ⃝ False Because 0 is outside of the 95% confidence interval, we fail to reject
the null hypothesis at the 0.05 significance level.
(d) [2 Pts] You stand outside of Warren Hall and survey UC Berkeley students one by one,
recording 1 if they prefer Kendrick and 0 if they prefer Drake. Assume responses are in-
dependent and identically distributed (i.i.d.) with probability p = 1 of preferring Kendrick.
3
What is the probability that the fourth student surveyed is the first Kendrick fan you observe
(i.e., the first three students are Drake fans)? Show your work. You do not need to simplify
your final answer.

## page 15

Data C100/C200 Final, Page 15 of 19 SID:
You now decide to predict whether a student prefers Kendrick or Drake using design matrix X.
This matrix has two features: X (hours studied per day) and X (number of music genres the
[:,1] [:,2]
student listens to).
(e) You build a logistic regression model using X and X to predict whether a student prefers
[:,1] [:,2]
Kendrick (y = 1) or Drake (y = 0). The model uses the following parameter vector:
i i
⃗ (cid:2) (cid:3)⊤
θ = −2 2 1
and follows the standard logistic regression form.
Suppose that for a particular student s, X = 1 and X = 0.
[s,1] [s,2]
(i) [1.5 pts] Compute the probability pˆ that student s prefers Kendrick.
(ii) [0.5 pts] Using a probability threshold of 0.3, which rapper would student s be classified
as preferring?
⃝ Drake
⃝ Kendrick
⃝ On the boundary
(iii) [1.5 pts] Derive the equation of the decision boundary using a probability threshold of
0.5. Express your answer in terms of X and X .
[:,1] [:,2]
Note: You may rearrange the equation so that constants are on either side. For example,
a2 + b = 5 would receive the same credit as a2 + b − 5 = 0.

## page 16

Data C100/C200 Final, Page 16 of 19 SID:
(f) To evaluate your logistic regression model, you test it on 6 new students and compare pre-
dicted versus true preferences. Results are shown below:
Yˆ Y
Student
1 1 1
2 1 0
3 1 1
4 0 0
5 0 1
6 0 0
As a reminder, 1 indicates a preference for Kendrick, and 0 indicates a preference for Drake.
(i) [1 pt] What is the precision of the model on this data? Leave your answer as a fraction.
(ii) [2 pt] You’re considering adjusting the decision threshold of your logistic regression
model. Currently, you predict “Kendrick” if the model output is above 0.5.
Which of the following statements is true if you lower the threshold to 0.3?
⃝ True ⃝ False It is possible that the model will predict “Kendrick” less often.
⃝ True ⃝ False The model recall will stay the same or increase.
⃝ True ⃝ False It is possible that the model’s ROC-AUC will change.
⃝ True ⃝ False The precision will always stay the same or increase.

## page 17

Data C100/C200 Final, Page 17 of 19 SID:
4 Pandas’ Pandas [9.5 Pts]
You and Oski use unsupervised learning to group pandas based on their features.
(a) [2 Pts] Oski considers using Principal Component Analysis (PCA). Select all statements that
are true about PCA.
⃝ True ⃝ False PCA requires that Principal Component 2 (PC2) is orthogonal to
PC1.
⃝ True ⃝ False The latent features constructed by PCA are linear combinations of
the original features.
⃝ True ⃝ False You can compute the variance of the data in the PC1 direction using
the U and V matrices from Singular Value Decomposition (SVD).
⃝ True ⃝ False A scree plot shows the proportion of total variance captured by each
PC.
(b) Oski performs SVD on the DataFrame that contains the data about pandas, denoted X,
producing matrices U, S, and V . Due to a corrupted message, you only receive S and the
number of rows in X, which is 6.
 
10 0 0
S =  0 2 0 
0 0 0.1
(i) [0.5 pts] What is the rank of X?
(ii) [1 pt] What proportion of the total variance is captured by PC1? You do not need to
simplify your answer.
(iii) [1 pt] What is the variance of the data in the PC2 direction? You do not need to simplify
your answer.
After applying PCA, you keep the top two PCs for clustering. The scatter plot below shows each
panda as a point in the two-dimensional PC space:

## page 18

Data C100/C200 Final, Page 18 of 19 SID:
You want to explore whether meaningful clusters exist in this dataset.
(c) You use hierarchical clustering to group pandas based on their positions in the two-dimensional
PC space. Each point (labeled 1 - 6) represents a panda. Start with each panda in its own clus-
ter and use the distance between pandas to measure similarity.
Each subpart below is independent.
(i) [1 pt] After 3 steps of agglomerative clustering using single linkage, which pandas are
in the same cluster as Panda 4? Select all that apply.
□ 3 □ 5 □ 6 □ None, Panda 4 remains unmerged with other pandas.
(ii) [1 pt] After 3 steps of agglomerative clustering using complete linkage, which panda
remains in its own singleton cluster (not merged with any other panda)?
⃝ 1 ⃝ 5
⃝ 2 ⃝ 6
⃝ 3 ⃝ None; all pandas have at least one other panda in
their cluster
⃝ 4
(iii) [1 pt] How many iterations are needed to complete agglomerative clustering using av-
erage linkage so that all pandas are in one big cluster?
Number of iterations needed:
(d) [2 Pts] Which of the following statements are true about clustering?
⃝ True ⃝ False For a fixed dataset and a fixed value of K, K-means clustering always
produces the same final cluster assignments, regardless of the initial
placement of centroids.
⃝ True ⃝ False K-Means clustering always converges to the global optimum solu-
tion.
⃝ True ⃝ False K-Means optimizes the silhouette score.
⃝ True ⃝ False K-Means requires specifying the number of clusters in advance.

## page 19

Data C100/C200 Final, Page 19 of 19 SID:
You are done with the final—Congratulations!
Draw your favorite DATA 100/200 memory!
