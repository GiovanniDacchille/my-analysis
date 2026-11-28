# sp23_final_sol

- Source: `data/raw/data100/exams/sp23_final_sol.pdf`
- SHA-256: `EDE536260FA3CC7073602BB739AF4B2DEA27BE4CA63B0EF91A9529C350CBB6D9`
- Pages: 52
- Answer color: `rgb(1.00, 0.00, 0.00)`

## page 1

Data C100/C200, Final Exam
Spring 2023
Name:
Email: @berkeley.edu
Student ID:
Examination room:
Name of the student to your left:
Name of the student to your right:
Instructions:
Do not open the examination until instructed to do so.
This exam consists of 130 points spread out over 12 questions and must be completed in
the 170 minutes time period on May 11, 2023, from 8:10 AM to 11:00 AM unless you
have pre-approved accommodations otherwise.
For multiple-choice questions with circular bubble options select one choice. For multiple-
choice questions with box options, select all choices that apply. In both cases, please
shade in full the box/circle to mark your answer.
Make sure to write your SID on each page to ensure that your exam is graded.
Honor Code [1 pt]:
As a member of the UC Berkeley community, I act with honesty, integrity, and respect
for others. I am the person whose name is on the exam, and I completed this exam in
accordance with the Honor Code.
Signature:
1

## page 2

Data C100/C200 Final Exam, Page 2 of 46 SID:
1 Nom Nom Nom [16 Pts]
Note: For each coding part, you may write as much code as is necessary in the provided blanks.
As a soon-to-be graduate of Data 100, you have been promoted to the principal researcher of
your research team, which specializes in analyzing Snackpass meal orders in the city of Berkeley.
Fortunately, Snackpass has given you access to their anonymized data, primarily contained in two
DataFrames orders and tickets, shown below on the left and right, respectively.
Each individual is uniquely represented by a distinct userID, a sequence of five digits stored as a
column of strings in the orders DataFrame. In addition, every order is given a unique orderID
that is a sequence of alphanumeric characters (i.e., letters and/or digits). You may assume that
individuals may place multiple orders.
orders tickets
(a) [2 Pts] Suppose we want to know whether the orderID column is a primary key of the
orders DataFrame. Which of the following Boolean expressions will evaluate to True
only if the orderID column is a primary key of orders? Select all that apply.
□ len(orders) == len(orders["orderID"])
[ANSWER]
□ len(orders) == len(orders["orderID"].unique())
□ max(orders["orderID"].value counts()) == 1
□ len(orders) == len(orders.groupby("orderID").count().index)
[/ANSWER]
(b) [2 Pts] To begin conducting data analysis on restaurant wait times, we must join the data
from our two DataFrames. Specifically, we will join the orderID column of the orders
DataFrame with the ticketID column of the tickets DataFrame. Fortunately, we are told
that all the orderID values in the orders table are present in the ticketID column of the
tickets table, and vice versa. Furthermore, you can assume that the values in each of the
ticketID and orderID columns are unique.
For the following joins, orders is our left DataFrame, and tickets is our right DataFrame.
Which of the following types of joins will produce our desired result? Select all that apply.
[ANSWER] □ Full Outer Join □ Right Join □ Inner Join [/ANSWER]
[ANSWER] □ Left Join [/ANSWER] □ □
Cross Join None of the above

## page 3

Data C100/C200 Final Exam, Page 3 of 46 SID:
Define the wait time as the time elapsed between order time and completion time. We perform
the join from part (b) and compute the wait times to get the Dataframe merged, shown below.
merged
(c) [3 Pts] We want to compare wait times for various restaurants. Replace the wait time column
in merged with the wait time for each order in minutes. Please fill in the following blanks of
code to complete this task. Every new value in this column should be of type int.
Notes/Hints: (1) The wait time column currently stores str data in the format HH:MM,
where HH represents “hour” and MM represents “minutes”. (2) When converting a str nu-
merical value to an int data type, the leading 0 is ignored.
hours = ______________________________________________________
minutes = ____________________________________________________
merged["wait_time"] = ________________________________________
Solution:
hours = merged["wait time"].str.split(":").str[0].astype(int)
minutes = merged["wait time"].str.split(":").str[1].astype(int)
merged["wait time"] = 60 * hours + minutes
(d) [3 Pts] Suppose that you would like to analyze Snackpass orders at restaurants where at least
50 different individuals have ordered.
Fill in the code below to assign a new DataFrame to popular, which contains the same
columns as merged, but only the subset of rows that satisfy the above restaurant criterion.
def f(subframe):
______________________________________________________
______________________________________________________
popular = merged.______________(_______________).__________(f)

## page 4

Data C100/C200 Final Exam, Page 4 of 46 SID:
Solution:
def f(subframe):
if len(subframe['userID'].unique()) >= 50:
return True
popular = merged.groupby('restaurant').filter(f)
(e) [2 Pts] You further hypothesize that restaurant wait time is related to its cuisine. You decide
to make a bar plot with every unique cuisine type on the x-axis, and the average (mean)
wait time on the y-axis. Fill in the following code.
avg_wait = popular.groupby(_____________)_____________________
plt._______________(_________________________, avg_wait.values)
Solution:
avg_wait = popular.groupby('cuisine')['wait_time'].mean()
plt.bar(avg_wait.index, avg_wait.values)
(f) [2 Pts] Which of the following visualizations are most accurate for investigating if some par-
ticular cuisines have a longer median wait time than others?
[ANSWER] □ □ [/ANSWER] □ KDE plot
[ANSWER] Side-by-side Violin plots Bar plot [/ANSWER]
[ANSWER] □ [/ANSWER] □ □ None of the above
[ANSWER] Side-by-side Box plots [/ANSWER] Count plot
Solution: The goal of this question is to plot a quantitative continuous variable (median wait
time) against a qualitative categorical variable (cuisine).
• Violin plots and Box plots display the distribution of a continuous variable, with a marker
indicating the median of the distribution.
• Bar plots are a flexible visualization that can plot any numerical value against a categor-
ical variable. Here, the median is selected as the numerical value.
Your analysis has revealed a relationship between cuisine and wait time. Moreover, you have
strong reason to believe that wait times vary across restaurants, so you decide to use the popular
DataFrame from part (d) to construct a design matrix X for further modeling.

## page 5

Data C100/C200 Final Exam, Page 5 of 46 SID:
(g) [1 Pt] You construct X by extracting the month, day, and hour from the order time column in
the popular DataFrame. Additionally, you one-hot-encode both the restaurant and cuisine
columns. Assume that there are k unique restaurants and m unique cuisines in popular. All
other columns not mentioned in this problem context are dropped from your design matrix X.
In other words, the columns of X can be represented as follows:
X = [OHE(restaurant),OHE(cuisine),month,day,hour]
How many columns does X have?
Number of columns:
Solution: The one-hot encoding process creates one column in the design matrix for each
unique value in the original column of categorical data. Encoding the k unique restaurants
in popular will introduce k columns to the design matrix; likewise, encoding the m
unique restaurants will introduce m more columns. We are also told that the design matrix
should include the month, day, and hour columns from popular. The total number of
columns is:
k + m + 3
(h) [1 Pt] To increase the predictive power of your model, you decide to augment your feature
matrix X with a bias vector. In other words, the columns of X can be represented as follows:
X = [1,OHE(restaurant),OHE(cuisine),month,day,hour]
What is the minimum number of columns you must remove from your design matrix to ensure
X is full column rank?
Minimum number of columns to remove:

## page 6

Data C100/C200 Final Exam, Page 6 of 46 SID:
Solution: The bias column and two sets of one-hot encoded columns are linearly depen-
dent – the set of columns in either OHE(restaurant) or OHE(cuisine) can be summed
to give 1. To prevent this linear combination, we can either (a) remove one column from
each of OHE(restaurant) and OHE(cuisine) or (b) remove the bias column and one
column from either OHE(restaurant) or OHE(cuisine). In either case, the minimum
number of columns to remove is 2

## page 7

Data C100/C200 Final Exam, Page 7 of 46 SID:
2 Picture This [6 Pts]
In this question, the Python regular expres-
sion library has been imported as re. Note
that \ is used to break strings across code
lines without inserting newline characters:
Samantha, the internet’s favorite data science influencer, is back again! To boost her follower
count, she performs EDA on the image captions on the social media platform, Winstagram.
(a) [2 Pts] Emojis are represented by a colon (:), followed by the name of the emoji, followed by
a second colon (:). For example, the sequence ":smile:" corresponds to the emoji name
"smile". Samantha wants to write a regex pattern that will extract the names of all emojis
that appear in a string, without capturing any colons.
Select the regex pattern below that will achieve this goal. The correct answer should satisfy
the test cases above when the regex pattern is assigned to the variable pattern.
⃝ r":.+:" ⃝ r"ˆ:([\w\d]*):$"
[ANSWER] ⃝ r":([ˆ:]*):" [/ANSWER] ⃝ r":(\w)+:"
Solution: r":.+:" does not account for the fact that regex is greedy – it will begin
matching at the first : in the string, then continue matching continuously until the final :,
regardless of whether or not there are multiple emojis present.
r"ˆ:([\w\d]*):$" will only capture captions that contain an emoji and no other text.
The match is only satisfied if the first : appears the the very beginning of the string (ˆ)
and the last : appears at the very end of the string ($).
r":(\w)+:" contains a capturing group in the incorrect position. re.findall will
return each matched capturing group as a separate list item. This pattern encloses just
a single character (\w) in the capturing group, rather than the full emoji. Note that
Regex101 defaults to using re.match, rather than re.findall.
(b) [4 Pts] Samantha takes a special interest in the following caption. In each of the following
parts, select the output generated by running the below cell when pattern is assigned to the
corresponding regex pattern.

## page 8

Data C100/C200 Final Exam, Page 8 of 46 SID:
(i) pattern = r"[A-Z][a-z]+"
[ANSWER] "Ya" [/ANSWER] ⃝ "YaYayyyyy"
[ANSWER] ⃝ [/ANSWER]
"YaYa" ⃝ IndexError
⃝
(ii) pattern = r"\w|\W+"
⃝ "" ⃝ "YaYayyyyy" ⃝ "YaYayyyyy I \
never (!!!) have \
[ANSWER] ⃝ "Y" [/ANSWER] ⃝ IndexError
to do another regex \
final q again :-D"
Solution:
(i) This pattern searches for one uppercase letter and one or more consecutive low-
ercase letters
(ii) This pattern searches for either a single word character or one or more non-word
characters

## page 9

Data C100/C200 Final Exam, Page 9 of 46 SID:
3 Estimating Sleep Duration [14 Pts]
(a) [4 Pts] Suppose that we would like to fit a Simple Linear Regression (SLR) model to estimate
the sleep duration, yˆ, given the input feature room temperature, x, measured from the baseline
room temperature of 70◦F. The equation for this SLR model is yˆ = θ + θ x. Assume we are
0 1
given the data table below:
sleep duration, room temperature
y (from 70◦F), x
6 0
12 1
6 −1
ˆ
Given the summary statistics table below, calculate the parameter estimates of θ = θ and
0 0
ˆ
θ = θ that minimizes the Mean Squared Error (MSE) of the SLR model above.
1 1
x¯ y¯ σ σ r Cov
x y
(cid:113) √ √
0 8 2 8 3 2
3 2
ˆ ˆ
θ = θ =
0 1

## page 10

Data C100/C200 Final Exam, Page 10 of 46 SID:
Solution: x = room temperature in this problem context.
√ √
σ 3 8
ˆ y 2
θ = r × = = 3
1 (cid:113)
σ
x 2
3
ˆ ˆ
θ = y¯ − θ × x¯ = 8 − 3(0) = 8
0 1
(b) [8 Pts] Now suppose that we are able to obtain an additional feature: body temperature, mea-
sured from the baseline body temperature of 97◦F. Given the data table below, we use Ordinary
Least Squares (OLS) to fit the model yˆ = θ + θ x + θ x , which estimates sleep duration,
0 1 1 2 2
yˆ, given input features room temperature, x , and body temperature, x .
1 2
sleep duration, room temperature body temperature
y (from 70◦F), x from 97◦F, x
1 2
6 0 −2
12 1 1
6 −1 1
ˆ (cid:2) ˆ ˆ ˆ (cid:3)T
Find the ordinary least squares parameter estimate, θ = θ ,θ ,θ .
0 1 2

## page 11

Data C100/C200 Final Exam, Page 11 of 46 SID:
 −1  
a 0 0 1/a 0 0
ˆ
Hint: 0 b 0 =  0 1/b 0  θ =
0 0 c 0 0 1/c
Solution:
 
1 0 −2
X = 1 1 1

1 −1 1
    
1 1 1 1 0 −2 3 0 0
(X⊤X)−1 = ( 0 1 −11 1 1 )−1 = (0 2 0)−1
−2 1 1 1 −1 1 0 0 6

## page 12

Data C100/C200 Final Exam, Page 12 of 46 SID:
 
1/3 0 0
=  0 1/2 0 
0 0 1/6
   
1/3 0 0 1 1 1 6
ˆ (X⊤X)−1X⊤Y
θ = =  0 1/2 0  0 1 −112
0 0 1/6 −2 1 1 6
 
8
= 3
1
Therefore, the model will be yˆ = 8 + (3)x + (1)x .
1 2
The box below is additional working space for Part (b). You may leave it blank if you com-
pleted your solution on the previous page.

## page 13

Data C100/C200 Final Exam, Page 13 of 46 SID:
(c) [2 Pts] Which of the following is incorrect about the OLS model in part (b), fitted to this
specific dataset?
Yˆ span(X).
⃝ is in
[ANSWER] ⃝ Y is not in span(X). [/ANSWER]
 
e
1
Y Yˆ e span(X).
⃝ The vector of residuals − = 2 is orthogonal to
e
3
⃝ The sum of the residuals (e + e + e ) is 0.
1 2 3
Solution: The observed y data can be perfectly predicted by the regression line yˆ =
8 + (3)x + (1)x . This can be validated by substituting the values of x and x given
1 2 1 2

## page 14

Data C100/C200 Final Exam, Page 14 of 46 SID:
in the prompt into the regression equation. In each case, the predicted yˆ is equal to the
observed sleep duration y.
Yˆ Y.
This means that the predictions are equal to the observations Because the predictions
Yˆ span(X), Y
of an OLS model always lie in is in span(X) for this specific dataset.

## page 15

Data C100/C200 Final Exam, Page 15 of 46 SID:
4 So Valid [6 Pts]
Petey, a hungry panda, wants to build a model to predict the growth rate of bamboo. He has col-
lected a training dataset of 72 observations containing information about bamboo growth patterns.
He builds a multiple linear regression model with four numerical features and a bias term.
Petey wishes to regularize his model. To do so, he decides to use six-fold cross-validation to
examine three possible choices of the regularization hyperparameter, λ. For the purposes of this
problem, we will not consider a test dataset; all 72 training datapoints will be used in this cross-
validation procedure.
(a) [2 Pts] How many observations will Petey use to train his model in each fold of his cross-
validation procedure?
Number of observations =
Solution: All observations not in the validation set of each fold will be used for training:
72 - 12 = 60 observations.
(b) [2 Pts] How many model parameters must be fitted in each fold of Petey’s cross-validation
procedure for one choice of a hyperparameter?
Number of parameters =
Solution: The model uses four numerical features and a bias term, so we assume it takes
the form yˆ = θ + θ x + θ x + θ x + θ x .
0 1 1 2 2 3 3 4 4
There are a total of five parameters θ that must be fitted in each cross-validation fold.
i
(c) [2 Pts] How many times will Petey compute the error on a validation fold throughout his
entire cross-validation procedure?

## page 16

Data C100/C200 Final Exam, Page 16 of 46 SID:
Number of times validation error is calculated =
Solution: For each of the three hyperparameter candidate values, Petey will perform six
training-validation splits. The validation error will be computed 6 × 3 = 18 times

## page 17

Data C100/C200 Final Exam, Page 17 of 46 SID:
5 Irregular Regularization [15 Pts]
Congratulations! You just landed a new job as a data scientist working at Corn Hole Inc., which
has a training program for corn hole, a competitive party game with bean bags. Novices enrolled in
the program practice corn hole for a given number of hours then play in a scrimmage game totaling
100 points. You decide to model a linear relationship between a novice’s practice time (in hours),
x, and their scrimmage score, y. Your model takes on the form yˆ = θx, where θ is a scalar.
(a) [2 Pts] Rather than using L1 or L2 regularization, you decide to create a new regularization
term to penalize models with large magnitudes of θ. Which of the following options is the
most appropriate choice of regularization term?
⃝ e−θ2 [ANSWER] ⃝ 5|θ| [/ANSWER] ⃝ 1 ⃝ θ3
θ
Solution: An appropriate regularization term should penalize complex models. This
means that the regularization term should increase the loss function by a large, positive
value when the parameter θ has large magnitude. Of the possible choices, only 5|θ| is large
and positive for both very large positive and negative θ.
(b) [5 Pts] Your colleague asks you to use a different regu-
larization term called “Irregular Regularization.”
(cid:32) (cid:33)
n
The Irregular Regularization objective function takes the 1 (cid:88)
(y − θx )2 + λ(e2+λ)θ2
λ i i
form on the right, where is the regularization penalty n
i=1
hyperparameter.
ˆ
Derive the optimal solution for θ using the Irregular Regularization objective function in
terms of x , y , λ, and n. Please write your final answer on the provided line.
i i

## page 18

Data C100/C200 Final Exam, Page 18 of 46 SID:
ˆ
θ =
Solution: Take the derivative of the objective function with respect to θ, set it equal to 0,
and solve for θ.
n
∂L 1 (cid:88)
= 2(y − θx )(−x ) + λ(e2+λ)(2θ)
i i i
∂θ n
i=1
n
−2 (cid:88)
0 = (x y − θx2) + λ(e2+λ)(2θ)
i i i
n
i=1
n n
−1 (cid:88) θ (cid:88)
0 = x y + x2 + λ(e2+λ)θ
i i i
n n
i=1 i=1
(cid:32) (cid:33)
n n
−1 (cid:88) 1 (cid:88)
0 = x y + θ (x2) + λ(e2+λ)
i i i
n n
i=1 i=1
(cid:32) (cid:33)
n n
1 (cid:88) 1 (cid:88)
x y = θ (x2) + λ(e2+λ)
i i i
n n
i=1 i=1
1 (cid:80)n
x y
ˆ n i=1 i i
θ =
1 (cid:80)n
(x2) + λ(e2+λ)
n i=1 i

## page 19

Data C100/C200 Final Exam, Page 19 of 46 SID:
(c) [2 Pts] You now wish to evaluate your model’s performance by computing its MSE on the
training set. Assume that the optimal choice of the model parameter under Irregular Regu-
ˆ
larization is represented by θ. Which of the following options should be used to compute the
MSE of the regularized model on the training data?
[ANSWER]
1 (cid:80)n ˆ )2
⃝ (y − θ x
n i=1 i i
[/ANSWER]
1 (cid:80)n ˆ )2 ˆ
⃝ (y − θ x + λ|θ |
n i=1 i i
1 (cid:80)n ˆ )2 ˆ2
⃝ (y − θ x + λθ
n i=1 i i
1 (cid:80)n ˆ )2 λ(e2+λ)θ ˆ2
⃝ (y − θ x +
n i=1 i i
(d) [3 Pts] Next, you consider models other than the linear model you constructed above. You
learn that your new company has a strange policy where all models are fitted to two training
sets, Training Set #1 and Training Set #2. You next decide to evaluate a new model fit to each
of these two training sets.
Consider a quintic (degree 5) model yˆ = qˆ +qˆ x+...+qˆ x5, where qˆ is the MSE parameter
0 1 5 j
estimate for feature j of this quintic model. You first fit this model to Training Set #1; then,
you fit this model again to Training Set #2.
(i) The primary contributor to this model’s risk is: ⃝ High bias [ANSWER] ⃝ High variance [/ANSWER]
(ii) This contributor to model risk can be addressed by the following (select all that apply):
[ANSWER] □ Reducing model complexity [/ANSWER]
□ Adding additional features to the model
□ Reducing the regularization hyperparameter λ
[ANSWER] □ Increasing the regularization hyperparameter λ [/ANSWER]

## page 20

Data C100/C200 Final Exam, Page 20 of 46 SID:
Solution: The prediction yˆ for a given value of x varies dramatically when the
model is trained to two different training sets. This suggests that the model has
high variance, which is indicative of high model complexity. Model complexity can
be reduced by increasing the regularization hyperparameter λ.

## page 21

Data C100/C200 Final Exam, Page 21 of 46 SID:
(e) [3 Pts] Your manager hypothesizes that for a given novice player with x practice hours, their
scrimmage performance is g(x), where g is some unknown function you are trying to model.
However, the observed performance is a random variable Y = g(x)+ϵ, where ϵ is the player’s
ˆ
random, zero-mean performance error on scrimmage day. A model’s prediction Y (x) is also
a random variable because the parameter estimates depend on the training set (which your
manager assumes is a random sample of past novices’ scrimmage performances).
Match the following expressions to the appropriate terms:
Model Risk (Model Bias)2 Model Variance
(i) ˆ ⃝ ⃝ [ANSWER] ⃝ [/ANSWER]
Var(Y (x))
(cid:16) (cid:17)2
E[Y ˆ ⃝ [ANSWER] ⃝ [/ANSWER] ⃝
(ii) (x)] − g(x)
(cid:20) (cid:21)
(cid:16) (cid:17)2
(iii) E ˆ E[Y ˆ ⃝ ⃝ [ANSWER] ⃝ [/ANSWER]
Y (x) − (x)]
Solution:
ˆ
(i) Model variance is defined as the variance of the predictions Y (x)
ˆ
(ii) Model bias is the expected difference between the predictions Y (x) and the ground
truth g(x)
E(cid:2) E[Z])2(cid:3)
(iii) The variance of an arbitrary random variable Z is (Z − . Substituting
ˆ
the predictions Y (x), we find that this statement is equivalent to the model variance
ˆ
Var(Y (x))

## page 22

Data C100/C200 Final Exam, Page 22 of 46 SID:
6 Gradient Grab Bag [13 Pts]
(a) [2 Pts] Consider the constant model yˆ = θ used to model an observation y from a dataset
{y ,...,y }. For which of the following objective functions is gradient descent guaranteed
1 n
ˆ
to find the optimal model parameter θ, assuming an appropriate choice of step size and suffi-
cient time for convergence? Select all that apply.
□ 1 (cid:80)n θ3
L(θ) =
n i=1
[ANSWER]
□ 1 (cid:80)n θ)6
L(θ) = (y −
n i=1 i
[/ANSWER]
□ 1 (cid:80)n
L(θ) = (y − θ)
n i=1 i
[ANSWER]
□ 1 (cid:80)n θ)2 λθ2
L(θ) = (y − +
n i=1 i
[/ANSWER]
Solution: Gradient descent can optimize a convex function. Convexity can be tested by
computing the second derivative of each objective function with respect to θ. Options 2
and 4 have second derivatives that are positive for all values of θ, and are hence convex.
(b) [5 Pts] Now, consider a more complex model: yˆ = θ + θ2x2 + ex. Suppose that MSE is
1 2
used as the objective function, L, to select the optimal choice of θ and θ in the model above.
1 2
Assume θ represents the 2 × 1 column vector [θ ,θ ]T.
1 2
Which of the following expressions represents the gradient vector ∇ L? To receive full
θ
credit, show your work in the box below.
(cid:20) (cid:80)n (cid:21)
2 (y − θ − θ2x2 − exi)(−2θ2x − exi)
⃝ ∇ L = n i=1 i 1 2 i 2 i
θ 2 (cid:80) n θ2x2 ex
(y − θ − − i)
n i=1 i 1 2 i
(cid:20) (cid:80)n (cid:21)
2 (y − θ − θ2x2 − exi)(−1)
⃝ ∇ L = n i =1 i 1 2 i
θ 2 (cid:80) n 2x 2 exi)(+1)
(y − θ − θ −
n i=1 i 1 2 i
[ANSWER]
(cid:20) (cid:80)n (cid:21)
2 (y − θ − θ2x2 − exi)(−1)
⃝ ∇ L = (cid:80)n i= 1 i 1 2 i
θ 2 n (y − θ − θ2x 2 − exi)(−2θ x2)
n i=1 i 1 2 i 2 i
[/ANSWER]
⃝ ∇ L is undefined for some θ
θ
⃝ None of the above. If you select this choice, circle your final answer for the gradient
vector in the box below.

## page 23

Data C100/C200 Final Exam, Page 23 of 46 SID:
Solution: For the given model, the MSE objective function has the form:
n
1 (cid:88)
L(θ ,θ ) = (y − θ − θ2x2 − exi)2
1 2 i 1 2 i
n
i=1
To find the gradient vector, we take the derivative of L with respect to θ and θ , then stack
1 2
these results in a column vector.
n
∂L 2 (cid:88)
= (y − θ − θ2x2 − exi)(−1)
i 1 2 i
∂θ n
1
i=1
n
∂L 2 (cid:88)
= (y − θ − θ2x2 − exi)(−2θ x2)
i 1 2 i 2 i
∂θ n
2
i=1
Hence, Option 3 is correct.

## page 24

Data C100/C200 Final Exam, Page 24 of 46 SID:
(c) [2 Pts] Consider the plot shown to the right.
This visualization is a contour plot of the loss
surface for a model with two parameters, θ
1
and θ . The loss is computed on a dataset with
2
observations of the form (x ,x ,y).
1 2
What values are plotted on the horizontal and
vertical axes, respectively, of this contour plot?
⃝ x and x ⃝ The magnitude of loss and y
1 2
[ANSWER] ⃝ θ and θ [/ANSWER] ⃝ The magnitude of loss and x
[ANSWER] 1 2 [/ANSWER] 1
(d) [2 Pts] Which of the following Gradient Descent (GD) techniques are guaranteed to con-
verge to the optimal choice of model parameters for the loss surface in part (c)?
□ Batch GD □ Mini-batch GD □ Stochastic GD [ANSWER] □ None of the above [/ANSWER]
Solution: Gradient descent is guaranteed to converge on a convex function with an ap-
propriate choice of step size and sufficient time for converge. The contour plot above
contains two local minima, so the loss surface it represents cannot be convex. It is possi-
ble that the three gradient descent techniques listed above may identify the incorrect local
ˆ
minimum as the optimal solution for θ.
(e) [2 Pts] The plots below show the same loss surface as in part (c), now annotated with updates
for two full gradient descent epochs after initialization at the same starting position. Each
plot displays the update iterations for a different gradient descent technique: batch gradient
descent or mini-batch gradient descent.

## page 25

Data C100/C200 Final Exam, Page 25 of 46 SID:
In the boxes below, indicate which plot corresponds to batch gradient descent and which plot
corresponds to mini-batch gradient descent. Fill each box with “A” or “B”.
Batch gradient descent Mini-batch gradient descent
Solution:
Batch gradient descent: B
Mini-batch gradient descent: A
• Mini-batch gradient descent only uses a subset of the total training set to compute
the gradient vector at each update, so it is not guaranteed to always find the direc-
tion of greatest descent towards the global minimum. This causes the mini-batch
gradient descent updates to zig-zag away from the path to the true minimum
• Additionally, mini-batch gradient descent includes multiple updates in each epoch.
This is the reason for the extra steps taken in the mini-batch plot

## page 26

Data C100/C200 Final Exam, Page 26 of 46 SID:
7 Live from Wheeler [11 Pts]
Professors Yan and Norouzi want to understand student attendance at Data 100 in-person lectures,
where there are 1200 total students enrolled in Data 100 this semester.
Let the random variables X and Y represent the total number of students who attend the Data 100
lecture in-person at Wheeler 150 on a single Tuesday and a single Thursday, respectively. Suppose
that X and Y are independent (restated, whether or not a student attends a lecture on Tuesday does
not influence if they attend a lecture on Thursday) with the following properties:
X E[X] = 900 Var(X) = 225
Y E[Y ] = 600 Var(Y ) = 300
(a) [2 Pts] The professors want to simulate the total number of students who attend an in-person
live lecture in a single week. To do so, they construct the random variable Z = X +Y (which
intentionally double-counts students who attend both days). Compute the expectation of Z,
E[Z]. Justify your answer.
E[Z] =
Solution: By the linearity of expectation:
E[Z] = E[X + Y ] = E[X] + E[Y ]
E[Z] = 900 + 600 = 1500.
(b) [1 Pt] What is the covariance of X and Y , Cov(X,Y )?
⃝ -450
⃝ -56.25
[ANSWER] ⃝ 0 [/ANSWER]
⃝ 56.25
⃝ 450

## page 27

Data C100/C200 Final Exam, Page 27 of 46 SID:
Solution: It is given in the prompt that X and Y are independent variables. Variables that
are independent necessarily have covariance 0.

## page 28

Data C100/C200 Final Exam, Page 28 of 46 SID:
(c) [4 Pts] Assume that we are in Week 5 of the semester. To encourage attendance, the profes-
sors plan to bring boba to all students who attend in-person lectures next week! Assuming not
all students will want boba, they define the random variable B = 0.5Z + 10 to compute how
many total drinks to purchase next week.
Compute the variance of B, Var(B). You may leave your answer as a numeric expression
without simplifying, but justify your answer.
Var(B) =
Solution: Because Var(aX + b) = a2Var(X), we can simplify:
Var(B) = Var(0.5Z + 10) = (0.52)Var(Z) = 0.25Var(X + Y )
In general, Var(X + Y ) = Var(X) + Var(Y ) + 2Cov(X,Y ). From the previous part, X
and Y are independent and therefore have covariance 0. Then:
Var(B) = 0.25Var(X + Y ) = 0.25(Var(X) + Var(Y ))
Var(B) = 0.25(225 + 300) = 131.25
(d) [2 Pts] Prior to ordering boba, the professors want to determine which flavor of tea students
like: Oolong, Jasmine, or Passionfruit. On Thursday (of Week 5), the professors stand outside
the lecture hall and survey anyone who passes by them in the hour before Data 100 lecture
starts (“survey time”). Based on survey results, the professors then order boba for the follow-
ing week.
Which of the below best describes the sampling frame?
⃝ Every student in Data 100
⃝ Data 100 students who like Oolong, Jasmine, or Passionfruit tea
[ANSWER] ⃝ Anyone passing the professors during survey time [/ANSWER]
⃝ Any Data 100 student passing the professors during survey time
⃝ Any Data 100 student attending the lecture that day

## page 29

Data C100/C200 Final Exam, Page 29 of 46 SID:
(e) [2 Pts] Based on the sampling procedure in part (d), which of the following statements are
true? Assume the population of interest is Data 100 students enrolled this semester, and that
all survey respondents respond exactly once. Select all that apply.
[ANSWER] □ This procedure produces a convenience sample but not a probability sample. [/ANSWER]
□ If all Data 100 students pass by the professors during survey time, the sample is the
same as the population of interest.
[ANSWER] □ Selection bias is present in this procedure. [/ANSWER]
□ None of the above

## page 30

Data C100/C200 Final Exam, Page 30 of 46 SID:
8 Come Fly With Me [15 Pts]
This question involves SQL databases. All code for this question, where applicable, must be
written as SQLite queries. In each blank, you may write as much code as is necessary, provided
it fits the given skeleton code. Throughout this question, you may assume that any numeric data
is stored as floats.
A UC Berkeley professor is conducting research on
peregrine falcons, a type of bird. The professor has col-
lected information about all falcons she has observed in
a table named falcons within a SQLite database.
The result of the following query is shown to the right.
SELECT * FROM falcons LIMIT 5;
(a) [4 Pts] The professor wants to summarize the demographics of the falcons she observes.
Write a SQL query to return a copy of the original falcons table with an additional col-
umn named age_group, as shown below. The age_group column should have a value of
"young" if a falcon is 2 years old or younger. Otherwise, the age_group column should
have a value of "adult".
SELECT name, age, nesting_site, _______A_______ AS age_group
FROM falcons;
Fill in Blank A:
Solution:
CASE WHEN age > 2 THEN "adult"
ELSE "young"
END

## page 31

Data C100/C200 Final Exam, Page 31 of 46 SID:
For the remainder of this question, assume that falcons has been reassigned to the result of the
query written in Part (a). In other words, falcons is the table displayed in Part (a).
(b) [5 Pts] As part of her research, the professor wants to determine which falcons may be mates.
She theorizes that falcons with the same age_group and nesting_site are likely mates.
Write a SQL query to identify pairs of falcons who
share the same age_group and
nesting_site. The first two rows of the resulting
table are displayed to the right.
Hint: Make sure that no falcon is a mate with itself!
SELECT _____A______ AS mate_1, ______B______ AS mate_2
FROM __________C___________
WHERE _________________D__________________;
(i) Fill in Blank A:
Solution:
a.name
(ii) Fill in Blank B:
Solution:
b.name
(iii) Fill in Blank C:
Solution:
falcons AS a JOIN falcons AS b
(iv) Fill in Blank D:
Solution:
a.name != b.name AND a.age_group = b.age_group
AND a.nesting_site = b.nesting_site

## page 32

Data C100/C200 Final Exam, Page 32 of 46 SID:
(c) [6 Pts] Each time the professor observes a falcon, she records information about the falcon
and its flight behavior at the time of the observation. She stores all observation data recorded
before the year 2023 in the table past_obs, and the data recorded in 2023 or later in the
table new_obs. The first few rows of past_obs and new_obs are shown below.
past obs new obs
Write a SQL query to output a table with two columns, name and speed_diff. The
column speed_diff should be the difference between each falcon’s average speed in 2023
and its average speed in 2022 and earlier.
If a falcon is not present in past_obs, it should have
a speed_diff of NULL or NaN. If a falcon is not
present in new_obs, it should be omitted.
SELECT n.name, ______A______ AS speed_diff
FROM new_obs AS n
______B______ past_obs AS p ON n.name = p.name
______________C______________;
(i) Fill in Blank A:
Solution:
AVG(n.speed) - AVG(p.speed)
(ii) Fill in Blank B:
Solution:
LEFT JOIN
(iii) Fill in Blank C:
Solution:
GROUP BY n.name

## page 33

Data C100/C200 Final Exam, Page 33 of 46 SID:
9 Decisions, Decisions [14 Pts]
Consider the following binary classification problem with 4 data points. Suppose that we use
a logistic regression model to predict the probability that y = 1 given x:
yˆ = P (y = 1|x) = σ(xTθ)
θˆ
x x y
1 2
0 1 1
1 0 0
-1 0 1
0 -1 0
(a) [1 Pt] After fitting a logistic regression model (without regularization) on features x ,x with-
1 2
out an intercept and class labels y, we find that the predicted probabilities returned by sklearn
are given below.
array([[2.69411751e-05, 9.99973059e-01],
[9.99973059e-01, 2.69411751e-05],
[2.69411751e-05, 9.99973059e-01],
[9.99973059e-01, 2.69411751e-05]])
Is this data linearly separable?
⃝ Yes
⃝ No
Solution: A dataset is linearly separable if a line can be drawn in terms of the features x
i
that perfectly separates the two classes y. A sketch of the data shows that this dataset is
linearly separable:

## page 34

Data C100/C200 Final Exam, Page 34 of 46 SID:
ˆ ˆ ˆ ]T
(b) [2 Pts] Given your answer to part (a), what are weights θ = [θ ,θ that minimize mean
1 2
cross entropy loss? Assume no regularization.
ˆ
θ =
1
ˆ
θ =
2
Solution: When a dataset is linearly separable, the weights of an unregularized logistic
regression model diverge to infinity. To determine the appropriate signs, consider the
provided datapoints.
When x = 1,x = 0, yˆ = 1 = 1 should approach y = 0.
1 2 1+e−θ1(1)−θ2(0) 1+e−θ1
This occurs as θ → −∞
1
When x = 0,x = 1, yˆ = 1 = 1 should approach y = 1.
1 2 1+e−θ1(0)−θ2(1) 1+e−θ2
This occurs as θ → ∞.
2

## page 35

Data C100/C200 Final Exam, Page 35 of 46 SID:
(c) [2 Pts] We train a new logistic regression model (without an intercept) with regularization
ˆ [−2/3,2/3]T.
and find the optimal model parameters to be θ =
Suppose that we observe a new data point x = [x ,x ]T = [2,1]T. Calculate the
new new,1 new,2
probability that our model believes x belongs to class 0.
new
Note: You may leave your final answer as an expression in terms of e.
Answer:
Solution:
1
yˆ = P (y = 1|x ) = σ([2,1] ∗ [−2/3,2/3]T) = σ(−2/3) =
θˆ new
1 + e2/3
1
P (y = 0|x ) = 1 −
θˆ new
1 + e2/3
(d) [2 Pts] We decide to use a new dataset of 6 training points. For the remainder of this question,
we will only consider these 6 new training points. We train a new logistic regression model
to find the model’s predicted probabilities, displayed in the table below.
Data Point # x x y yˆ
1 2
1 1 1 1 0.65
2 0.5 2.5 1 0.90
3 0.75 0.5 1 0.75
4 0 0 1 0.85
5 0.5 1.5 0 0.70
6 1 0 0 0.45
Which data point incurs the highest cross-entropy loss?
Hint: You may find that computing cross-entropy loss is not required to answer this question
correctly.
⃝ Point 1 ⃝ Point 3 [ANSWER] ⃝ Point 5 [/ANSWER]
⃝ Point 2 ⃝ Point 4 ⃝ Point 6

## page 36

Data C100/C200 Final Exam, Page 36 of 46 SID:
Solution: The prediction yˆ = 0.70 for Point 5 is furthest from the corresponding observed
value y = 0.
(e) [2 Pts] What are the range(s) of classification thresholds T that maximize(s) accuracy? Select
all that apply.
Note: Interval notation (a, b] refers to the range of integers from (but not including) a up to
and including b.
□ [0, .45] □ (.65, .70] □ (.75, .85]
[ANSWER] □ (.45, .65] □ (.70, .75] [/ANSWER] □ (.85, .90]
Solution: Any threshold between .45 and .65 results in 4 true positives and 1 true nega-
tive. Any threshold between .70 and .75 results in 3 true positives and 2 true negatives. In
either case, the accuracy of the model is TP+TN = 5
TP+TN+FP+FN 6

## page 37

Data C100/C200 Final Exam, Page 37 of 46 SID:
(f) [2 Pts] Suppose we are interested in evaluating our model’s performance with an ROC curve.
To construct an ROC curve, we first need to find our model’s TPR and FPR at various classi-
fication thresholds T. The TPR and FPR for the majority of thresholds have been computed
for you in the table below; please select the correct values for the remaining entries.
Note: Multiple letters may correspond to the same value.
T TPR FPR
0.95 0 0
0.9 1/4 0
0.85 1/2 0
0.75 A B
0.7 C D
0.65 1 0.5
0.45 1 1
For your convenience, the data table from part (d) is repeated below.
Data Point # x x y yˆ
1 2
1 1 1 1 0.65
2 0.5 2.5 1 0.90
3 0.75 0.5 1 0.75
4 0 0 1 0.85
5 0.5 1.5 0 0.70
6 1 0 0 0.45
0 1/4 2/4 3/4
(i) A ⃝ ⃝ ⃝ [ANSWER] ⃝ [/ANSWER]
(ii) B [ANSWER] ⃝ [/ANSWER] ⃝ ⃝ ⃝
(iii) C ⃝ ⃝ ⃝ [ANSWER] ⃝ [/ANSWER]
(iii) D ⃝ ⃝ [ANSWER] ⃝ [/ANSWER] ⃝
Solution: When the threshold is 0.75, there are 3 true positives, 2 true negatives, and 1
false negative. The resulting metrics are TPR = 3 = 3 and FPR = 0
3+1 4 0+2
When the threshold is 0.7, there are 3 true positives, 1 true negative, 1 false positive, and
1 false negative. The resulting metrics are TPR = 3 = 3 and FPR = 1 = 1 = 2
3+1 4 1+1 2 4

## page 38

Data C100/C200 Final Exam, Page 38 of 46 SID:
(g) [3 Pts] Let’s construct our ROC curve! For various threshold values, the x-axis of an ROC
curve displays the FPR, while the y-axis shows the TPR.
Given your answers from the last subpart, construct the ROC curve on the given plot and
compute the AUC (Area under the ROC curve). You can write the AUC as a simplified
fraction or decimal.
AUC:

## page 39

Data C100/C200 Final Exam, Page 39 of 46 SID:
Solution:
The AUC under this curve can be found by taking areas of rectangles. We have (3/4 ∗
1/2) + (1 ∗ 1/2) = 7/8

## page 40

Data C100/C200 Final Exam, Page 40 of 46 SID:
10 Give it a Twirl [8 Pts]
Consider a dataset containing two features, x and x .
1 2
The dataset is stored in a DataFrame X with two columns,
"x_1" and "x_2", corresponding to the features x and
1
x . On the right, the plot labeled “Before” visualizes the
2
variables "x_1" and "x_2".
In this question, you will center and rotate this data.
(a) [2 Pts] Fill in the blank to center the data in X.
X = _______________
Assume pandas is imported as pd and numpy as np.
Solution: Either syntax is correct:
X - X.mean()
X - np.mean(X)
(b) [2 Pts] Next, you produce the following plot on the
right labeled “After” that rotates the data, where the
two directions of greatest variance align with the
coordinate axes.
What values are plotted on the horizontal and vertical
axes of this new visualization? Answer this question
by stating appropriate labels for the two axes as En-
glish phrases.
Horizontal axis:
Solution: The first principal component of the data
Vertical axis:
Solution: The second principal component of the data

## page 41

Data C100/C200 Final Exam, Page 41 of 46 SID:
The “After” plot of the rotated data, shown again below for convenience, was generated with the
below code snippet:
U, S, VT = np.linalg.svd(X,
full_matrices=False)
# create a diagonal matrix from
# the values in the array S
Sigma = np.diag(S)
plt.scatter(x=(U@Sigma)[:, 0],
y=(U@Sigma)[:, 1]);
(c) [2 Pts] Given the “After” plot of rotated data, which of the following matrices is most likely
to represent the Sigma matrix?
(cid:20) (cid:21) (cid:20) (cid:21) (cid:20) (cid:21) [ANSWER] (cid:20) (cid:21) [/ANSWER]
0.5 0.45 0.75 0.45 10 0 [ANSWER] 13 0 [/ANSWER]
⃝ ⃝ ⃝ [ANSWER] ⃝ [/ANSWER]
0.45 0.75 0.45 0.5 0 8 [ANSWER] 0 5 [/ANSWER]
Solution: Sigma is the singular value matrix, where the singular values σ are given
i
along the diagonal and the remaining entries in the matrix are 0. The variance captured
σ2
by the ith principal component is given by i . Examining the given plot, the spread of
n
the data in the horizontal direction is well over twice the spread of the data in the vertical
direction. This suggests that the first principal component captures substantially more
σ 2 /σ 2
variance than does the second principal component, so 1 2 should be large (greater
n n
than 2, as a rough approximation). This condition is best satisfied by the final option.
Assume that U, Sigma, and VT are represented by the matrices U, Σ, and V T, respectively. V T is
known to be an orthonormal square matrix.
(d) [1 Pt] Which of the following expressions is/are equivalent to UΣV T?
Select all that apply.
[ANSWER] □ X □ UΣV −1 [/ANSWER] □ (UΣV T)−1 □ XV
Solution: By the singular value decomposition, X = UΣV T. Because V T is an or-
thonormal square matrix, V T = V −1.

## page 42

Data C100/C200 Final Exam, Page 42 of 46 SID:
(e) [1 Pt] Which of the following expressions is equivalent to UΣ?
⃝ ΣU [ANSWER] ⃝ XV [/ANSWER] ⃝ XV T ⃝ V X
Solution: Using the singular value decomposition and the fact that V T = V −1:
X = UΣV T
X = UΣV −1
XV = UΣV −1V
XV = UΣ

## page 43

Data C100/C200 Final Exam, Page 43 of 46 SID:
11 Cluster It All [6 Pts]
You are given the following eight (x,y) pairs to perform a clustering task:
{(2,1),(2.5,1.5),(2.5,2),(1,2),(5,3),(4.5,4.5),(2,3.5),(5,3.5)}
(a) [4 Pts] Suppose you ran the K-Means algorithm to
identify TWO clusters in the data, with the initial
assignment of cluster centers as Center 1: (5,1) and
Center 2: (4,4).
In other words, you have the starting state to the
right, where Center 1 and Center 2 are the outlined
square and triangle markers, respectively.
What is the result of K-Means after ONE iteration? All figures use the legend in Choice A,
which lists the markers for the two clusters and two centers.
⃝ A. ⃝ B.
⃝ C. ⃝ D.
Solution: The two lowermost datapoints are closest to Center 1, while the remaining
datapoints are closest to Center 2. After updating the labels and plotting the resulting
cluster centers of the relabeled datapoints, Plot A is produced.
(b) [2 Pts] Which of the following statements about clustering algorithms is true?

## page 44

Data C100/C200 Final Exam, Page 44 of 46 SID:
⃝ All clustering algorithms are sensitive to initialization.
⃝ K-Means clustering always converges to the global optimum.
⃝ Hierarchical clustering is a better choice compared to K-Means on large datasets.
[ANSWER]
⃝ The single linkage criterion considers the distance between two clusters as the
minimum distance between a point in the first cluster and a point in the sec-
ond.
[/ANSWER]

## page 45

Data C100/C200 Final Exam, Page 45 of 46 SID:
12 Be Our Guest (Lecture) [5 Pts]
(a) [2 Pts] Recall the March 21st lecture on climate and physical data presented by Professor
Fernando Pe´rez. In this lecture, we explored the Keeling curve, which plots the mean fraction
of carbon dioxide (CO ) present in the air each month over the span of several years. What
2
major trend could be observed from this data?
⃝ CO levels increased rapidly until the introduction of electric vehicles,
2
then decreased gradually.
[ANSWER]
⃝ CO levels fluctuated seasonally but tended to increase with each passing year.
2
[/ANSWER]
⃝ CO levels strictly increased at an increasing rate over time.
2
⃝ CO levels strictly increased at a decreasing rate over time.
2
(b) [3 Pts] Recall the March 16th lecture on the Cook County Assessor’s Office (CCAO) pre-
sented by Dr. Ari Edmundson. In 1-2 sentences, describe some of the central problems with
the property valuation model used by the CCAO to determine property taxes.
Solution: Answers will vary, but possible themes include:
• The CCAO systematically undervalued more expensive properties and overvalued
less expensive properties, which resulted in a regressive tax system that placed a
disproportionate tax burden on less wealthy homeowners
• Wealthy homeowners often had the resources to hire tax lawyers to appeal their tax
assessments, while homeowners with fewer resources often could not contest their
assessments in this way

## page 46

Data C100/C200 Final Exam, Page 46 of 46 SID:
13 Congratulations [0 Pts]
Congratulations! You have completed the Final.
• Make sure that you have written your student ID number on each page of the exam.
You may lose points on pages where you have not done so.
• Also ensure that you have signed the Honor Code on the cover page of the exam for 1 point.
[Optional, 0 pts] What should a Data 100 sticker look like? Draw a picture!

## page 47

Spring 2023 Data C100/C200 Final Reference Sheet
Pandas
Suppose df is a DataFrame; s is a Series. import pandas as pd
Function Description
df[col] Returns the column labeled col from df as a Series.
df[[col1, col2]] Returns a DataFrame containing the columns labeled col1 and col2 .
s.loc[rows] / df.loc[rows, cols] Returns a Series/DataFrame with rows (and columns) selected by their index values.
s.iloc[rows] / df.iloc[rows, cols] Returns a Series/DataFrame with rows (and columns) selected by their positions.
s.isnull() / df.isnull() Returns boolean Series/DataFrame identifying missing values
s.fillna(value) / df.fillna(value) Returns a Series/DataFrame where missing values are replaced by value
s.isin(values) / df.isin(values) Returns a Series/DataFrame of booleans indicating if each element is in values .
df.drop(labels, axis) Returns a DataFrame without the rows or columns named labels along axis (either 0 or 1)
df.rename(index=None, columns=None) Returns a DataFrame with renamed columns from a dictionary index and/or columns
df.sort_values(by, ascending=True) Returns a DataFrame where rows are sorted by the values in columns by
s.sort_values(ascending=True) Returns a sorted Series.
s.unique() Returns a NumPy array of the unique values
s.value_counts() Returns the number of times each unique value appears in a Series
pd.merge(left, right, how='inner', Returns a DataFrame joining left and right on the column labeled a ; the join is of type inner
on='a')
left.merge(right, left_on=col1, Returns a DataFrame joining left and right on columns labeled col1 and col2 .
right_on=col2)
df.pivot_table(index, columns, Returns a DataFrame pivot table where columns are unique values from columns (column name or list),
values=None, aggfunc='mean') and rows are unique values from index (column name or list); cells are collected values using aggfunc . If
values is not provided, cells are collected for each remaining column with multi-level column indexing.
df.set_index(col) Returns a DataFrame that uses the values in the column labeled col as the row index.
df.reset_index() Returns a DataFrame that has row index 0, 1, etc., and adds the current index as a column.
Let grouped = df.groupby(by) where by can be a column label or a list of labels.
Function Description
grouped.count() Return a Series containing the size of each group, excluding missing values
grouped.size() Return a Series containing size of each group, including missing values
grouped.mean() / .min() / .max() Return a Series/DataFrame containing mean/min/max of each group for each column, excluding missing values
grouped.filter(f) Filters or aggregates using the given function f
grouped.agg(f)
Function Description
s.str.len() Returns a Series containing length of each string
s.str[a:b] Returns a Series where each element is a slice of the corresponding string indexed from a (inclusive,
optional) to b (non-inclusive, optional)
s.str.lower() / s.str.upper() Returns a Series of lowercase/uppercase versions of each string
s.str.replace(pat, repl) Returns a Series that replaces occurences of substrings matching the regex pat with string repl
s.str.contains(pat) Returns a boolean Series indicating if a substring matching the regex pat is contained in each string
s.str.extract(pat) Returns a Series of the first subsequence of each string that matches the regex pat . If pat contains one
group, then only the substring matching the group is extracted

## page 48

Visualization
Matplotlib: and are sequences of values. Tukey-Mosteller Bulge Diagram.
x y import matplotlib.pyplot as plt
Function Description
plt.plot(x, y) Creates a line plot of x against y
plt.scatter(x, y) Creates a scatter plot of x against y
plt.hist(x, bins=None) Creates a histogram of x ; bins can be an integer or a sequence
plt.bar(x, height) Creates a bar plot of categories x and corresponding heights
height
Seaborn: x and y are column names in a DataFrame data . import seaborn as sns
Function Description
sns.countplot(data=None, x=None) Create a barplot of value counts of variable x from data
sns.histplot(data=None, x=None, stat='count', Creates a histogram of x from data , where bin statistics stat is one of 'count' ,
kde=False) 'frequency' , 'probability' , 'percent' , and 'density' ; optionally overlay a kernel
sns.displot(data=None, x=None, stat='count', rug=True, density estimator. displot is similar but can optionally overlay a rug plot
kde=True)
sns.rugplot(data=None, x=None) Adds a rug plot on the x-axis of variable x from data
sns.boxplot(data=None, x=None, y=None) Create a boxplot of a numeric feature (e.g., y ), optionally factoring by a category
sns.violinplot(data=None, x=None, y=None) (e.g., x ), from data . violinplot is similar but also draws a kernel density estimator
of the numeric feature
sns.scatterplot(data=None, x=None, y=None) Create a scatterplot of x versus y from data
sns.lmplot(data=None, x=None, y=None, fit_reg=True) Create a scatterplot of x versus y from data , and by default overlay a least-squares
regression line
sns.jointplot(data=None, x=None, y=None, kind) Combine a bivariate scatterplot of x versus y from data , with univariate density plots
of each variable overlaid on the axes; kind determines the visualization type for the
distribution plot, can be scatter , kde or hist
Regular Expressions
Operator Description Operator Description
. Matches any character except \n * Matches preceding character/group zero or more times
\ Escapes metacharacters ? Matches preceding character/group zero or one times
| Matches expression on either side of expression; has + Matches preceding character/group one or more times
lowest priority of any operator
\d , \w , \s Predefined character group of digits (0-9), alphanumerics ^ , $ Matches the beginning and end of the line, respectively
(a-z, A-Z, 0-9, and underscore), or whitespace,
respectively
\D , \W , \S Inverse sets of \d , \w , \s , respectively ( ) Capturing group used to create a sub-expression
{m} Matches preceding character/group exactly m times [ ] Character class used to match any of the specified
characters or range (e.g. [abcde] is equivalent to [a-e] )
{m, n} Matches preceding character/group at least m times and at [^ ] Invert character class; e.g. [^a-c] matches all characters
most n times. If either m or n are omitted, set lower/upper except a , b , c
bounds to 0 and ∞, respectively
Modified lecture example for capture groups:
import re
lines = '169.237.46.168 - - [26/Jan/2014:10:47:58 -0800] "GET ... HTTP/1.1"'
re.findall(r'\[\d+\/(\w+)\/\d+:\d+:\d+:\d+ .+\]', line) # returns ['Jan']

## page 49

Function Description
re.match(pattern, string) Returns a match if zero or more characters at beginning of string matches pattern , else None
re.search(pattern, string) Returns a match if zero or more characters anywhere in string matches pattern , else None
re.findall(pattern, string) Returns a list of all non-overlapping matches of pattern in string (if none, returns empty list)
re.sub(pattern, repl, string) Returns string after replacing all occurrences of pattern with repl
Modeling
Concept Formula Concept Formula
Variance, σ2 Correlation r
x n n
1 1 x − x¯ y − y¯
∑(x − x¯)2 r = ∑ i i
n i n σ σ
i=1 i=1 x y
L loss Linear regression estimate
1
L (y,y^) =∣ y − y^ ∣ y^= θ + θ x
1 of y 0 1
L loss Least squares linear
2 σ
L (y,y^) = (y − y^)2 θ^ θ^ θ^ y
2 regression = y¯− x¯ = r
0 1 1 σ
x
Empirical risk with loss L
1 n
R(θ) = ∑L(y ,y^)
n i i
i=1
Ordinary Least Squares
Y^ = Xθ X, Y, Y^ p
Multiple Linear Regression Model: with design matrix response vector and predicted vector . If there are features plus
θ = [θ ,θ ,…,θ ]T ∈ Rp+1. θ^
a bias/intercept, then the vector of parameters 0 1 p The vector of estimates is obtained from fitting the
model to the sample (X,Y).
Concept Formula Concept Formula
Mean squared error R(θ) = 1 ||Y − Xθ||2 Normal equation
n 2 XTXθ^=
XTY
Least squares estimate, Residual vector, e e = Y − Y^
θ^= (XTX)−1XTY
if X is full rank
Multiple R2
variance of fitted values
(coefficient of R2 =
variance of y
determination)
Ridge Regression 1 ||Y − Xθ||2 + α||θ||2 Squared L2 Norm of θ ∈ Rd ||θ||2 = ∑d θ2
n 2 2 2 j=1 j
L2 Regularization
Ridge regression estimate θ^ = (XTX + nαI)−1XTY
ridge
(closed form)
LASSO Regression 1 ||Y − Xθ||2 + α||θ|| L1 Norm of θ ∈ Rd ||θ|| = ∑d |θ |
n 2 1 1 j=1 j
L1 Regularization

## page 50

Scikit-Learn
Package: sklearn.linear_model
Linear Logistic
Regression Regression Function(s) Description
✓ - LinearRegression(fit_intercept=True) Returns an ordinary least squares Linear Regression model.
- ✓ LogisticRegression( fit_intercept=True, Returns an ordinary least squares Linear Regression model.
Hyperparameter C is inverse of regularization parameter, C = 1/λ.
penalty='l2', C=1.0)
✓ - LassoCV() , RidgeCV() Returns a Lasso (L1 Regularization) or Ridge (L2 regularization) linear
model, respectively, and picks the best model by cross validation.
✓ ✓ model.fit(X, y) Fits the scikit-learn model to the provided X and y .
✓ ✓ model.predict(X) Returns predictions for the X passed in according to the fitted model .
✓ ✓ model.predict_proba(X) Returns predicted probabilities for the X passed in according to the fitted
model . If binary classes, will return probabilities for both class 0 and 1.
✓ ✓ model.coef_ Estimated coefficients for the linear model, not including the intercept
term.
✓ ✓ model.intercept_ Bias/intercept term of the linear model. Set to 0.0 if
fit_intercept=False .
Package: sklearn.model_selection
Function Description
train_test_split(*arrays, test_size=0.2) Returns two random subsets of each array passed in, with 0.8 of the array
in the first subset and 0.2 in the second subset.
Probability
Let X have a discrete probability distribution P(X = x). X has expectation E[X] = ∑ xP(X = x) over all possible values x,
x
variance Var(X) = E[(X − E[X])2], and standard deviation SD(X) = √Var(X).
The covariance of two random variables X and Y is E[(X − E[X])(Y − E[Y])]. If X and Y are independent, then Cov(X,Y) = 0.
Notes Property of Expectation Property of Variance
X is a random variable.
Var(X) = E[X2] − (E[X])2
X is a random variable, a,b ∈ R are
E[aX + b] = aE[X] + b Var(aX + b) = a2Var(X)
scalars.
X,Y are random variables.
E[X + Y] = E[X] + E[Y] Var(X + Y) = Var(X) + Var(Y) + 2Cov(X,Y)
X is a Bernoulli random variable that
E[X] = p Var(X) = p(1 − p)
takes on value 1 with probability p
and 0 otherwise.
Central Limit Theorem
Let (X ,…,X ) be a sample of independent and identically distributed random variables drawn from a population with mean μ and
1 n
–––n
standard deviation σ. The sample mean X = ∑ X is normally distributed, where E[X ] = μ and SD(X ) = σ/√n.
n i n n
i=1

## page 51

Parameter Estimation and Gradient Descent
Parameter Estimation
Suppose for each individual with fixed input x , we observe a random response Y = g(x) + ϵ , where g is the true relationship and ϵ is
random noise with zero mean and variance σ2 .
x Y^(x) (X,Y)
For a new individual with fixed input , define our random prediction based on a model fit to our observed sample . The
2
Y Y^(x) E[(Y − Y^(x))2] = σ2 + (E[Y^(x)] − g(x)) + Var(Y^(x)).
model risk is the mean squared prediction error between and :
Suppose that input x has p features and the true relationship g is linear with parameter θ ∈ Rp+1 . Then
Y = f (x) = θ + ∑p θ x + ϵ Y^ = f (x) θ^ (X,Y)
θ 0 j j and for an estimate fit to the observed sample .
j=1 θ^
Gradient Descent
L(θ,X,Y) θ θ^ θ(0) t = 0
Let be an objective function to minimize over , with some optimal . Suppose is some starting estimate at , and
θ(t) is the estimate at step t . Then for a learning rate α , the gradient update step to compute θ(t+1) is θ(t+1) = θ(t) − α∇ L(θ(t),X,Y),
θ
where ∇ L(θ(t),X,Y) is the partial derivative/gradient of L with respect to θ , evaluated at θ(t) .
θ
SQL
SQLite syntax:
SELECT [DISTINCT]
{* | expr [[AS] c_alias]
{,expr [[AS] c_alias] ...}}
FROM tableref {, tableref}
[[INNER | LEFT ] JOIN table_name
ON qualification_list]
[WHERE search_condition]
[GROUP BY colname {,colname...}]
[HAVING search_condition]
[ORDER BY column_list]
[LIMIT number]
[OFFSET number of rows];
Syntax Description
SELECT column_expression_list List is comma-separated. Column expressions may include aggregation functions ( MAX ,
FIRST , COUNT , AVG , etc). AS renames columns. DISTINCT selects only unique rows.
FROM s INNER JOIN t ON cond Inner join tables s and t using cond to filter rows; the INNER keyword is optional.
FROM s LEFT JOIN t ON cond Left outer join of tables s and t using cond to filter rows.
FROM s, t Cross join of tables s and t : all pairs of a row from s and a row from t
WHERE a IN cons_list Select rows for which the value in column a is among the values in a cons_list .
ORDER BY RANDOM LIMIT n Draw a simple random sample of n rows.
ORDER BY a, b DESC Order by column a (ascending by default) , then b (descending).
CASE WHEN pred THEN cons ELSE alt END Evaluates to cons if pred is true and alt otherwise. Multiple WHEN / THEN pairs can be
included, and ELSE is optional.
WHERE s.a LIKE 'p' Matches each entry in the column a of table s to the text pattern p . The wildcard %
matches at least zero characters.
LIMIT number Keep only the first number rows in the return result.
OFFSET number Skip the first number rows in the return result.

## page 52

Principal Component Analysis (PCA)
The i -th Principal Component of the matrix X is defined as the i -th column of UΣ defined by Singular Value Decomposition (SVD).
X = UΣV T is the SVD of X if U and V T are matrices with orthonormal columns and Σ is a diagonal matrix. The diagonal entries of Σ ,
[s ,…,s ,0,…,0] , are known as singular values of X , where s > s for i < j and r = rank(X) .
1 r i j
Define the design matrix X ∈ Rn×p . Define the total variance of X as the sum of individual variances of the p features. The amount of
variance captured by the i -th principal component is equivalent to s2/n , where n is the number of datapoints.
i
Syntax Description
np.linalg.svd(X, full_matrices = True) SVD of X with shape (M, N) that returns u , s , vt , where s is
a 1D array of X 's singular values. If full_matrices=True , u
and vt have shapes (M, M) and (N, N) respectively;
otherwise shapes are (M, K) and (K, N) , respectively,
where K = min(M, N) .
Classification and Logistic Regression
Confusion Matrix Classification Performance
Columns are the predicted values y^ and rows are the actual classes y. Suppose you predict n datapoints.
y^= 0 y^= 1 Metric Formula Other Names
y = 0 True negative (TN) False Positive (FP) Accuracy TP+TN
n
y = 1 False negative (FN) True Positive (TP) Precision TP
TP+FP
Recall/TPR TP True Positive Rate, Sensitivity
TP+FN
FPR FP False Positive Rate, Specificity
FP+TN
An ROC curve visualizes TPR vs. FPR for different thresholds T.
x, P^ (Y = 1|x) = σ(xTθ), σ(z) = 1/(1 + e−z). θ^
Logistic Regression Model: For input feature vector θ where The estimate is the
parameter θ that minimizes the average cross-entropy loss on training data. For a single datapoint, define cross-entropy loss as
−[ylog(p) + (1 − y)log(1 − p)], where p is the probability that the response is 1.
Logistic Regression Classifier: For a given input x and trained logistic regression model with parameter θ, compute
p = P^(Y = 1|x) = σ(xTθ). y^ T
predict response with classification threshold as follows:
1 p ≥ T
y^ = classify(x) = {
0 otherwise
Clustering
K-Means Clustering: Pick an arbitrary k, and randomly place k “centers”, each a different color. Then repeat until convergence:
. Color points according to the closest center (defined as squared distance).
. Move center for each color to center of points with that color.
K-Means minimizes inertia, defined as the sum of squared distances from each datapoint to its center.
Agglomerative Clustering: Assign each datapoint to its own cluster. Then, recursively merge pairs of clusters together until there are k
clusters remaining.
A datapoint's silhouette score S is defined as S = (B − A)/max(A,B), where A is the mean distance to other points in its cluster,
and B is the mean distance to points in its closest cluster.
