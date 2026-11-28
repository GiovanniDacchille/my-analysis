# ds100-sp24-final

- Source: `data/raw/data100/exams/ds100-sp24-final.pdf`
- SHA-256: `288467005AA44EF6D8942A18FF3DE16531EC028BEA39345D34DF79CFBC30AF29`
- Pages: 27

## page 1

Data 100/200, Final
Spring 2024
Name:
Email: @berkeley.edu
Student ID:
Exam Classroom and Seat Number:
Name and SID of the person on your right:
Name and SID of the person on your left:
Instructions:
This exam consists of 100 points in 10 questions and the Honor Code certification. The
exam must be completed in 170 minutes unless you have accommodations supported by a
DSP letter. You must write your Student ID number at the top of each page.
Note that you should select one choice for questions with circular bubbles, and select all
that apply for questions with boxes. There is always at least one correct answer. Please
fully shade in the box/circle to mark your answer. For all math questions, please simplify
your answer. Please also show your work if there is a large box provided.
For all Python questions, you may assume Pandas has been imported as pd, NumPy
has been imported as np, the Python RegEx library has been imported as re. For SQL
questions, you may assume that a duckdb database has been connected.
Honor Code [1 Pt]:
As a member of the UC Berkeley community, I act with honesty, integrity, and respect
for others. I am the person whose name is on the exam, and I completed this exam in
accordance with the Honor Code.
Signature:
1

## page 2

Data C100/C200 Final, Page 2 of 27 SID:
This page has been intentionally left blank.

## page 3

Data C100/C200 Final, Page 3 of 27 SID:
1 #tbt [18 Pts]
Angela loves celebrating Throwback Thursday, a weekly tradition of posting old pictures on social
media. She records all of her previous social media posts in a DataFrame called pics. The first
5 rows of pics and its column descriptions are given below:
• post_id: Unique number for each post, assigned in chronological order (type = numpy.int64).
• date: The date the picture was posted. Assume only one picture can be posted per day
(type = pandas.Timestamp).
• likes: Number of likes the picture received so far (type = numpy.int64).
• day_of_week: 1 for Monday, 2 for Tuesday, etc. (type = numpy.int64).
pics.head()
(a) [2 Pts] For this part only: If 30% of the rows in pics have missing values in the date
column, what is the BEST option for dealing with these missing entries?
⃝ A. Drop all rows with missing values.
⃝ B. Impute with the mode of the date column.
⃝ C. Interpolate values using information from the rest of the DataFrame.
⃝ D. Leave the DataFrame as is.
(b) [1 Pt] In one sentence or less: What is the granularity of pics?

## page 4

Data C100/C200 Final, Page 4 of 27 SID:
(c) [2 Pts] Angela generates the following KDE curves using a Gaussian kernel. Which KDE
curve has the smallest bandwidth parameter?
A. B.
C. D.
⃝ A ⃝ C
⃝ B ⃝ D

## page 5

Data C100/C200 Final, Page 5 of 27 SID:
Angela has a second DataFrame called comments which contains all the comments left on her
pictures and the users who wrote them. The first 5 rows can be seen below:
comments.head()
(d) [3 Pts] In each comment_text, emojis are represented by combinations of alphabet char-
acters and underscores ("_") in between two colons (i.e., ":laughing_face:").
Angela creates a RegEx pattern called emoji_pattern, which she uses in the following
code snippet to generate the given output:
(i) Fill in the blank A by choosing the RegEx patterns which could be emoji_pattern.
Select all that apply.
□ A. r":([a-zA-Z_]+):"
□ B. r":(.*):"
□ C. r":(\w)+:"
□ D. r":(\w+):"
(ii) Fill in the blank B:
⃝ A. re.match
⃝ B. re.search
⃝ C. re.findall
⃝ D. str.extract

## page 6

Data C100/C200 Final, Page 6 of 27 SID:
Angela uses pd.merge to join pics and comments on the post_id column into a new
DataFrame called merged. The first few rows are shown below:
merged.head(7)
(e) [2 Pts] If pics was the left table and comments was the right table, what kind of join did
Angela use? Assume that there are no missing values in comments.
⃝ A. Inner Join ⃝ C. Right Join
⃝ B. Left Join ⃝ D. Not Enough Information
(f) [3 Pts] Using merged, write a Python statement that creates a DataFrame displaying the
number of times each comment_user commented on each day_of_week, including
rows with NaN values. Each column should represent one day_of_week and each row
should represent one comment_user. If a comment_user has never commented on a
certain day_of_week there should be a value of 0.

## page 7

Data C100/C200 Final, Page 7 of 27 SID:
The first few rows of merged are shown again here for your convenience:
merged.head(7)
(g) [5 Pts] Fill in the blanks below to create a DataFrame which displays the longest
comment_text for each comment_user, as well as the length of these comments. Do
not worry about ties.
merged["length"] = ______________________A______________________
merged.____B____.____C____[["length", "comment_text"]].____D____
(i) Fill in blank A:
(ii) Fill in blank B:
(iii) Fill in blank C:
(iv) Fill in blank D:

## page 8

Data C100/C200 Final, Page 8 of 27 SID:
2 Graduate Descent [6 Pts]
Mir wants to build a model to predict the probability that he will get into each graduate school he
applies to. He comes up with the following loss function with the corresponding gradient vector:
n
1 (cid:88) θ
0 (x2
L(θ ,θ ) = (y − − ln(θ )x + θ θ + 1))
0 1 i 1 i 0 1 i
n x
i
i=1
(cid:20)1 (cid:80)n 1 x2 (cid:21)
(− + θ + θ )
n i=1 x 1 i 1
∇ L = i
θ 1 (cid:80)n x 2
(− i + θ x + θ )
n i=1 θ1 0 i 0
(a) [4 Pts] Mir runs a stochastic gradient descent algorithm. He initializes the model’s weights as
θ(0) = 4 θ(0) = 1, x = 2
and then randomly selects the data point to perform one stochastic
0 1 i
θ θ(1) = −5.
gradient descent update. After running one iteration, Mir updates to be What
1 1
was Mir’s learning rate (α) for this update?
α =
(b) [2 Pts] Which of the following statements are true? Select all that apply.
□ A. The initial weight(s) chosen for gradient descent can impact whether it converges
to the true optimal weights.
□ B. The learning rate α can impact whether gradient descent converges to the true
optimal weights.
□ C. The choice of loss function can impact whether gradient descent converges to
the true optimal weights.
□ D. Both batch and stochastic gradient descent compute the true gradient of the loss
surface during each iteration.

## page 9

Data C100/C200 Final, Page 9 of 27 SID:
3 feat. Engineering [14 Pts]
Milad wants to use Ordinary Least Squares (OLS) to predict how many times a song was streamed
online. He collects a sample of popular songs from the 2010s in a DataFrame called song_sample.
Its column descriptions and first five rows are shown below:
• title: The song title (type = str).
• artist: The artist(s) performing the song. If there are multiple artists, all guest artists are
denoted by "feat." and separated by commas (type = str).
• genre: The genre of the song (type = str).
• streams: The number of times (in millions) the song was streamed online
(type = numpy.float64).
song_sample.head()
(a) [2 Pts] Milad posts a thread on the Spring 2024 Data 100 Ed asking students to comment
with their favorite song from the 2010s. He then uniformly and randomly selects half of the
comments and uses the corresponding songs to form song_sample.
What sampling frame is used to create song_sample?
⃝ A. All students in the Spring 2024 Data 100 Ed.
⃝ B. All students who left a comment on Milad’s Ed post.
⃝ C. All comments left under Milad’s Ed post.
⃝ D. The songs that Milad selected to form song_sample.

## page 10

Data C100/C200 Final, Page 10 of 27 SID:
(b) [6 Pts] Milad adds two columns: has_feat and num_feats to song_sample.
(i) Fill in the blank in the box below to add the column has_feat to song_sample. A
row has a value of 1 in has_feat if the artist has the substring "feat." and 0
otherwise.
song_sample["has_feat"] = ___________________________
(ii) Fill in the blank in the box below to add the column num_feats to song_sample.
This column contains the number of featured artists on each song, where each featured
artist is listed after the word "feat." and separated by commas (","). You may
assume commas are never used for any other purpose.
song_sample["num_feats"] = ___________________________
Hint: Songs that don’t have any featured artists should have a value of 0. You should
use has_feat and can assume it was implemented correctly.

## page 11

Data C100/C200 Final, Page 11 of 27 SID:
(c) [4 Pts] Milad creates a DataFrame called features and a Series called target us-
ing the code snippet below. Assume that there is no value in genre called "genre".
from sklearn.linear_model import LinearRegression
target = song_sample["streams"]
features = song_sample[["genre"]]
for curr_g in features["genre"].unique():
features[curr_g] = (features["genre"] == curr_g).astype(int)
features = features.drop("genre", axis=1)
model = LinearRegression(fit_intercept=False)
model.fit(features, target)
(i) Which of the following statements are true for this model? Select all that apply.
□ A. There is a unique optimal solution to Milad’s model.
□ B. The sum of the residuals for Milad’s model is 0.
□ C. XTX is not invertible.
□ D. Milad has performed one-hot encoding on one column.
genre, ˆ
(ii) If there are m different genres in what is the dimensionality of θ in Milad’s
model? Leave your answer in terms of m.
ˆ
Dimensionality of θ = ×
(d) [2 Pts] Which of the following are considered linear models with respect to θ? These models
are separate from the rest of the question. Select all that apply.
□ A. yˆ = θ x + θ x
1 1 2 2
□ B. yˆ = θ + θ x2
0 1 1
□ C. yˆ = θ + θ2x
1 1 1
□ D. yˆ = θ + θ θ x
0 0 1 1

## page 12

Data C100/C200 Final, Page 12 of 27 SID:
4 OLS Town Road [9 Pts]
Jessica is a cowgirl who wants to predict how much food she should give to her cows. Every day,
she records data from her cattle in a DataFrame called cows. Its column descriptions and first
five rows are shown below:
• date: The date a particular data entry was recorded (type = str).
• name: The name of a cow (type = str).
• weight: How many pounds the cow weighed that day (type = numpy.int64).
• food: How many pounds of food the cow ate that day (type = numpy.int64).
cows.head()
(a) [4 Pts] Jessica wishes to create a model to predict how much food to give her cows. She
calls the following NumPy functions and stores the outputs in the table below:
Function Call Output
np.mean(cows["weight"]) 2500
np.median(cows["weight"]) 2700
np.std(cows["weight"]) 500
np.mean(cows["food"]) 30
np.median(cows["food"]) 35
np.std(cows["food"]) 10
ˆ
For each subpart, calculate θ for the specified model.
0
ˆ
(i) What is the value of θ for a constant model which minimizes Mean Squared Error
0
(MSE)?
⃝ A. 2500 ⃝ C. 2700
⃝ B. 30 ⃝ D. 35

## page 13

Data C100/C200 Final, Page 13 of 27 SID:
(ii) The table is repeated below for your convenience:
Function Call Output
np.mean(cows["weight"]) 2500
np.median(cows["weight"]) 2700
np.std(cows["weight"]) 500
np.mean(cows["food"]) 30
np.median(cows["food"]) 35
np.std(cows["food"]) 10
ˆ
What is the value of θ for a constant model which minimizes Mean Absolute Error
0
(MAE)?
⃝ A. 2500 ⃝ C. 2700
⃝ B. 30 ⃝ D. 35
weight food ˆ
(iii) Jessica finds the correlation, r, of and to be 0.5. What is the value of θ
0
for a Simple Linear Regression (SLR) model which predicts food from weight?
ˆ
θ =
0
(b) [2 Pts] Jessica decides to use LASSO regression. If Jessica has 5 candidate values of regu-
larizer parameter λ, how many validation errors will she calculate if she runs 4-fold cross-
validation?
Answer =
(c) [2 Pts] Suppose Jessica has a design matrix X with an unknown number of rows and features
and a target variable Y which stores the data in the food column. For each subpart, pick the
best choice for each given scenario.
(i) Jessica wants to have unimportant features of X have a corresponding weight more likely
set to 0. What should Jessica do?
⃝ A. Use OLS to predict Y from X.
⃝ B. Use ridge regression to predict Y from X.
⃝ C. Use LASSO regression to predict Y from X.

## page 14

Data C100/C200 Final, Page 14 of 27 SID:
(ii) Jessica trains a model using LASSO regression and finds that the training error is low,
but the validation error is high. What should Jessica do?
⃝ A. Increase λ.
⃝ B. Decrease λ.
⃝ C. Set λ = 0.
(d) [1 Pt] Which of the following is NOT a use case for cross-validation?
⃝ A. Determining how well a model generalizes.
⃝ B. Hyperparameter tuning.
⃝ C. Selecting the degree of polynomial models.
⃝ D. Find an optimal solution when the design matrix is not full column rank.

## page 15

Data C100/C200 Final, Page 15 of 27 SID:
5 Attention is All You Need [6 Pts]
Brandon plays a weekly Mahjong tournament against his roommates and wants to analyze how
much attention he pays to each game. Assume that his attention level for each game is independent.
(a) [2 Pts] Brandon classifies each game he plays into one of two categories: High Attention and
Low Attention. The probability Brandon has high attention for each game is p.
(i) Write a simplified expression for the probability that Brandon has a high attention level
for 3 games in a row.
Probability =
(ii) Write a simplified expression for the probability that Brandon has a low attention level
for at least 1 of the first 5 games he plays?
Probability =
(b) [2 Pts] Brandon decides to use a new random variable G to model his attention levels, where
E[G] = 2 and E[G2] = 5. What is E[(G − 1)2]?
⃝ A. 1 ⃝ C. 3
⃝ B. 2 ⃝ D. None of the Above
(c) [2 Pts] Brandon adds a third category: Medium Attention. He uses the random variable S to
represent his score for a given game of Mahjong, such that:
1 1 1
S = × S + × S + × S
low medium high
4 2 4
V ar(S ) V ar(S ) V ar(S )
low medium high
800 1000 1600
Each score for each game is generated independently of one another. Given the information
from above, what is the variance of S?
V ar(S) =

## page 16

Data C100/C200 Final, Page 16 of 27 SID:
6 I Have the High Ground [6 Pts]
Ishani loves hiking and creates multiple models to predict how long it would take her to complete
a given trail. She is interested in studying the bias-variance tradeoff of these models.
(a) [2 Pts] While adding more features to one of her models, Ishani observes that the testing error
rapidly increases even though the training error decreases. Which of the following statements
are true for this scenario? Select all that apply.
□ A. The model bias increases while the variance decreases.
□ B. Increasing the regularizer parameter λ should help.
□ C. Recollecting more precise data should help.
□ D. Training the model with fewer data points should help.
(b) [2 Pts] Ishani has a model with a model risk of 32, a model variance of 8, and an observa-
tional variance of 3. Ishani adds more features to this model (without changing the number of
data points) and sees the model risk decrease from 32 down to 17.
Which of the following are reasonable values for this newer model? Select all that apply.
□ A. Model Variance: 5, Observational Variance: 2
□ B. Model Variance: 10, Observational Variance: 3
□ C. Model Variance: 15, Observational Variance: 2
□ D. Model Variance: 15, Observational Variance: 3
(c) [2 Pts] Ishani trains two models on the same data with the same features: Model A and
Model B. Information on both models is given below:
Model Bias Squared Model Variance
A 2 12
B 4 1
Which of the following statements are true? Select all that apply.
□ A. Model A will overfit more than Model B for this dataset.
□ B. If both models used LASSO Regression, Model B had the higher λ.
□ C. Model A could have used Ridge Regression with λ > 0 while Model B used
OLS.
□ D. Model B must have larger weights than Model A.

## page 17

Data C100/C200 Final, Page 17 of 27 SID:
7 SpotQL [12 Pts]
This question involves SQL databases. Where applicable, all code for this question must be written
as SQL queries.
All semester, Data 100 staff members have participated in #spotted: a game where staff members
take pictures of other staff members they run into in public. Yuerou wants to analyze the results of
this game and create the SQL table spotboard, where each row represents one of the pictures
taken. The full table and column descriptions are displayed below:
• spotter: The person who took a picture.
• caught: The person who was the subject of the picture.
• month: The month the picture was taken in.
spotboard
NOTE: There was a typo on the example tables when students took this exam. It has since been
fixed (the version you are currently viewing is correct).

## page 18

Data C100/C200 Final, Page 18 of 27 SID:
spotboard is repeated here for your convenience:
spotboard
(a) [4 Pts] Fill in the blanks to write a query showing how many times each spotter appears
in the table per month, then sorts on this number from highest to lowest. Break ties alpha-
betically by month, then the spotter’s name. Your output should match the table below:
SELECT _____________A__________________
FROM spotboard
____________________B__________________
____________________C__________________;
(i) Fill in Blank A:
(ii) Fill in Blank B:
(iii) Fill in Blank C:

## page 19

Data C100/C200 Final, Page 19 of 27 SID:
(b) [3 Pts] The output from Part (a) was stored in a table called spots. Similarly, the num-
ber of times each name appeared in the caught column per month was stored in the table
caughts. Both entire tables are shown below.
spots caughts
For each subpart, select the number of rows in the output of each query:
(i) SELECT *
FROM spots AS s
JOIN caughts AS c
ON s.spotter = c.caught AND s.month = c.month;
⃝ A. 2 ⃝ C. 4
⃝ B. 3 ⃝ D. 5
(ii) SELECT *
FROM spots AS s
LEFT JOIN caughts AS c
ON s.spotter = c.caught AND s.month = c.month;
⃝ A. 2 ⃝ C. 4
⃝ B. 3 ⃝ D. 5

## page 20

Data C100/C200 Final, Page 20 of 27 SID:
(c) [5 Pts] Yuerou aggregates the data from spots and caughts into a table called spot_stats
(full table shown below).
spot_stats
First, exclude rows where someone was never caught for a given month. Next, find the name
and difference between num_spots and num_caughts (stored in the column diff) for
everybody who was caught AT LEAST as many times as they spotted someone else. Your
output should match the table below:
SELECT __________________A__________________
FROM spot_stats
_____________________B______________________
GROUP BY name
_____________________C______________________;
(i) Fill in Blank A:
(ii) Fill in Blank B:
(iii) Fill in Blank C:

## page 21

Data C100/C200 Final, Page 21 of 27 SID:
8 Catching Telce [11 Pts]
Shiny notices that professional football player Kravis Telce plays much better when superstar
singer Saylor Twift is at his game. She collects data from a handful of games this past season,
assigning each game a label of y = 1 if Saylor Twift was in attendance and y = 0 if not.
i i
X X y
:,1 :,2
0 3 0
0 4 1
1 5 1
2 5 0
0 2 1
(a) [2 Pts] What is the maximum accuracy a logistic regression model can achieve for this dataset?
Accuracy =
(b) [4 Pts] Shiny trains a logistic regression model with an intercept term and finds the optimal
ˆ 1]T.
model parameters to be θ = [−3,1,
2
The next week, Shiny records the data point x = [x ,x ]T = [1,4]T.
new new,1 new,2
(i) What is the probability that Saylor Twift was in attendance at the game corresponding
to x ?
new
Probability =
(ii) If Saylor Twift attended the corresponding game, what is the cross-entropy loss incurred
by the model on x ?
new
Loss =

## page 22

Data C100/C200 Final, Page 22 of 27 SID:
(c) [5 Pts] The table below shows a sample of validation data and predictions.
ˆ
y P (y = 1|x )
i θ i
1 0.3
0 0.2
0 0.7
0 0.4
1 0.8
(i) What is the maximum possible recall attainable while maintaining an accuracy above
0.75? What is the range of classification thresholds that achieves this?
Recall = ; Threshold Range = ( , ]
(ii) Suppose we have 4 classification threshold values: 0, 0.25, 0.5, and 0.75. Which ROC
curve was generated by these thresholds on the above validation set?
A. B.
C. D.
⃝ A ⃝ C
⃝ B ⃝ D

## page 23

Data C100/C200 Final, Page 23 of 27 SID:
9 Is It Principle or Principal? [11 Pts]
Nikhil has a design matrix X ∈ Rn×d, where n > d and rank(X) < d. He wishes to perform
Principal Component Analysis (PCA) on X.
(a) [3 Pts] Nikhil selects 3 unique pairs of columns from X and plots them below:
(i) If Nikhil performs PCA on each pair, which pair would have the lowest reconstruction
error using its first principal component?
⃝ A. Pair A
⃝ B. Pair B
⃝ C. Pair C
⃝ D. Not enough information
(ii) Which pair likely has their first principal component pointing along the vertical axis?
⃝ A. Pair A
⃝ B. Pair B
⃝ C. Pair C
⃝ D. Not enough information
(iii) Which vector approximates the direction of the first principal component of pair B?
⃝ A. (0, 1)
⃝ B. (1, 0)
⃝ C. (0, 0)
⃝ D. (1, 1)

## page 24

Data C100/C200 Final, Page 24 of 27 SID:
(b) [2 Pts] Nikhil performs PCA and wishes to investigate the number of principal components
that may be prominent in his dataset. He generates the following scree plot:
Which of the following statements are true? Select all that apply.
□ A. The intrinsic dimension of this dataset is less than 20.
□ B. We should keep adding principal components until the explained variance stops
increasing.
□ C. We can retrieve more than half of the explained variance by the first two principal
components.
□ D. There can be a 36th principal component not depicted in this plot, accounting
for more than 10% of the variance.

## page 25

Data C100/C200 Final, Page 25 of 27 SID:
(c) [2 Pts] Nikhil plots each data point along the first two principal components. He doesn’t
remember which principal component was the first and which was the second, so he randomly
names one α and the other β.
PC α has a singular value of 48.42, while PC β has a singular value of 36.31. Which of the
following statements are true? Select all that apply.
□ A. If more data points were added, the results from PCA would never change.
□ B. α is the first PC, and β is the second PC.
□ C. α has a higher component score than β.
□ D. The dot product of PC α and PC β is greater than 0.
(d) [4 Pts] Suppose Nikhil wishes to decompose X using Singular Value Decomposition (SVD),
such that X = USV T. Which of the following observations must be correct? Select all that
apply.
Reminder: X ∈ Rn×d, where n > d and rank(X) < d.
□ A. The dimensions of U and V must be the same.
□ B. There must be at least one 0 along the diagonal of S.
□ C. S and V T are both diagonal matrices.
□ D. The singular values are arranged in non-increasing order.

## page 26

Data C100/C200 Final, Page 26 of 27 SID:
10 k-Medians [6 Pts]
Professors Norouzi and Gonzalez wish to analyze the differences between semesters in which at
least one of them taught Data 100 and semesters in which other professors taught the course.
(a) [4 Pts] Suppose the professors have a dataset with one feature, x, shown in the table below:
x 1 1 1 3 4 5 6 8
The professors want to try a new clustering method called k-Medians, which works the same
as k-Means, but with the cluster centers being located at the median of their data points
instead of the mean. They initialize 2 clusters centered at 2 and 7.
(i) After assigning each point to one of these clusters, what are the x values of points located
in the cluster centered at 7?
x values =
(ii) After the first reassignment of cluster centers in k-Medians, where are the new cluster
centers located?
Centers =
(iii) Has k-Medians clustering converged after this first iteration?
⃝ A. Yes
⃝ B. No
⃝ C. Impossible to tell
(iv) If the professor were to start over and implement hierarchical agglomerative clustering,
what are the x values of the first two clusters to merge?
x values =
(b) [2 Pts] Which of the following statements are correct? Select all that apply.
□ A. Where cluster centers are initialized for k-Means clustering can impact the final
result.
□ B. In k-Means clustering, inertia can converge to the true minimum for any starting
configuration.
□ C. In k-Means clustering, distortion can converge to the true minimum for any
starting configuration.
□ D. The choice of linkage type in agglomeration clustering can impact the final re-
sult.

## page 27

Data C100/C200 Final, Page 27 of 27 SID:
You are done with the final! Congratulations!
Use this page to draw your favorite Data 100 moment!
