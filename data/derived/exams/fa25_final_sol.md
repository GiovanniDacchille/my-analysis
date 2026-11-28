# fa25_final_sol

- Source: `data/raw/data100/exams/fa25_final_sol.pdf`
- SHA-256: `B403F12E2B78ADA90ACD60AACF67918C721356C39CC95EE3D212E12E9A1A91CA`
- Pages: 32
- Answer color: `rgb(1.00, 0.00, 0.00)`

## page 1

Data C100/200 - Final
Fall 2025
Write your name BIG and clearly:
Email: @berkeley.edu
Student ID:
Name and SID of the person on your left:
Name and SID of the person on your right:
Exam Room: Seat Number:
Instructions:
This exam consists of 68 points spread out over 7 questions. The exam must be completed in 170
minutes unless you have accommodations supported by a DSP letter.
• Note that some questions have circular bubbles to select a choice. Please shade in the circle
fully to mark your answer.
• Write clearly and legibly. We reserve the right to withhold points from answers that are
very difficult to read.
• Blank answers and incorrect answers are graded identically, so it’s in your best interest to
answer every question.
• You MUST write your Student ID number at the top of each page.
• You should not use a calculator, scratch paper, or notes you own other than the reference
sheets distributed at the beginning of the exam.
For all Python questions, you may assume Pandas has been imported as pd, NumPy as np, the
Python RegEx library as re, matplotlib.pyplot as plt, and seaborn as sns.
Honor Code:
As a member of the UC Berkeley community, I act with honesty, integrity, and respect
for others. I am the person whose name is on the exam, and I completed this exam in
accordance with the Honor Code.
Signature:
1

## page 2

Data C100/C200 Final, Page 2 of 32 SID:
This page has been intentionally left blank.

## page 3

Data C100/C200 Final, Page 3 of 32 SID:
1 D(100) Hoopers [30 Pts]
Jake has been having a rough semester in intramural (IM) basketball. To gain a competitive ad-
vantage, he wants to understand the performance of other IM basketball teams during the Fall
2025 semester. So, he sends a survey to the team captain of each IM basketball team that
registered to play during the Fall 2025 semester at UC Berkeley.
Jake collects and stores the survey results in a DataFrame called survey. Here are the columns
of survey:
• Team: the unique name of the team (type = String)
• Captain: the name of the team captain that completed the survey (type = String)
• Total Points: the total points scored by the team throughout the semester (type = int)
• Day: the day of the week that the team plays (type = String)
The first five rows of survey are shown below:
(a) Answer the following questions about Jake’s survey.
(i) [1 Pt] What is the population of interest in Jake’s survey?
⃝ All IM sport captains who registered their team during Fall 2025
[ANSWER] ⃝ Basketball IM team captains who registered their team during Fall 2025. [/ANSWER]
⃝ Basketball IM team captains who registered their team during Fall 2025 AND
who responded to Jake’s survey.
⃝ Basketball IM team captains who registered their team during any semester
(ii) [1 Pt] What is the sampling frame of Jake’s survey?
⃝ All IM sport captains who registered their team during Fall 2025
[ANSWER] ⃝ Basketball IM team captains who registered their team during Fall 2025. [/ANSWER]
⃝ Basketball IM team captains who registered their team during Fall 2025 AND
who responded to Jake’s survey.
⃝ Basketball IM team captains who registered their team during any semester

## page 4

Data C100/C200 Final, Page 4 of 32 SID:
(iii) [1 Pt] What is the sample in Jake’s survey?
⃝ All IM sport captains who registered their team during Fall 2025
⃝ Basketball IM team captains who registered their team during Fall 2025.
[ANSWER]
⃝ Basketball IM team captains who registered their team during Fall 2025
AND who responded to Jake’s survey.
[/ANSWER]
⃝ Basketball IM team captains who registered their team during any semester
(iv) [1 Pt] Which of the following statements about Jake’s survey is true?
⃝ True [ANSWER] ⃝ False [/ANSWER] Jake only surveyed captains who registered for the Fall 2025
semester, and no one from a prior semester, so there is selection bias.
[ANSWER] ⃝ True [/ANSWER] ⃝ False If some team captains exaggerate their team’s achievements, there is
response bias.
[ANSWER] ⃝ True [/ANSWER] ⃝ False If some team captains decide not to complete the survey, there is
non-response bias.
[ANSWER] ⃝ True [/ANSWER] ⃝ False If all Fall 2025 IM basketball team captains complete the survey,
there is no chance error introduced from sampling.

## page 5

Data C100/C200 Final, Page 5 of 32 SID:
(b) Jake looks for other sources of information about IM basketball. He finds a DataFrame,
called basketball, that contains information on all UC Berkeley IM Basketball teams that
have registered from 2020 to the present.
Here are the columns of basketball:
• Team: the name of the team. Teams can only play during one semester. Team names
are unique across semesters. (type = String)
• Players: the number of players in the team (type = int)
• Total Points: the total points scored by the team (type = int)
• Team Description: A description of the team. (type = String)
The first five rows of basketball are shown below:
(i) [1 Pt] What is the granularity of basketball? Answer in at most one sentence.
Solution:
Each row represents a team that registered for IM basketball in any semester since
2020.
(ii) [2 Pts] What is the variable type of the column Total Points?
⃝ Qualitative Nominal
⃝ Qualitative Ordinal
[ANSWER] ⃝ Quantitative [/ANSWER]
(iii) [1 Pt] What is the variable type of the column Team?
[ANSWER] ⃝ Qualitative Nominal [/ANSWER]
⃝ Qualitative Ordinal
⃝ Quantitative

## page 6

Data C100/C200 Final, Page 6 of 32 SID:
(iv) [2 Pts] Jake creates a new Semester column that contains the semester mentioned in
the Team Description column. Jake writes the following skeleton code:
basketball['Semester'] =
basketball['Team Description'].str.extract(__(iv)__)
Which of the following regex patterns correctly fills the blank (iv) to create the Semester
column? For example, your chosen regex pattern should extract the text "Fall 2025"
from the example below:
"D(100) Hoopers played during the Fall 2025 semester on Monday"
Note: The special character refers to a single space.
Assumptions: All entries in the Team Description column follow the format be-
low. No team name contains the words Spring or Fall. IM basketball does not
happen during the summer semester.
{Team_Name} played during the {Fall/Spring} {Year} semester on {Day}
⃝ True [ANSWER] ⃝ False [/ANSWER] r"([FallSpring] \d+)"
⃝ True [ANSWER] ⃝ False [/ANSWER] r"(Fall|Spring)\s\d{4}"
[ANSWER] ⃝ True [/ANSWER] ⃝ False r"during the (\w{,6} \d{4}) semester"
[ANSWER] ⃝ True [/ANSWER] ⃝ False r"(Fall \d*|Spring \d*)"
(v) [2 Pts] Assume that the Semester column has been correctly added to basketball.
Write code that outputs the proportion of rows in basketball that refer to a team
registered in Fall 2025. Your code can return a DataFrame with one row, a Series
with one element, or a single number.
Solution:
basketball[basketball['Semester'] == 'Fall 2025']
.shape[0] / basketball.shape[0]

## page 7

Data C100/C200 Final, Page 7 of 32 SID:
The first five rows of basketball are shown below:
(vi) [1 Pt] Jake creates a new Day column with the day of the week that each team played.
Jake writes the following skeleton code:
basketball['Day'] =
basketball['Team Description'].str.extract(r"__(v)__")
Write a regex pattern that correctly fills the blank (v) to create the Day column. For
example, your chosen regex pattern should extract the text "Monday" from this text:
"D(100) Hoopers played during the Fall 2025 semester on Monday"
Assumptions: All entries in the Team Description column follow the format below.
No team name contains the words Spring or Fall. IM basketball does not happen
during the summer semester.
{Team_Name} played during the {Fall/Spring} {Year} semester on {Day}
Write your regex pattern in the box below. Hint: Make sure your regex works for all
cases. For example, consider the team name “Winners on Wednesday”.
Solution: (\w+$)
(vii) [1 Pt] Suppose Jake correctly creates the Day column described in the previous question.
Jake wants to know which days of the week have the most teams playing. Which of the
following line(s) of code returns a Series with the number of teams that have played
during each day, across all semesters in basketball?
[ANSWER] ⃝ True [/ANSWER] ⃝ False basketball[’Day’].value_counts()
[ANSWER] ⃝ True [/ANSWER] ⃝ False basketball.groupby(’Day’)[’Team’].size()
⃝ True [ANSWER] ⃝ False [/ANSWER] basketball.groupby(’Team’)[’Day’].size()
[ANSWER] ⃝ True [/ANSWER] ⃝ False basketball.groupby(’Day’).size()

## page 8

Data C100/C200 Final, Page 8 of 32 SID:
The first five rows of the unmodified basketball DataFrame are shown below:
(viii) [2 Pts] Jake wants to visualize the frequency of each unique value of the Semester
column. Recall that the Semester column was created in a previous part. Which of
the following are appropriate visualizations?
⃝ True [ANSWER] ⃝ False [/ANSWER] Histogram
⃝ True [ANSWER] ⃝ False [/ANSWER] Box plot
⃝ True [ANSWER] ⃝ False [/ANSWER] Scatter plot
[ANSWER] ⃝ True [/ANSWER] ⃝ False Bar plot
⃝ True [ANSWER] ⃝ False [/ANSWER] KDE plot
⃝ True [ANSWER] ⃝ False [/ANSWER] Hex plot
(ix) [2 Pts] Jake also wants to look at the distribution of the values in the Total Points
column. Which of the following are appropriate visualizations?
[ANSWER] ⃝ True [/ANSWER] ⃝ False Histogram
[ANSWER] ⃝ True [/ANSWER] ⃝ False Box plot
⃝ True [ANSWER] ⃝ False [/ANSWER] Scatter plot
⃝ True [ANSWER] ⃝ False [/ANSWER] Bar plot
[ANSWER] ⃝ True [/ANSWER] ⃝ False KDE plot
⃝ True [ANSWER] ⃝ False [/ANSWER] Hex plot

## page 9

Data C100/C200 Final, Page 9 of 32 SID:
(c) Jake wants to figure out which day of the week is the easiest day to compete. He thinks that
the easiest day is the day with the lowest average Total Points scored across all teams.
Complete the code below to return a DataFrame that has the average Total Points
for each Day sorted in ascending order of the average Total Points.
basketball.____(i)____(____(ii)____)[["Total Points"]]
.agg(____(iii)____).____(iv)____(____(v)____)
(i) [1 Pt] Fill in blank (i):
Solution: groupby
(ii) [1 Pt] Fill in blank (ii):
Solution: "Day"
(iii) [1 Pt] Fill in blank (iii):
Solution: "mean" or np.mean
(iv) [1 Pt] Fill in blank (iv):
Solution: sort_values
(v) [1 Pt] Fill in blank (v):
Solution: "Total Points"

## page 10

Data C100/C200 Final, Page 10 of 32 SID:
(d) Willy wants to see how Berkeley IM sports compare to IM sports at other UC campuses. He
finds a public SQL Database with all the IM teams across all UC campuses since 2020. The
database contains a table teams. Here are the columns of teams:
• team_id: the primary key of the table (type = int)
• team_name: the name of the team. At each UC campus, teams can only play for
one semester and team names are unique across semesters. But, team names are not
necessarily unique across UC campuses. (type = String)
• uc_campus: the UC Campus that the team is from (type = String)
• semester: the semester that this team played. You can assume that all UC campuses
have only the Fall and Spring semester for IM sports (type = String)
• sport: the sport that this team played (type = String)
• players: the number of players in the team (type = int)
The first five rows of teams are shown below:
Write an SQL query that returns a table with the number of IM basketball teams at each UC
campus, sorted by the number of IM basketball teams in descending order. There should be
two columns (uc_campus and num_teams).
Fill in the blanks below. Assume that duckdb is imported and teams can be queried as an
SQL table.
SELECT ____(i)____
FROM teams
WHERE ____(ii)____
GROUP BY ____(iii)____
ORDER BY ____(iv)____;
(i) [1 Pt] Fill in blank (i):
Solution: teams.uc_campus, COUNT(*) AS num_teams

## page 11

Data C100/C200 Final, Page 11 of 32 SID:
(ii) [0.5 Pts] Fill in blank (ii):
Solution: teams.sport = ’Basketball’
(iii) [0.5 Pts] Fill in blank (iii):
Solution: teams.uc_campus
(iv) [0.5 Pts] Fill in blank (iv):
Solution: num_teams DESC
(or COUNT(*) DESC)

## page 12

Data C100/C200 Final, Page 12 of 32 SID:
(e) The database also contains a table called results that summarizes the performances of
these teams.
Here are the columns of results:
• result_id: the primary key of the table (type = int)
• team_id: a foreign key referring to the team_id in the teams table (type = int)
• points_scored: the amount of points the team scored for that game (type = int).
The first five rows of results are shown below:
Willy wants to determine which UC campus has the weakest IM Basketball teams. Help Willy
write an SQL query that returns a table with the following conditions:
1. Each row of the table has the name of a UC Campus and the sum of all points scored
across all games played at that UC Campus that meet the conditions in (2). The name of
the columns should be uc_campus and total_points, respectively.
2. The table should only include UC campuses where the average points scored by each
team in every game is at least 25. The table should only include points scored by IM
Basketball teams (i.e., no other sports).
3. The table should be ordered by total_points in ascending order.
Here’s teams again, for reference:

## page 13

Data C100/C200 Final, Page 13 of 32 SID:
Fill in the blanks below. Assume that duckdb is imported and teams and results can be
queried as SQL tables.
SELECT ____(i)____
FROM teams AS t
INNER JOIN results AS r
ON ____(ii)____
WHERE ____(iii)____
GROUP BY ____(iv)____
HAVING ____(v)____
ORDER BY ____(vi)____;
(i) [1 Pt] Fill in blank (i):
Solution: t.uc_campus, SUM(r.points_scored) AS total_points
(ii) [0.5 Pts] Fill in blank (ii):
Solution: t.team_id = r.team_id
(iii) [0.5 Pts] Fill in blank (iii):
Solution: t.sport = ’Basketball’
(iv) [0.5 Pts] Fill in blank (iv):
Solution: t.uc_campus
(v) [1 Pt] Fill in blank (v):
Solution: AVG(r.points_scored) >= 25
(vi) [1 Pt] Fill in blank (vi):
Solution: SUM(r.points_scored) ASC or total_points ASC

## page 14

Data C100/C200 Final, Page 14 of 32 SID:
2 This is BEAR TERRITORY! [7 Points]
A team of researchers is studying the football game attendance of UC Berkeley students. In the
study, the team collects a simple random sample of 100 students from all UC Berkeley students.
The team collects the following data for each student:
• X : The number of home football games attended by student i, for i = 1,2,...,100.
i
For the purposes of this question, you can assume that the X ’s are independent and identically
i
distributed. The researchers use X ...X to estimate properties of the distribution of the number
1 100
of home football games attended by all UC Berkeley students.
(a) We define an estimator αˆ, which is the sample mean:
100
1 (cid:88)
αˆ = X .
i
100
i=1
Let α = E[X ] be the true average number of home games attended by UC Berkeley students.
i
(i) [2 Pts] Calculate Bias(αˆ). Your answer can be in terms of α. Show your work.
Recall: Bias(αˆ) = E[αˆ] − α.
Solution: We are given the estimator
100
1 (cid:88)
αˆ = X ,
i
100
i=1
and we are told that each X has population mean E[X ] = α.
i i
Bias(αˆ) = E[αˆ] − α.
(cid:32) (cid:33)
100 100
1 (cid:88) 1 (cid:88) 1
E[αˆ] = E X = E[X ] = · (100α) = α.
i i
100 100 100
i=1 i=1
Thus, the bias is
Bias(αˆ) = E[αˆ] − α = α − α = 0.
Bias(αˆ) = 0

## page 15

Data C100/C200 Final, Page 15 of 32 SID:
Now suppose that
Var(X ) = σ2 for all i = 1,2,...,100.
i
Recall that our estimator is
100
1 (cid:88)
αˆ = X .
i
100
i=1
(ii) [2 Pts] Calculate Var(αˆ). Your answer can be in terms of σ2. Show your work.
Solution: We have
100
1 (cid:88)
αˆ = X .
i
100
i=1
Using the properties of variance and the fact that the X ’s are independent:
i
(cid:32) (cid:33)
100 (cid:18) (cid:19)2 100
1 (cid:88) 1 (cid:88)
Var(αˆ) = Var X = Var(X ).
i i
100 100
i=1 i=1
Since each Var(X ) = σ2,
i
(cid:18) (cid:19)2 σ2
1
Var(αˆ) = · 100σ2 = .
100 100
σ2
Var(αˆ) =
100

## page 16

Data C100/C200 Final, Page 16 of 32 SID:
(b) Answer the following questions about bootstrapping. Assume that we are bootstrapping from
the sample of 100 students in the previous problem.
(i) [0.5 Pts] The main purpose of bootstrapping is to estimate the average of the data points
in the original sample of 100 students.
⃝ True [ANSWER] ⃝ False [/ANSWER]
(ii) [0.5 Pts] The main purpose of bootstrapping is to estimate the variance of the data
points in the original sample of 100 students.
⃝ True [ANSWER] ⃝ False [/ANSWER]
(iii) [0.5 Pts] To generate a bootstrapped confidence interval of the sample mean using
10,000 bootstrapped samples of size 100, we must calculate the variance of the 100 data
points in each of the 10,000 bootstrapped samples. So, we calculate 10,000 synthetic
values of the sample variance.
⃝ True [ANSWER] ⃝ False [/ANSWER]
(iv) [0.5 Pts] Suppose we increase the number of bootstrap samples from 10,000 to 100,000,
with no changes to our original sample. It is very likely that this action will substantially
reduce the width of a bootstrapped confidence interval of the average number of games
attended by UC Berkeley students.
⃝ True [ANSWER] ⃝ False [/ANSWER]
(v) [0.5 Pts] Suppose we construct the bootstrap distribution of the median number of
games attended by UC Berkeley students. We generate 10,000 bootstrap samples of size
100. This distribution would almost certainly be approximately symmetric.
[ANSWER] ⃝ True [/ANSWER] ⃝ False
(vi) [0.5 Pts] Suppose we construct the bootstrap distribution of the maximum number of
games attended by any UC Berkeley student. We generate 10,000 bootstrap samples of
size 100. This distribution would almost certainly be approximately symmetric.
⃝ True [ANSWER] ⃝ False [/ANSWER]

## page 17

Data C100/C200 Final, Page 17 of 32 SID:
3 ...and that’s a Wrap on Regression [14 Pts]
Rohan has only one Spotify playlist that is 67 (?!) hours long! Despite this, Sarika has reason to
believe that Rohan has been fabricating his 2025 Spotify Wrapped! Sarika decides that she wants
to predict the number of minutes that Rohan actually listened to music each day. To do this, she
uses data that Rohan’s roommates collected throughout the Fall semester. She combines the data
into the spotify_stats DataFrame. The columns of spotify_stats are:
• mins_assignments: Minutes spent completing assignments per day (type = float)
• temperature: Daily high temperature (degrees Fahrenheit) in Berkeley (type = int)
• hrs_slept: Hours spent sleeping each night (type = float)
• genre: Genre that Rohan planned to listen to today (one of: R&B, Pop, Lo-Fi, Orchestral,
Indie) (type = String)
• minutes_listened: Minutes spent listening to music on Spotify (type = float)
The first five rows of spotify_stats are shown below:
(a) [3 Pts] Sarika considers several candidate models for predicting Rohan’s listening time. Which
⃗
of the following models are linear in θ?
[ANSWER] ⃝ True [/ANSWER] ⃝ False y = θ
0
⃝ True [ANSWER] ⃝ False [/ANSWER] y = θ + θ θ x
0 1 2 1
[ANSWER] ⃝ True [/ANSWER] ⃝ False y = θ + θ x2
0 1 1
[ANSWER] ⃝ True [/ANSWER] ⃝ False y = θ + θ sin(x )
0 1 1
⃝ True [ANSWER] ⃝ False [/ANSWER] y = θ + sin(θ )x
0 1 1
⃝ True [ANSWER] ⃝ False [/ANSWER] y = θ + θ log(x ) + (θ )2x
0 1 1 2 2

## page 18

Data C100/C200 Final, Page 18 of 32 SID:
(b) [2 Pts] Sarika notices that Rohan didn’t listen to Spotify at all on several days. These low-
valued outliers cause her original model to underpredict the minutes listened. She aims to
design a custom loss function that helps address this issue.
Assume Sarika uses this model:
y = θ + θ x + θ x + θ x
0 1 1 2 2 3 3
Which of these loss functions would do the best job of minimizing the effect of outliers on
the fitted model parameters?
1 (cid:80)n
⃝ L(y, yˆ) = (y − yˆ)
n i=1 i i
[ANSWER]
1 (cid:80)n
⃝ L(y, yˆ) = |y − yˆ|
n i=1 i i
[/ANSWER]
1 (cid:80)n yˆ)2
⃝ L(y, yˆ) = (y −
n i=1 i i
1 (cid:80)n yˆ)4
⃝ L(y, yˆ) = (y −
n i=1 i i
(c) Sarika decides to one-hot encode the genre column. When she tries to compute the optimal
OLS parameters for her model via the normal equation, she is unable to get a unique solution!
(i) [2 Pts] Which of the following statements could explain why this happened?
[ANSWER] ⃝ True [/ANSWER] ⃝ False The matrix X does not have full column rank. So, its columns are
linearly dependent.
[ANSWER] ⃝ True [/ANSWER] ⃝ False In the design matrix, Sarika included a bias column and did not re-
move a reference category from the one-hot encoded columns.
[ANSWER] ⃝ True [/ANSWER] ⃝ False There is perfect multicollinearity in the features.
⃝ True [ANSWER] ⃝ False [/ANSWER] The dataset has more rows than columns, so the design matrix is not
full column rank.
⃝ True [ANSWER] ⃝ False [/ANSWER] The matrix XTX is invertible, but the dataset is noisy, so there are
many possible OLS solutions.
(ii) [1 Pt] After fixing the issue in the previous part, Sarika generates unique OLS predic-
Yˆ
tions . Which of the following is true?
Y Yˆ
⃝ True [ANSWER] ⃝ False [/ANSWER] The residual vector − has the same dimension as the parameter
vector θ.
Yˆ Y X.
[ANSWER] ⃝ True [/ANSWER] ⃝ False The predictions are the projection of onto the span of
X ˆ
[ANSWER] ⃝ True [/ANSWER] ⃝ False If is full column rank, there is exactly one θ vector that minimizes
the mean squared error.
Yˆ X.
[ANSWER] ⃝ True [/ANSWER] ⃝ False The prediction vector is a linear combination of the columns of

## page 19

Data C100/C200 Final, Page 19 of 32 SID:
(d) [1 Pt] To improve the model, Samion suggests implementing Regularization. The model
becomes:
L(θ) = ∥Y − Xθ∥2 + λR(θ)
where R(θ) is a regularization term.
Which of the following statements about regularization are correct?
⃝ True [ANSWER] ⃝ False [/ANSWER] Regularization helps to reduce overfitting by penalizing parameter
values that are too small.
⃝ True [ANSWER] ⃝ False [/ANSWER] Regularization guarantees a lower training error for any λ > 0, com-
pared to an unregularized model.
[ANSWER] ⃝ True [/ANSWER] ⃝ False Increasing λ typically increases model bias squared but decreases
model variance.
⃝ True [ANSWER] ⃝ False [/ANSWER] Regularization can only be used if XTX is invertible.
(e) [1 Pt] Kelly points out that when she uses regularization, Sarika should pick the λ that pro-
duces the lowest mean squared error on validation data. Sarika decides to use 4-fold cross-
validation (CV) to find the best performing value of λ out of 6 possible options.
To determine the best-performing value of λ out of 6 possible options using 4-fold CV, how
many times does Sarika need to calculate the Mean Squared Error (MSE) on a held-out
validation set? Show your work.
Solution: One validation MSE is computed per fold, so there are 4 total MSE values per
λ.
Since they test 6 different λ values, the total number of MSE values is
4 folds × 6 values of λ = 24 total MSE values.

## page 20

Data C100/C200 Final, Page 20 of 32 SID:
(f) Collin suggests that Sarika try a completely different loss function to predict minutes listened
using two features:
• x : minutes spent on assignments on day i
i1
• x : temperature on day i
i2
They define the following regularized loss function:
n
1 (cid:88)(cid:16) (cid:17)2 λ
(cid:0) (cid:1)
L(θ ,θ ) = y − θ x − θ x + θ2 + θ2 .
1 2 i 1 i1 2 i2 1 2
2n 2
i=1
Sarika decides to minimize this loss using gradient descent.
θ(0) = 0, θ(0) = 0, α = 0.1,
She starts from uses a learning rate and a regularization term
1 2
λ = 0.5. Sarika uses new data to fit this model:
   
1 1 25
X = 2 0, Y = 10
3 1 5
∂L
(i) [2 Pts] Derive . Show your work.
∂θ
1
Solution:
For θ :
1
n
∂L 1 (cid:88)(cid:16) (cid:17)
= − y − θ x − θ x x + λθ .
i 1 i1 2 i2 i1 1
∂θ n
1
i=1

## page 21

Data C100/C200 Final, Page 21 of 32 SID:
(1)
(ii) [2 Pts] Use gradient descent to calculate θ . Show your work.
1
Repeated for reference:
(0) (0)
θ = 0, θ = 0, α = 0.1, and λ = 0.5.
1 2
   
1 1 25
X = 2 0, Y = 10
3 1 5
t = 0, θ(0) = 0, θ(0) = 0, yˆ(0) = 0 y −yˆ(0) = y
Solution: At we have so and hence .
1 2 i i i i
θ(0) = 0:
Using the formula from part (i) with
1
(cid:12) n 3
∂L (cid:12) 1 (cid:88) 1 (cid:88)
(cid:12) = − y x + λ · 0 = − y x .
i i1 i i1
∂θ (cid:12) n 3
1 (0,0)
i=1 i=1
Compute the sum using the dataset:
3
(cid:88)
y x = (25)(1) + (10)(2) + (5)(3) = 25 + 20 + 15 = 60.
i i1
i=1
Therefore,
(cid:12)
∂L (cid:12) 1
(cid:12) = − · 60 = −20.
∂θ (cid:12) 3
1 (0,0)
Now apply the gradient descent update with α = 0.1:
(cid:12)
∂L (cid:12)
θ(1) = θ(0) − α = 0 − 0.1(−20) = 2.
(cid:12)
1 1 ∂θ (cid:12)
1 (0,0)
So after one step of gradient descent,
θ(1) = 2.
1

## page 22

Data C100/C200 Final, Page 22 of 32 SID:
4 Spill The Tea [3 Pts]
At the most recent staff meeting, Kevin notices that most of the staff members purchased tea from
the Data 100 coffee shop. He compiles his data in staff_orders, a DataFrame where each
row contains:
• price: The price of each order. (type = float)
• order: The name of the beverage ordered. (type = str)
• has_boba: Whether the drink contains boba. (type = bool)
• sweetness_level: Sugar percentage added to the drink. (type = int)
A sample of staff_orders has been pasted below:
(a) [2 Pts] Kevin first considers OLS Model 1, which predicts price using has_boba and
sweetness_level as features. He also considers OLS Model 2, which predicts price
using order, has_boba, and sweetness_level. Neither model is regularized.
Assuming Model 1 and Model 2 will be fit to the same data, which of the following is guar-
anteed to be true?
[ANSWER] ⃝ True [/ANSWER] ⃝ False (squared bias of Model 2) ≤ (squared bias of Model 1)
⃝ True [ANSWER] ⃝ False [/ANSWER] (variance of Model 2) ≤ (variance of Model 1)
[ANSWER] ⃝ True [/ANSWER] ⃝ False (irreducible error of Model 2) = (irreducible error of Model 1)
⃝ True [ANSWER] ⃝ False [/ANSWER] (squared bias of Model 2 + variance of Model 2) ≤ (squared bias of
Model 1 + variance of Model 1)
(b) [1 Pt] Recall that OLS Model 2 uses order, has_boba, and sweetness_level as
features, and is not regularized. To create Model 3, Kevin adds LASSO regularization to
OLS Model 2, with no other changes. Assuming Model 2 and Model 3 will be fit to the same
data, which of the following is guaranteed to be true?
[ANSWER] ⃝ True [/ANSWER] ⃝ False (squared bias of Model 2) ≤ (squared bias of Model 3)
⃝ True [ANSWER] ⃝ False [/ANSWER] (variance of Model 2) ≤ (variance of Model 3)
[ANSWER] ⃝ True [/ANSWER] ⃝ False (irreducible error of Model 2) = (irreducible error of Model 3)
⃝ True [ANSWER] ⃝ False [/ANSWER] (squared bias of Model 2 + variance of Model 2) ≤ (squared bias of
Model 3 + variance of Model 3)

## page 23

Data C100/C200 Final, Page 23 of 32 SID:
5 CLASSIFIED: Top Secret Smooth Moves [7 Pts]
The Data 100 Dance Team, the One-Hot Wonders, finished off a historic dance battle season.
Gisella suspects that the team’s performance is better when there are more fans in attendance at
the beginning of the competition.
(a) [2 Pts] Gisella collects data from 5 competitions this past season, logging the number of fans
for the One-Hot Wonders, the number of fans for the opposing team, and whether the One
Hot Wonders won the competition.
What is the maximum possible accuracy a logistic regression model can achieve on this
dataset? Justify your answer with one sentence.
Solution: The maximum accuracy we can achieve with this dataset using logistic regres-
sion is 4/5 = 80%.
The dataset is not linearly separable so we cannot achieve 100% accuracy. The most
accurate predictor we can build is a line separating one win from the other four datapoints.
This model classifies three of the losses correctly and one win correctly, but incorrectly
classifies one win.

## page 24

Data C100/C200 Final, Page 24 of 32 SID:
(b) [2 Pts] Gisella fits a logistic regression model to the data she collected. Gisella includes
an intercept in her model and does not use regularization. Gisella uses the number of
opponent fans as the first feature in her model (x ) and the number of One-Hot Wonders fans
1
as the second feature (x ). The bias column is the first column of the the design matrix X. She
2
assigns each dance battle a label of y = 1 if the One-Hot Wonders won, and y = 0 if they
i i
lost.
Here are the fitted model parameters:
 
3
θˆ  
= 2 
 
0
Suppose that Gisella attends a new One-Hot Wonders game. At the beginning of the game,
she counts three opponent fans and one fan for the One-Hot Wonders. Use Gisella’s fitted
logistic regression model to compute the probability p that the One-Hot wonders win the
competition.
Solution: The logistic regression model predicts the probability of a win as
1
p = ,
1 + e−z
where
z = θ⊤x.
   
1 1
x = X[c,1] = 3.
g    
X[c,2] 1
Thus,
z = θ⊤x = (3)(1) + (2)(3) + (0)(1) = 3 + 6 + 0 = 9.
Now substitute into the logistic function: p = 1 .
1+e−9

## page 25

Data C100/C200 Final, Page 25 of 32 SID:
(c) Ella suggests using a different model. Their chosen model is fit to data from the five compe-
titions in part (a). Their model estimates the probabilities listed in the table below.
If Ella uses a decision threshold of 0.45, what is the predicted outcome of each competition,
ˆ
according to the model? Write your answers in the column labeled Y in the table below.
(i) [1 Pt]
ˆ ˆ
P(Y = 1 | x) Y Y
0.95 0 [ANSWER] 1 [/ANSWER]
0.75 1 [ANSWER] 1 [/ANSWER]
0.60 0 [ANSWER] 1 [/ANSWER]
0.40 0 [ANSWER] 0 [/ANSWER]
0.25 1 [ANSWER] 0 [/ANSWER]
(ii) [1 Pt] What is the precision of Ella’s model, assuming we use the same data and thresh-
old as the previous part? Show your work.
Solution:
TP TP
Precision = , Recall = .
TP + FP TP + FN
Here: TP = 1, FP = 2, FN = 1, so
1 1 1 1
Precision = = , Recall = = .
1 + 2 3 1 + 1 2

## page 26

Data C100/C200 Final, Page 26 of 32 SID:
(d) [1 Pt] Recall an ROC curve has the false positive rate (FPR) on the x-axis and true positive
rate (TPR) on the y-axis. Which of the following is true?
⃝ True [ANSWER] ⃝ False [/ANSWER] If you change the decision threshold, it is possible for the area of the
ROC curve to increase or decrease.
⃝ True [ANSWER] ⃝ False [/ANSWER] The bottom left of an ROC curve corresponds to a low decision
threshold, while the top right corresponds to a high decision thresh-
old.
[ANSWER] ⃝ True [/ANSWER] ⃝ False If you increase the decision threshold, it is possible for the FPR and
TPR to both stay the same.
⃝ True [ANSWER] ⃝ False [/ANSWER] If you decrease the decision threshold, it is possible for recall to go
down.

## page 27

Data C100/C200 Final, Page 27 of 32 SID:
6 Basic Principals [3 Pts]
Sara has four datasets: A, B, C, and D. Each dataset consists of 100 data points in two dimensions.
She visualizes the datasets using scatterplots, which are show below and are labeled Plot A, Plot
B, Plot C, and Plot D respectively.
(a) [1 Pt] Sara applies PCA to each of the four datasets above. Which of the datasets have a PC2
vector of approximately [√ 1 , 1 ]T?
√
2 2
[ANSWER] ⃝ True [/ANSWER] ⃝ False Dataset A
[ANSWER] ⃝ True [/ANSWER] ⃝ False Dataset B
⃝ True [ANSWER] ⃝ False [/ANSWER] Dataset C
⃝ True [ANSWER] ⃝ False [/ANSWER] Dataset D
(b) [1 Pt] Consider Dataset A. Suppose the variance of each feature of Dataset A is 10. What is
the variance of Dataset A in the PC1 dimension?
⃝ Less than 10
⃝ Exactly 10
[ANSWER] ⃝ Between 10 and 20 (exclusive) [/ANSWER]
⃝ Exactly 20
⃝ Greater than 20

## page 28

Data C100/C200 Final, Page 28 of 32 SID:
(c) [1 Pt] Consider Dataset A again. Suppose the variance of each feature of Dataset A is 10.
What is the SUM of the variance of Dataset A in the PC1 dimension AND the variance of
Dataset A in the PC2 dimension?
⃝ Less than 10
⃝ Exactly 10
⃝ Between 10 and 20 (exclusive)
[ANSWER] ⃝ Exactly 20 [/ANSWER]
⃝ Greater than 20

## page 29

Data C100/C200 Final, Page 29 of 32 SID:
7 A Nerds’ Clustering [4 points]
Emrie is working with a candy company to analyze the popular candy: Nerds Gummy Clusters.
For each piece of candy, he records the size, but the candy production line does not label the flavor
of each candy. He does know that the candies come from exactly two distinct flavors. He would
like to try to identify these two distinct groups from this feature alone. His unlabeled data is shown
below:
(a) [2 Pts] Emrie first decides to use agglomerative clustering to merge the data points. Write the
steps of agglomerative clustering with complete linkage for this dataset, starting from when
all points are their own individual clusters, and ending when all the points make one giant
cluster. To help you, we have provided a template for you to fill in. We have filled in the first
step and part of the last step for you.
1. {A} merges with {B} to form cluster {A,B}
2. { [ANSWER] C [/ANSWER] } merges with { [ANSWER] A, B [/ANSWER] } to form cluster { [ANSWER] A, B, C [/ANSWER] }
3. { [ANSWER] D [/ANSWER] } merges with { [ANSWER] E [/ANSWER] } to form cluster { [ANSWER] D,E [/ANSWER] }
4. { [ANSWER] A,B,C [/ANSWER] } merges with { [ANSWER] D, E [/ANSWER] } to form cluster {A,B,C,D,E}

## page 30

Data C100/C200 Final, Page 30 of 32 SID:
(b) [2 Pts] Emrie changes his mind and decides to use K-Medians clustering. K-Medians clus-
tering is exactly the same as K-means clustering, but it uses the median instead of the
mean as the cluster centers. He initializes Cluster 1’s center at 1 and Cluster 2’s center at 3.
Write the cluster center updates of K-medians clustering for this dataset. Write the updates
in order and until the algorithm converges. We have provided a template for you to fill in.
Each row represents one iteration of K-medians clustering.
Write the location of the updated Cluster 1 center and Cluster 2 center after each assignment
step. You do not have to use all rows. If the algorithm has already converged (i.e, the
centers don’t change), please write NA in any boxes you do not use.
Here is the diagram again, for your reference:
Note: Remember that Emrie is using K-medians clustering, not K-means clustering. If you
need to find the median of an even number of points, use the average of the two middle points.
Step Cluster 1 center Cluster 2 center
Initialization 1 3
Step 1 [ANSWER] 0.5 7 [/ANSWER]
Step 2 [ANSWER] 1 9.5 [/ANSWER]
Step 3 [ANSWER] NA NA [/ANSWER]
Step 4 [ANSWER] NA NA [/ANSWER]

## page 31

Data C100/C200 Final, Page 31 of 32 SID:
Please state any relevant assumptions in the box below (Optional).

## page 32

Data C100/C200 Final, Page 32 of 32 SID:
You are done with the final- Congratulations!
Draw your favorite DATA 100/200 memory so far!
