# fa23-final-solutions

- Source: `data/raw/data100/exams/fa23-final-solutions.pdf`
- SHA-256: `06F600C3501A1498DBD2400B811D7B05349420CE404FD464A56028649933FCC7`
- Pages: 40
- Answer color: `rgb(1.00, 0.00, 0.00)`

## page 1

Data 100/200, Final
Fall 2023
Name:
Email: @berkeley.edu
Student ID:
Name and SID of the person on your right:
Name and SID of the person on your left:
Instructions:
This final exam consists of 90 points spread out over 10 questions and the Honor Code
and must be completed in the 170 minutes unless you have accommodations supported by
a DSP letter.
Note that some questions have circular bubbles to select a choice. This means that you
should only select one choice. Other questions have boxes. This means you should select
all that apply. These will always have at least one correct answer. Please shade in the
box/circle to mark your answer.
You must write your Student ID number at the top of each page.
Points Breakdown:
Question Q1 Q2 Q3 Q4 Q5 Q6 Q7 Q8 Q9 Q10
Points 14 7 10 7 5 7 11 12 8 8
Honor Code [1 Pt]:
As a member of the UC Berkeley community, I act with honesty, integrity, and respect
for others. I am the person whose name is on the exam, and I completed this exam in
accordance with the Honor Code.
Signature:
1

## page 2

Data C100/C200 Final, Page 2 of 40 SID:
This page has been intentionally left blank.

## page 3

Data C100/C200 Final, Page 3 of 40 SID:
1 Fizzy Vizzies [14 Pts]
This question involves coding. All code for each part, where applicable, must be written in Python.
Assume that the pandas library is imported as pd, the numpy the library is imported as np, and
the Python regular expression library is imported as re.
The professors want to throw a picnic for all of Data 100 course staff to celebrate the end of the
semester but can’t decide which type of soda to get. They choose to consult Data 100 staff about
their favorite fizzy drinks.
(a) [2 Pts] To gauge the popularity of sodas, suppose the professors only ask the first 5 people
who show up to the weekly course staff meeting for their favorite type of soda. Assuming
that there are more than 5 members of course staff, which of the following statements are true
regarding this process? Select all that apply.
□ A. This is a simple random sample.
[ANSWER]
□ B. This is a convenience sample.
□ C. The results will likely have chance error.
□ D. The results will likely have selection bias.
[/ANSWER]
Solution:
Not everybody has the same probability of being selected for the sample, so option A is
incorrect.
Option B is correct, as this is the definition of a convenience sample.
Option C is correct because there is always a chance error whenever there is a small
sample.
Option D is correct because staff members were not randomly selected.
The professors realize it’s easier to ask the entire staff to answer a poll about their favorite sodas.
They record each staff member’s favorite soda and its flavor and each staff member’s year in school.
Each staff member only responds once, and no two staff members have the same name. The results
of this poll are stored in a pandas DataFrame named staff_poll. The first few rows are
shown below.

## page 4

Data C100/C200 Final, Page 4 of 40 SID:
(b) [1 Pt] What is the minimum set of columns that form the primary key of this dataset? Write
the label(s) of the column or group of columns.
Solution: name. There is one response (row) per person.

## page 5

Data C100/C200 Final, Page 5 of 40 SID:
(c) [1 Pt] Which variable type best describes each of the following columns of staff_poll?
Quantitative Quantitative Qualitative Qualitative
Continuous Discrete Ordinal Nominal
(i) flavor ⃝ ⃝ ⃝ [ANSWER] ⃝ [/ANSWER]
(ii) year ⃝ ⃝ [ANSWER] ⃝ [/ANSWER] ⃝
Solution: flavor contains categorical data without any inherent order.
year is mostly represented by numbers but is still a categorical variable, and it has an
inherent ranking regarding what year a person is in school.
(d) [2 Pts] The professors want to identify which sodas are a sub-type of Coca-Cola. Sodas that
fit this category either contain the sub-strings "Coke" or "Coca-Cola". The professors
store a RegEx pattern in the variable soda_pattern which extracts the following sub-
strings in the example below:
re.findall(soda_pattern, "Some people like Diet Coke or Cherry
Coke more than regular Coca-Cola")
Output: ["Coke", "Coke", "Coca-Cola"]
Which of the following RegEx patterns could be soda_pattern? You only need to worry
about the example text above and do not need to consider cases that are not present in the
example. Select all that apply.
□ A. r"Co[ke|ca\-Cola]"
[ANSWER]
□ B. r"Co\w{2}\-?\w*"
□ C. r"Coke|Coca-Cola"
[/ANSWER]
□ D. r"Co(ke|ca-Cola)"
Solution:
Option A is incorrect because it will only pick the first letter inside the brackets. So po-
tential outputs could include "Cok or "Coe".
Option B is correct. It looks for "Co" followed by two letters, then an optional dash,
and some more optional letters.
Option C looks for the two substrings we want.

## page 6

Data C100/C200 Final, Page 6 of 40 SID:
Option D is incorrect because the capturing group will only return what is inside the
parentheses. So the output of this pattern would be "ke" or "ca-Cola".
(e) [2 Pts] The professors want to know which type of soda was most popular amongst all staff
members, so they create a Series called fav_flavors using the following line of code:
fav_flavors = staff_poll["flavor"].value_counts()
Assume that the seaborn library is imported as sns and the matplotlib pyplot li-
brary is imported as plt. Which of the following lines of code will visualize the data stored
in fav_flavors? Select all that apply.
[ANSWER] □ A. sns.countplot(data=staff_poll, x="flavor") [/ANSWER]
□ B. plt.hist(fav_flavors)
□ C. sns.boxplot(x=fav_flavors.values)
[ANSWER] □ D. plt.bar(fav_flavors.index, fav_flavors.values) [/ANSWER]
Solution: fav_flavors stores how many times a categorical variable appears, which
is best visualized via a bar chart.
Option A does not use fav_flavors but essentially recreates it from the raw data by
using countplot.
Options B and C create visualizations that plot one numerical variable.
Option D is the correct way to create a bar chart.

## page 7

Data C100/C200 Final, Page 7 of 40 SID:
(f) [2 Pts] Which of the following types of visualizations are typically used to illustrate the dis-
tribution of a single quantitative variable? Select all that apply.
[ANSWER] □ A. Histogram [/ANSWER]
□ B. Scatterplot
□ C. Line Plot
[ANSWER] □ D. KDE Plot [/ANSWER]
Solution: KDE’s and histograms illustrate the distribution of one numerical variable.
Scatterplots and line plots illustrate the relationship between two numerical variables.
(g) [4 Pts] The professors are interested in filtering staff_poll to only include rows which
have an entry in the soda column that is at least 2 words and 4 characters long. We define
having two words as anything with a space character, such as "Mountain Dew".
(i) First, write a line of code to assign has_space to a Series containing boolean values
for whether or not each entry of the soda column in staff_poll contains a space
character (in your answer, please represent the space character as " ").
has_space = _______________________
Solution: staff_poll["soda"].str.contains(" ")
(ii) Next, write a line of code to create a DataFrame, which has the same structure as
staff_poll but only contains rows that have an entry in the soda column that is
at least 2 words and 4 characters long. You may assume has_space was defined
correctly.
Solution:
staff_poll[(has_space)&(staff_poll["soda"].str.len()>=4)]
Note: The parentheses around has_space is optional, but the second set of paren-
theses is required.

## page 8

Data C100/C200 Final, Page 8 of 40 SID:
2 Gradient Gala [7 Pts]
(a) [4 Pts] Suppose Tina has the following model: yˆ = 2θ + θ4θ x − e2θ1x2. If Tina decides to
0 0 1
use Mean Squared Error (MSE) as the loss function, L, to select the optimal choice of θ and
0
θ , which of the following expressions represents the gradient vector ∇ L?
1 θ
Note: Grading will be done based on the work you show in the box below. Please indicate
clearly how you calculate each item in the gradient vector.
[ANSWER]
(cid:20) (cid:80)n (cid:21)
1 2(y − 2θ − θ4θ x + e2θ1x2)(−2 − 4θ3θ x )
⃝ A. ∇ L = n(cid:80)n i=1 i 0 0 1 i i 0 1 i
θ 1 2(y − 2θ − θ4θ x + e2θ1x2) (−θ4x + 2 e2 θ1x 2)
n i=1 i 0 0 1 i i 0 i i
[/ANSWER]
(cid:20) (cid:80)n (cid:21)
2 (y + 2θ + θ4θ x − e2θ1x2)(2 + 4θ3θ x )
⃝ B. ∇ L = n(cid:80)n i= 1 i 0 0 1 i i 0 1 i
θ 2 ( y + 2θ + θ4θ x − e2θ1x2) (θ4x − 2 e2 θ1x 2)
n i=1 i 0 0 1 i i 0 i i
(cid:20) (cid:80)n (cid:21)
1 2(y − 2θ − θ4θ x + e2θ1x2)(−4θ3θ x )
⃝ C. ∇ L = n i= 1 i 0 0 1 i i 0 1 i
θ 1 (cid:80) n θ4 e2θ1x 2)(2e2 θ1x
2( y − 2 θ − θ x + )
n i=1 i 0 0 1 i i i
(cid:20) (cid:80)n (cid:21)
2 (y + 2θ + θ4θ x − e2θ1x2)(4θ3θ x − 2e2θ1x )
⃝ D. ∇ L = n i =1 i 0 0 1 i i 0 1 i i
θ 2 (cid:80) n 4θ e2θ1x 2)(4θ 3θ 2e2θ1x
(y + 2θ + θ x − x − )
n i=1 i 0 0 1 i i 0 1 i i
Solution:
First, we can set up the loss function like so:
n
1 (cid:88)
L(θ) = (y − (2θ + θ4θ x − e2θ1x2))2
i 0 0 1 i i
n
i=1
n
1 (cid:88)
= (y − 2θ − θ4θ x + e2θ1x2)2
i 0 0 1 i i
n
i=1
From here, we take the partial derivative with respect to θ , which equals:
0
n
1 (cid:88)
2(y − 2θ − θ4θ x + e2θ1x2)(−2 − 4θ3θ x )
i 0 0 1 i i 0 1 i
n
i=1
Then, we take the partial derivative with respect to θ :
1
n
1 (cid:88)
2(y − 2θ − θ4θ x + e2θ1x2)(−θ4x + 2e2θ1x2)
i 0 0 1 i i 0 i i
n
i=1

## page 9

Data C100/C200 Final, Page 9 of 40 SID:
˜
(b) [2 Pts] Tina decides to try a new loss function, L, defined based on the two model parameters
θ and θ :
0 1
˜ θ4θ e2θ1
L (θ) = 2θ + −
0 0 1
θ(0) = 1 θ(0) = 2.
Assume that we run gradient descent with and For a learning rate of
0 1
α = 0.5, θ(1).
calculate the value of Please simplify your answer.
0
θ(1)
=
0
˜ 4θ3θ
Solution: The gradient of L with respect to θ is 2 +
0 0 1
From this, we can set up the descent update rule like so:
θ(1) θ(0) 4θ(0)3 θ(0))
= − 0.5(2 +
0 0 0 1
After plugging in our given values for θ(0), we get the following:
θ(1) = 1 − 0.5(2 + 4(13)(2)) = 1 − 0.5(2 + 8) = 1 − 5 = −4
0
˜ ˆ ˜
(c) [1 Pt] Assuming that L is a convex function, where is the optimal value of θ for L in relation
0
θ(0)
to from the previous part?
0
[ANSWER]
ˆ θ(0)
⃝ A. θ <
0 0
[/ANSWER]
ˆ θ(0)
⃝ B. θ =
0 0
ˆ θ(0)
⃝ C. θ >
0 0
⃝ D. Not enough information

## page 10

Data C100/C200 Final, Page 10 of 40 SID:
˜
Solution: From the previous part, the gradient of L with respect to θ at time t = 0 is 10,
0
which is a positive number. A positive slope means the optimal value is to the left (less
than).

## page 11

Data C100/C200 Final, Page 11 of 40 SID:
3 Crust-Validation [10 Pts]
Yash feels mighty crusty and decides to bake some pies for the professors. The professors then
rate their satisfaction with the pies on a scale of 1 to 10 (10 being the highest satisfaction). Yash
records this satisfaction score and other data about the pies in a DataFrame called pies. The
first 5 rows are given below.
(a) [3 Pts] Fill in the blanks to write a line of code that generates a Series that displays the top
5 flavor and crust combinations with the highest average satisfaction.
pies.________A________[____B____].mean()._______C______[:5]
(i) Fill in blank A:
Solution: groupby(['flavor', 'crust'])
(ii) Fill in blank B:
Solution: 'satisfaction'
(iii) Fill in blank C:
Solution: sort_values(ascending = False)

## page 12

Data C100/C200 Final, Page 12 of 40 SID:
(b) [2 Pts] Yash thinks that all pies with an open_face do not have a lattice. Both columns
are binary, with 1 meaning that the pie has an open_face or lattice for that respective
column, and 0 meaning that the pie does not have an open_face or lattice for that
respective column. Select all the lines of code that return True if Yash is correct, and False
otherwise.
[ANSWER] □ A. sum(pies[pies["open_face"]==1]["lattice"])==0 [/ANSWER]
□ B. sum(pies[pies["open_face"]==0]["lattice"])==len(pies)
[ANSWER] □ C. len(pies[pies["lattice"]+pies["open_face"]>1])==0 [/ANSWER]
□ D. sum(pies["lattice"]+pies["open_face"])==pies.shape[0]
Solution:
Option A checks that there are no rows with a lattice value of 1 after filtering for pies
with an open_face value of 1.
Option B is essentially the reverse of the first choice, but we don’t care about cases where
a pie does not have an open_face.
Option C checks to ensure there are no rows where a pie has both an open_face and a
lattice because both columns would have entries of 1, which would add up to more
than 1.
Option D would return True if there were the same number of rows where both columns
were 0 and rows where both columns were 1.
(c) [3 Pts] Yash decides to train an Ordinary Least Squares (OLS) model to predict the satisfaction
score.
(i) There are 6 types of flavor of pie, 2 types of crust, and 2 professor evaluators.
Yash decides to use ONLY these columns to fit his OLS model. If he decides to one-
hot encode these columns, what is the maximum number of columns that could exist in
Yash’s design matrix X for OLS to yield a unique solution and for the sum of residuals
to equal 0?
Number of Columns =
Solution: 6 flavors + 2 crusts + 2 professors + 1 intercept column = 11. However,
we need to drop 1 column from each of the 3 one-hot encoded variables to avoid
linear dependence, so the final answer is 11 - 3 = 8.
(ii) Now Yash wants to train a new model that utilizes ONLY the numerical columns (in-
cluding lattice and open_face). What is the maximum number of columns that
could exist in Yash’s new design matrix X for OLS to yield a unique solution and for the

## page 13

Data C100/C200 Final, Page 13 of 40 SID:
sum of residuals to equal 0?
Number of Columns =
Solution: There’s a column for diameter in inches and a column for diameter in
centimeters, which would be linear combinations of one another, so we need to drop
one of them. There are 4 numerical columns + 1 intercept column - 1 of the diameter
columns = 4 total columns.
(d) [2 Pts] Yash decides to use LASSO regression with the design matrix from part 3c(ii). He
has 4 candidate values for the regularization parameter λ, and decides to use 5-fold cross-
validation to find the best λ. How many validation errors will he need to calculate?
Number of Validation Errors =
Solution: 5 folds * 4 values of λ = 20 validation errors

## page 14

Data C100/C200 Final, Page 14 of 40 SID:
4 Leg-ularization [7 Pts]
Rohan is an upstanding citizen who likes to pick up pieces of litter on the street when he goes
for a jog. He wishes to model the number of pieces he picks up (y ) from the number of miles
i
he runs (x ) and decides to use the following model:
i
yˆ = θ + θ 4xi
i 0 1
Rohan begins to track data from his last three runs and stores it in the table below.
x y
0.5 3
1 7
2 31
(a) [2 Pts] With n as the number of data points and m as the number of features, which of the
following are appropriate loss functions with L2 regularization? Select all that apply.
[ANSWER]
□ 1 (cid:80)n )2 (cid:80)m )2
A. (y − yˆ + λ (θ
n i=1 i i i=1 i
[/ANSWER]
□ B. 1 ||Y − Xθ||2 + λ||θ||2
m 2 2
□ 1 (cid:80)n )2 (cid:80)m )2
C. (y − yˆ + (λ θ
n i=1 i i i=1 i
□ 1||Y Yˆ ||2
D. − + λ||θ||
n 2 1
Solution:
Option A is the correct way to represent L2 regularization
Option B normalizes by the number of features instead of data points.
Option C squares the entire sum of the weights, not the sum of the squared weights.
Option D is a representation of L1 regularization.
(b) [3 Pts] Rohan decides to utilize LASSO Regression for his model and finds the ideal weights
ˆ ˆ 1,
to be θ = −1,θ = 2. Next, given λ = calculate the empirical risk.
0 1 2

## page 15

Data C100/C200 Final, Page 15 of 40 SID:
Answer =
Solution:
To calculate each yˆ , we feed each x into our model: yˆ = −1 + 2(4xi)
i i i
When x = 0.5, yˆ = −1 + 2(40.5) = −1 + 2(2) = 3
i i
When x = 1, yˆ = −1 + 2(41) = −1 + 2(4) = 7
i i
When x = 2, yˆ = −1 + 2(42)) = −1 + 2(16) = 31
i i
To get the left term (MSE), we square each error (|y − yˆ |), and average them:
i i
1 1
((3 − 3)2 + (7 − 7)2 + (31 − 31)2) = (0) = 0
3 3
To get the right term, we take the absolute value of each θ , take the sum, then multiply
j
by λ = 1. However, we don’t regularize on the intercept term, so we exclude θ from this
2 0
sum:
1
λ(|2|) = λ(2) = (2) = 1
2
Finally, we sum the left and right terms together to get an empirical risk of 1.

## page 16

Data C100/C200 Final, Page 16 of 40 SID:
(c) [2 Pts] Now Rohan wants to use a different model with even more features. For each of the
following subparts, select the best choice for the following scenarios.
(i) Rohan has too many features and wants to narrow down the number of features.
[ANSWER] ⃝ A. L1 Regularization [/ANSWER]
⃝ B. L2 Regularization
⃝ C. None of the above
Solution: Due to its sparseness, L1 Regularization helps remove less useful fea-
tures.
(ii) The model has a very high validation error.
⃝ A. We should increase λ
⃝ B. We should decrease λ
[ANSWER] ⃝ C. Not enough information [/ANSWER]
Solution: A high validation error could either mean our model is overfitting and too
complex or underfitting and not complex enough. Based on this information alone,
we cannot determine which of these two situations is occurring and, therefore, do
not know how to adjust λ.

## page 17

Data C100/C200 Final, Page 17 of 40 SID:
5 Variable Vibes [5 Pts]
Mir has begun to track the amount of time (in minutes) it takes for him to ride his electric skate-
board to and from class. He notices that his commute time to class can be represented as a normal
distribution with an expectation of 6 and a variance of 3. His commute time on his way back from
class can be represented as a normal distribution with an expectation of 3 and a variance of 12.
Assume that each commute is independent of all other commutes.
(a) [2 Pts] What is Mir’s expected total commute time (both directions) over a 5-day week?
Grading will be done based on the work you show in the box below.
Answer =
Solution: First, we define T as Mir’s travel time to class and F as his travel time from
class. This problem can essentially be framed as:
E[5(T + F)]
Using linearity of expectation, this can be expanded out to be:
5E[T] + 5E[F] = 5 × 6 + 5 × 3 = 45
(b) [2 Pts] What is Mir’s total commute time (both directions) variance over a 5-day week? Grad-
ing will be done based on the work you show in the box below.
Answer =

## page 18

Data C100/C200 Final, Page 18 of 40 SID:
Solution: First, we can frame this problem as trying to solve for the total variance of
10 total trips (5 to class, 5 from class). Because each commute time is independent, the
total variance is just the sum of each individual variance (the covariance between each
commute time will be 0):
5V ar(T + F)
Additionally, we know T is independent from F, so Cov(T,F) = 0, and the previous
expression simplifies as:
5V ar(T) + 5V ar(F) = 5(3) + 5(12) = 75
(c) [1 Pt] Mir decides to measure the difference between the total travel time going to class and
the total travel time leaving the class over 5 days. Which of the following describes the
relationship between the variance of this new metric and the variance in part (b)?
⃝ A. It will be greater than the variance in part (b).
[ANSWER] ⃝ B. It will be equal to the variance in part (b). [/ANSWER]
⃝ C. It will be less than the variance in part (b).
⃝ D. Not enough information.
Solution: This variance of the difference can be written as:
5V ar(T − F) = 5V ar(T) + 5V ar(−F)
= 5V ar(T) + 5V ar(−1 ∗ F) = 5V ar(T) + (−1)25V ar(F)
= 5V ar(T) + 5V ar(F)
This is the same variance as part b. Intuitively, this shows that sign does not matter within
variance.

## page 19

Data C100/C200 Final, Page 19 of 40 SID:
6 Bias-Variance Trade Offer [7 Pts]
Matthew and Brandon have photos of their pets curled up and photos of bagels. They both decide
to train models to predict whether an image shows an animal or a bagel.
(a) [1 Pt] True or False. Matthew opts to build a model to calculate the probability that each
photo depicts a bagel. If he opts to use a constant model, with the proportion of bagel photos
in the dataset as the constant, he will always achieve a model bias of 0.
⃝ A. True
[ANSWER] ⃝ B. False [/ANSWER]
Solution: While this would be an unbiased estimator (it is the mean of our data), this
only means that the expected bias is 0, but the actual bias of a given model could still
be higher. Additionally, you cannot determine the actual bias of the model from this
information alone.
(b) [1 Pt] True or False. If Matthew adds 10 more good-quality photos of bagels or pets to his
training set for his model from part (a), the model is generally less likely to overfit.
[ANSWER] ⃝ A. True [/ANSWER]
⃝ B. False
Solution: Adding more data to the training set can help it generalize more toward unseen
data.
(c) [2 Pts] Brandon trains a logistic regression model that classifies a photo as “animal” or “bagel”.
He notices that his training and validation errors are both too high. Which of the following are
reasonable methods that Brandon can try to decrease both errors? Select all that apply.
□ A. Reduce the number of features in the model.
[ANSWER]
□ B. Increase the number of features in the model.
□ C. Decrease the regularization parameter λ.
□ D. Perform further feature engineering.
[/ANSWER]
Solution:
Option A is a common way we reduce model complexity to increase bias.
Option B will make the model more complex and help with underfitting.
Option C will decrease the bias for the model, helping with underfitting.

## page 20

Data C100/C200 Final, Page 20 of 40 SID:
Option D will make the model more complex (if done right) and help with underfitting.

## page 21

Data C100/C200 Final, Page 21 of 40 SID:
Matthew decides to try a new method. He first comes up with a model h(x), which has a bias of
B and a variance of V on the original dataset. Next, he builds a new model f(x) using this process:
1. Obtain n independent, random samples from the original dataset.
2. For each dataset, train a new version of h (x) for each i from 1 to n, where h (x) was the h(x)
i 1
model trained on the first dataset and h (x) was the h(x) model trained on the nth dataset.
n
1 (cid:80)n
3. Finally, define f(x) as f(x) = h (x).
n i=1 i
(c) [3 Pts] What is the model’s bias squared of the f(x) model in terms of B and n? Grading
will be done based on the work you show in the box below.
[ANSWER] ⃝ A. B2 [/ANSWER]
⃝ B. 1B2
n
⃝ C. (B)2
n
⃝ D. nB2
Solution: Intuitively, if we are using the same model and averaging out the results, this
would not impact the bias of our aggregated model, so the bias squared of f(x) will be
the same as h(x).
Mathematically, we can prove this by setting the bias squared as follows (where g(x)
is the actual correct prediction for a given datapoint x):
n
1 (cid:88)
(E[h(x)] − g(x))2 = (E[ h (x)] − g(x))2
i
n
i=1
n n
1 (cid:88) 1 (cid:88)
= ( E[h (x)] − g(x))2
i
n n
i=1 i=1
n
1 (cid:88)
= ( (E[h (x)] − g(x)))2
i
n
i=1

## page 22

Data C100/C200 Final, Page 22 of 40 SID:
The term inside the summation is simply the bias of each h (x) model, so we can plug
i
this in to finally yield this result:
n
1 (cid:88)
= ( B)2
n
i=1
= B2

## page 23

Data C100/C200 Final, Page 23 of 40 SID:
7 The Original Was Better Than The SQL [11 Pts]
This question involves SQL databases. All code for this question, where applicable, must be
written as SQL queries. In each blank, you may write as much code as is necessary, provided it
fits the given skeleton code.
Lillian is planning a Data 100 movie night! She asks each staff member to name their favorite
movie and rate it on a scale of 1-10, and saves the results in a SQL table called favorites. Lil-
lian gathers additional information about movies, including movies that weren’t in favorites,
and stores it in another SQL table called movies.
The first 5 rows of both tables are shown below:
favorites
movies

## page 24

Data C100/C200 Final, Page 24 of 40 SID:
(a) [4 Pts] Fill in the blanks below to write a SQL query that identifies the 5 movie franchises
with the highest average IMDB ratings and at least 3 entries.
An example output is given below. The output should contain the columns: franchise
(name of the franchise), avg_imdb (average IMDB score of movies within a given fran-
chise in the movies table), and num_entries (number of movies within a given fran-
chise in the movies table).
SELECT franchise, ______________A________________
FROM movies
________________B_________________
________________C_________________
________________D_________________
________________E_________________;
(i) Fill in Blank A:
Solution: AVG(imdb) AS avg_imdb, COUNT(*) AS num_entries
(ii) Fill in Blank B:
Solution: GROUP BY franchise
(iii) Fill in Blank C:
Solution: HAVING num_movies >= 3
Alternate: HAVING num_entries > 2
(iv) Fill in Blank D:
Solution: ORDER BY avg_imdb DESC
(v) Fill in Blank E:
Solution: LIMIT 5

## page 25

Data C100/C200 Final, Page 25 of 40 SID:
(b) [4 Pts] Lillian wants to pick a movie that features a famous actor and collects data for the
table actors. The first 5 rows are shown below.
Fill in the blanks to write a SQL query to return a table that displays the name of each
actor and the latest year they appeared in a staff member’s favorite movie (name this col-
umn most_recent). Note that actors may have starred in multiple movies. An example
output is shown below.
Hint: If an actor has never appeared in a staff member’s favorite movie, they should have a
most_recent entry of NULL.
SELECT a.actor, ___________A___________
FROM favorites AS f
_____B_____ movies AS m ON ________C________
_____D_____ actors AS a ON a.title = m.title
______________E______________;
(i) Fill in Blank A:
Solution: MAX(m.year) AS most_recent
(ii) Fill in Blank B:
Solution: JOIN

## page 26

Data C100/C200 Final, Page 26 of 40 SID:
(iii) Fill in Blank C:
Solution: f.fav_movie = m.title
(iv) Fill in Blank D:
Solution: RIGHT JOIN
(v) Fill in Blank E:
Solution: GROUP BY a.actor
(c) [3 Pts] Lillian stores the average IMDB score across all movies (6.8) in a variable called
avg_all_imdb.
Fill in the blank to write a SQL query that returns a copy of the original favorites
table with an additional column named above_imdb_mean, which contains a value of
"Above" if the personal_rating is above the mean IMDB rating, "Below" if the
personal_rating is below this mean, and "Equal" otherwise.
SELECT name, fav_movie, personal_rating,
_____________________ AS above_imdb_mean
FROM favorites;
Using as many lines as you need, fill in the blank:
Solution:
CASE
WHEN personal_rating > avg_all_imdb THEN "Above"
WHEN personal_rating < avg_all_imdb THEN "Below"
ELSE "Equal"
END

## page 27

Data C100/C200 Final, Page 27 of 40 SID:
8 Double Feature [12 Pts]
Yuerou can’t believe everyone she knows only decided to watch one of Barbie or Oppenheimer.
She collects data and gives each person a label of y = 1 if a person watched Barbie, and y = 0
i i
if a person watched Oppenheimer. Assume that everybody in the dataset only watched one of the
movies. The data Yuerou collected is displayed in the following table:
X X y
:,1 :,2
1 2 1
2 -1 1
0 0 0
2 0 0
(a) [1 Pt] Is this data linearly separable?
⃝ Yes
[ANSWER] ⃝ No [/ANSWER]
Solution: There is no way to draw a line separating the points with y = 1 from those
i
with y = 0.
i
(b) [3 Pts] Yuerou trains a logistic regression model with an intercept term and finds the optimal
ˆ 1,−2]T.
model parameters to be θ = [3,
2
Suppose that we observe a new data point x = [x ,x ]T = [4,−1]T, with a corre-
new new,1 new,2
sponding y = 0. Based on the model, what is the probability that the person represented
new
by x watched Oppenheimer?
new
Note: You may leave your final answer as an expression in terms of e.
Probability:
Solution: Predicting Oppenheimer means that we predict a class of 0, so we want to
ˆ
calculate P(y = 0|x ). First, we know that:
new
ˆ ˆ
P(y = 0|x ) = 1 − P(y = 1|x )
new new

## page 28

Data C100/C200 Final, Page 28 of 40 SID:
So all we need to do is to use the sigmoid function like so:
1
ˆ [1,4,−1]T)
P (y = 1|x ) = σ([3,1/2,−2] ∗ = σ(7) =
new e−7
1 +
Note that there’s an extra 1 in the right term of our sigmoid input; this is to represent the
intercept term. From here, we take the compliment:
1
ˆ
P(y = 0|x ) = 1 −
new e−7
1 +
(c) [2 Pts] Suppose that for just this part, Yuerou decides to minimize the following loss function:
n
1 (cid:88)
L(θ) = y (y − yˆ ) + (1 − y )(y − yˆ )
i i i i i i
n
i=1
Which of the following is correct regarding this loss function? Select all that apply.
[ANSWER]
□ A. Under this loss function, worse model predictions can incur less penalty
than better model predictions.
[/ANSWER]
□ B. This loss function is the complement of accuracy (i.e., 1 − L(θ) = accuracy).
[ANSWER]
□ C. A model that always predicts yˆ = 0 will always have a loss ≥ 0.
□ D. The range of this loss function is [-1, 1].
[/ANSWER]
Solution: With this loss function, a true positive or true negative will incur a loss of 0, a
false positive will incur a loss of -1, and a false negative will incur a loss of 1
A. A false positive will have a lower loss than a true prediction (-1 vs. 0).
B. This would be true if we were to take the absolute value inside our summation. How-
ever, the false positives and false negatives can cancel each other out.
C. The only possible outcomes of a zero-predictor would be a true negative or false nega-
tive, which has losses of 0 and 1, respectively.
D. If every prediction is a false positive, then each point will have a loss of -1, and the
total loss will be n(−1) = −1. If every prediction is a false negative, then each point will
n
have a loss of 1, and the total loss will be n(1) = 1. If there is a blend of these or some
n
true predictions scattered throughout, then the total loss will be somewhere between these
values.

## page 29

Data C100/C200 Final, Page 29 of 40 SID:
(d) [2 Pts] Suppose Yuerou believes that wrongly predicting Barbie is worse than wrongly pre-
dicting Oppenheimer.
(i) Which quantity should she aim to minimize?
⃝ A. True Positives
[ANSWER] ⃝ B. False Positives [/ANSWER]
⃝ C. True Negatives
⃝ D. False Negatives
Solution: We never want to minimize true positives or true negatives. Wrongly
predicting a value of 1 is worse than wrongly predicting a value of 0. This means a
false positive is worse than a false negative.
(ii) Which evaluation metric is the BEST option to maximize in this scenario?
⃝ A. Accuracy
[ANSWER] ⃝ B. Precision [/ANSWER]
⃝ C. True Positive Rate
⃝ D. False Positive Rate
Solution:
Accuracy punishes false positives and false negatives equally, so that is not the best
fit for this scenario.
A perfect precision of 1 would mean no false positives in our predictions, mak-
ing this the best option.
True positive rate punishes false negatives, not false positives.
We want to minimize the false positives, so we don’t want to maximize the false
positive rate.
(e) [2 Pts] The table below shows a sample of validation data and predictions.
ˆ
y P(y = 1|x )
i i
1 0.52
0 0.51
1 0.89
0 0.13
0 0.72
1 0.77
What is the range of classification thresholds that maximize accuracy while having no false

## page 30

Data C100/C200 Final, Page 30 of 40 SID:
positives on this sample of the validation set? Fill in this range’s left and right bounds in the
spaces below. Please keep your answers to 2 decimal places.
Threshold Range = ( , )
Solution: Any value in the range (0.72, 0.77). The highest probability for a data point
with a true label 0 was 0.72, so the threshold had to be higher than that. Still, anything
above 0.77 would also classify the last point as a false negative and wouldn’t maximize
accuracy.

## page 31

Data C100/C200 Final, Page 31 of 40 SID:
(f) [2 Pts] Below are the ROC curves for 3 different models.
Suppose we fix the TPR to be 0.3.
(i) Which model would be most preferred?
⃝ A. Model A
[ANSWER] ⃝ B. Model B [/ANSWER]
⃝ C. Model C
⃝ D. Not enough information
(ii) Which model would be least preferred?
[ANSWER] ⃝ A. Model A [/ANSWER]
⃝ B. Model B
⃝ C. Model C
⃝ D. Not enough information
Solution: With a fixed TPR rate of 0.3, we want the curves that have the lowest FPR
at that point. B has the lowest FPR and A has the highest.

## page 32

Data C100/C200 Final, Page 32 of 40 SID:
9 PieCe-A cake [8 Pts]
(a) [2 Pts] Milad wants to learn more about Principal Component Analysis (PCA). Which of the
following statements are true? Select all that apply.
□ A. Principal component vectors always have a mean of 0.
[ANSWER]
□ B. PCA is sensitive to the scale of variables and can be influenced by outliers.
□ C. The singular values along the diagonal of Σ can be used to explain how
much variance is captured by a principal component.
[/ANSWER]
□ D. We should always pick the maximum number of principal components needed
to capture all the model variance.
Solution:
Option A is incorrect. While we do want to center our original data to perform PCA, when
we transform the data into principal components, these vectors are no longer centered at 0.
Option B is correct. This is why we center our data before performing PCA.
Option C is correct. The square of the singular value divided by the number of obser-
vations is equal to how much variance is captured.
Option D is incorrect. The more principal components we have, the more variance will be
captured, but with diminishing returns. Picking all the principal components defeats the
purpose of dimensionality reduction.
(b) [2 Pts] Use the options below to fill in the blanks and complete the following statement:
Milad trains an OLS model. As he increases the number of principal components used,
the training loss will ____(i)____ at first, then ____(ii)____ later. The test loss will
____(iii)____ at first, then ____(iv)____ later.
(i) Fill in the Blank:
⃝ A. Increase
⃝ B. Mostly stays the same
[ANSWER] ⃝ C. Decrease [/ANSWER]
(ii) Fill in the Blank:
⃝ A. Greatly increase
⃝ B. Very slightly increase
[ANSWER] ⃝ C. Very slightly decrease [/ANSWER]
⃝ D. Greatly decrease
(iii) Fill in the Blank:

## page 33

Data C100/C200 Final, Page 33 of 40 SID:
⃝ A. Increase
⃝ B. Stay the same
[ANSWER] ⃝ C. Decrease [/ANSWER]
(iv) Fill in the Blank:
[ANSWER] ⃝ A. Increase [/ANSWER]
⃝ B. Decrease
⃝ C. Oscillate between increasing and decreasing
⃝ D. Stay constant

## page 34

Data C100/C200 Final, Page 34 of 40 SID:
(c) [2 Pts] Provided the full SVD of a square full-rank matrix X is written as X = UΣV T, which
of the following matrixes are always symmetric? Select all that apply.
□ A. UTX
□ B. XV
[ANSWER] □ C. UTXV [/ANSWER]
□ D. XUTΣV
Solution: Before our analysis, let us note that given the full-rankness and squareness of
X, all matrices U,Σ,V will also be square matrices, and Σ would be a diagonal matrix
with only nonzero diagonal entries.
A is not always the correct option, provided that UTX = UTUΣV T = ΣV T is not
symmetric unless V is symmetric.
B is not always the correct option, provided that XV = UΣV TV = UΣ is not sym-
metric unless U is symmetric.
C is the correct option. Provided that X = UΣV T, we see that UTXV = Σ. Fur-
thermore, as stated before, Σ is a square matrix, and as it only has nonzero entries on its
diagonal, we see that Σ = UTXV is a symmetric matrix.
D is not always the correct option, provided that XUTΣV = UΣV TUTΣV is not guar-
anteed to be symmetric.
(d) [2 Pts] Milad makes the following plots:
A. B.

## page 35

Data C100/C200 Final, Page 35 of 40 SID:
C. D.
Which of the above plots are NOT valid scree plots? Select all that apply.
[ANSWER]
□ A
□ B
□ C
[/ANSWER]
□ D
Solution: Scree plots must always decrease, which A and B do not do. With C, the first
three PCs already capture more than 100% of the variance, which is impossible.

## page 36

Data C100/C200 Final, Page 36 of 40 SID:
10 k-Nice [8 Pts]
(a) [4 Pts] Shiny has the following dataset, where each point has two features, x and x :
1 2
x x Point Label
1 2
7 9 A
4 4 B
0 3 C
9 9 D
3 4 E
5 5 F
Shiny decides to perform k-means clustering on this dataset with 2 clusters: the left cluster
has an initial center at (3, 3), and the right cluster has an initial center at (10, 10).
(i) Which points belong to the left cluster after the first iteration? Format your answer as a
list of point labels separated by commas in alphabetical order.
Solution: B, C, E, F. These points are closer to (3, 3) than (10, 10).
(ii) Where are the clusters centered after the first iteration?
Left Cluster Center = ( , )
Right Cluster Center = ( , )

## page 37

Data C100/C200 Final, Page 37 of 40 SID:
Solution: (3, 4) and (8, 9). These are the average x and x values for the respective
1 2
clusters.

## page 38

Data C100/C200 Final, Page 38 of 40 SID:
(iii) Which points belong to the left cluster after the second iteration? Format your answer
as a list of point labels separated by commas in alphabetical order.
Solution: B, C, E, F. These points are still closer to the new left center than the new
right center.
(iv) How many points do we expect to change clusters if Shiny were to perform a third
iteration?
Number of Points =
Solution: 0. The points in the two clusters remained the same between the first and
second iterations, meaning that k-means converged.
(b) [2 Pts] Suppose now, Shiny is working with the same dataset, but with new clusters. One
cluster has points [B, C, E] and the other cluster has points [A, D, F]. For both parts, please
write your answers in the given blanks.
(i) What is the distance between these two clusters by single linkage?
Distance =
Solution: We take the distance between the two closest data points, which would
√
(cid:112)
be B and F. This distance would be (5 − 4)2 + (5 − 4)2 = 2.
(ii) What is the distance between these two clusters by complete linkage?
Distance =
Solution: We take the distance between the two farthest data points, which would
√
(cid:112)
be C and D. This distance would be (9 − 0)2 + (9 − 3)2 = 117.
(c) [2 Pts] Which of the following statements are TRUE regarding clustering? Select all that
apply.

## page 39

Data C100/C200 Final, Page 39 of 40 SID:
[ANSWER]
□ A. If we run agglomerative clustering with the same k and the same type of
linkage, we will get the same results each time.
□ B. Distortion is a version of inertia weighted by cluster size.
[/ANSWER]
□ C. When choosing the optimal k for k-means clustering, we should pick the k with
the lowest loss.
[ANSWER]
□ D. Within one iteration of k-means clustering, some clusters’ centers may move
even if other centers do not.
[/ANSWER]
Solution:
Option A is correct; k-means clustering is the type of clustering that can vary depending
on the initial centers.
Option B is the correct definition of distortion.
Option C is incorrect. We should use the elbow method.
Option D is correct. Imagine you have 3 clusters, one very far from the other two. The
other two may swap points between one another and change their centers, while the far
cluster remains the same.

## page 40

Data C100/C200 Final, Page 40 of 40 SID:
You are done with the Final! Congratulations!
Use this page to draw your favorite Data 100 moment!
