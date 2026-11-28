# fa24_finals_qs

- Source: `data/raw/data100/exams/fa24_finals_qs.pdf`
- SHA-256: `0019A4BF00D37DB87FF8F6BBD979CA31A2D9AAFDDD12600422389B0A65D39A8A`
- Pages: 30

## page 1

Data C100/200, Final
Fall 2024
Name:
Email: @berkeley.edu
Student ID:
Exam Room: , Seat Number:
Instructions:
This exam consists of 89 points spread out over 8 questions and the Honor Code certification.
The exam must be completed in 170 minutes unless you have accommodations supported by a
DSP letter. Note that you should:
• Select one choice for questions with circular bubbles. There is always at least one correct
answer. Please fully shade in the circle to mark your answer.
• For all math questions, please simplify your answer. Please also show your work if a large
box is provided.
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

Data C100/C200 Final, Page 2 of 30 SID:
This page has been intentionally left blank.

## page 3

Data C100/C200 Final, Page 3 of 30 SID:
1 Welcome to the Olympics [10 points]
DATA C100 staff are hosting a Winter Olympics event. All attendees and their tickets are described
in the DataFrame named ticket. Each attendee has one ticket. If attendees bought jackets in
the event shop, the number of jackets they bought is recorded in the DataFrame named jacket.
Each row of jacket describes one unique attendee.
The columns of ticket are as described below:
• passport_id: The attendee’s passport ID. (type = str)
• name: The attendee’s name. Attendees with different passport IDs may have the same name.
(type = str)
• ticket_type: The attendee’s ticket type. Values can be either "Economy", "Standard",
or "VIP", listed in order of increasing price. (type = str)
The columns of jacket are as described below:
• passport_id: The attendee’s passport ID. (type = str)
• name: The attendee’s name. Attendees with different passport IDs may have the same name.
(type = str)
• collar_size: The attendee’s jacket collar size. (type = np.float32)
• num_jacket_bought: The number of jackets the attendee bought. (type = np.int64)
Above is a sample of ticket Above is a sample of jacket
(a) [0.5 Pts] What type of variable is ticket_type in ticket?
⃝ Qualitative Nominal ⃝ Qualitative Ordinal ⃝ Quantitative

## page 4

Data C100/C200 Final, Page 4 of 30 SID:
(b) Xiaorui wants to know about attendee’s experiences buying jackets. He sent a survey to all
attendees in ticket.
(i) [0.5 Pts] What is the sampling frame of this survey?
⃝ All attendees who own a ticket to the event.
⃝ All attendees who visited the event shop.
⃝ All attendees who have purchased jackets
(ii) [0.5 Pts] What is the population of this survey?
⃝ All attendees who own a ticket to the event.
⃝ All attendees who visited the event shop.
⃝ Attendees who have bought jackets in the event shop.
(c) Answer the following questions about Kernel Density Estimation (KDE).
\WLVQH' \WLVQH' \WLVQH'
9DULDEOH 9DULDEOH 9DULDEOH
This KDE plot uses bandwidth This KDE plot uses bandwidth This KDE plot uses bandwidth
α = ____(x)____ α = ____(y)____ α = ____(z)____
(i) [0.5 Pts] Select the correct statement about kernel functions in a KDE process.
⃝ A kernel function has to be differentiable across its domain.
⃝ A kernel function has to be Gaussian.
⃝ A kernel function has an area under the curve of 1.
(ii) [0.5 Pts] Which of the following sequences correctly fills blanks (x), (y), (z) in the
above plot’s labels?
⃝ (x) is 0.1, (y) is 0.5, (z) is 1.5
⃝ (x) is 1.5, (y) is 0.5, (z) is 0.1
⃝ (x) is 1.5, (y) is 0.1, (z) is 0.5
(iii) [0.5 Pts] For kernel bandwidth α, let the kernel centered at observation x be K (x,x ),
i α i
and the KDE estimated distribution be f (x). When there are n datapoints in the KDE
α
process, what is the correct expression of f (x) in terms of K (x,x ) and n?
α α i
⃝ f (x) = 1K (x,x )
α n α 1
(cid:80)n
⃝ f (x) = K (x,x )
α i=1 α i
1 (cid:80)n
⃝ f (x) = K (x,x )
α n i=1 α i

## page 5

Data C100/C200 Final, Page 5 of 30 SID:
(d) An inner join between jacket and ticket on passport_id contains 52 rows.
Meanwhile, an inner join between jacket and ticket on name contains 20 rows.
Given jacket has 92 rows, and ticket has 53 rows, answer the following questions about
performing full outer joins on these two tables. If there is not enough information, write
N/A.
(i) [1 Pts] What is the number of rows from (ii) [1 Pts] What is the number of rows from
a full outer join on passport_id? a full outer join on name?
Answer: Answer:
Aneesh has a broken copy of the jacket, called jacket_miss. This broken copy has some
missing values in num_jacket_bought. No other columns have missing values.
(e) Aneesh wants to produce a contour plot that visualizes the joint distribution of collar_size
and num_jacket_bought from jacket_miss. Fill all missing values with 0. Do not
include any datapoint where the value of num_jacket_bought is higher than 10. Fill in
the blanks to achieve this:
df_to_plot = jacket_miss._____________(i)_____________
_____________(ii)_____________(
data = df_to_plot_____________(iii)_______________,
x = "collar_size", y="num_jacket_bought"
)
(i) [1 Pts] Fill in blank (i):
(ii) [0.5 Pts] Fill in blank (ii):
(iii) [1 Pts] Fill in blank (iii):

## page 6

Data C100/C200 Final, Page 6 of 30 SID:
(f) [1 Pt] Without using the above code, Aneesh produces his own contour plot of the joint dis-
tribution, as shown below:
thguob_tekcaj_mun 10
8
6
4
2
0
13 14 15 16 17 18
collar_size
Evaluate the following statements about the above plot.
⃝ True ⃝ False When num_jacket_bought is 2, collar_size has a uni-
modal distribution.
⃝ True ⃝ False To impute the missing values of num_jacket_bought, we may
interpolate those missing values using its average.
(g) Fill in the blanks to create a DataFrame with the following properties:
1. Contains all rows and columns from ticket.
2. Includes a column num_jacket_bought that contains the number of jackets bought
by attendees.
3. If an attendee did not buy any jacket, the corresponding value in num_jacket_bought
for that attendee should be NaN.
Note: Some attendees did not buy any jackets.
ticket._______________(i)_______________(
jacket,
_______________(ii)_______________
)
(i) [0.5 Pts] Fill in blank (i):
(ii) [1 Pts] Fill in blank (ii):

## page 7

Data C100/C200 Final, Page 7 of 30 SID:
2 I Will Have Order [11 points]
All code for this question must be written as SQL queries.
Before Thanksgiving, Claire invited her friends to a group dinner order. Each order contains one
protein type. Related records are organized into two tables: orders and protein_menu.
orders contains orders. Its columns are:
• order_id: The ID of the order. (type=INT)
• customer_age: The age of the order’s buyer. (type=INT)
• protein_name: The type of protein ordered. (type=VARCHAR)
• protein_lb: Pounds of protein bought in the order. (type=FLOAT)
protein_menu describes protein options and their prices. Its columns are:
• protein_name: The type of protein. (type=VARCHAR)
• price_per_lb: The price of the protein per pound. (type=FLOAT)
A sample of orders The entire protein_menu
(a) [0.5 Pts] With protein_menu as the foreign table, list the foreign key(s) of orders in
the following box:
Answer:
The following definition is used for the next page in subpart 2(b).
The customer type of an order is defined as “upper” if the buyer is at least 21 years old, “lower”
if the buyer is between 18 and 20 years old inclusive, and “child” otherwise.

## page 8

Data C100/C200 Final, Page 8 of 30 SID:
(b) Claire wants to create a SQL table called orders_with_menu. For each order, this ta-
ble contains the order_id, customer_type (containing customer type of each order),
protein_name, protein_lb, and price_per_lb.
The columns in the output table must be ordered according to the order described above. Fill
in the blanks to achieve this.
Note: All positions denoting blank (i) should be filled in with the same content.
SELECT od.order_id,
CASE
______________(i)______________ 18 THEN 'child'
______________(i)______________ 21 THEN 'lower'
______________(ii)______________ END AS customer_type,
______________(iii)______________
FROM ______________(iv)______________ protein_menu AS m
______________(v)______________;
(i) [0.5 Pts] Fill in blank (i):
This space is kept empty for scanning purposes
(ii) [0.5 Pts] Fill in blank (ii):
(iii) [1 Pts] Fill in blank (iii):
(iv) [1 Pts] Fill in blank (iv):
(v) [1 Pts] Fill in blank (v):

## page 9

Data C100/C200 Final, Page 9 of 30 SID:
For subparts 2(c) and 2(d), you may assume the table orders_with_menu from subpart 2(b)
has been correctly created. A sample of this table follows:
(c) Complete the SQL query below to create a table with the following conditions:
1. Contains all columns from orders_with_menu.
2. Adds a new column called expense that contains the total price of the order.
3. Includes only rows that have a value of expense larger than 10.
SELECT ____________(i)____________ FROM orders_with_menu
____________(ii)____________;
This space is kept empty for scanning purposes
(i) [1 Pts] Fill in blank (i):
(ii) [1 Pts] Fill in blank (ii):

## page 10

Data C100/C200 Final, Page 10 of 30 SID:
(d) Complete the SQL query below to find the customer type with the highest total turkey pur-
chases in pounds, excluding customer types with fewer than 5 orders of turkey. Assume each
customer type has a unique total turkey purchase in pounds.
Hint: Your output should only contain one row containing the customer type you found.
SELECT customer_type FROM orders_with_menu
____________(i)____________
____________(ii)____________
____________(iii)____________
ORDER ____________(iv)____________
____________(v)____________;
(i) [1 Pts] Fill in blank (i):
This space is kept empty for scanning purposes
(ii) [1 Pts] Fill in blank (ii):
(iii) [1 Pts] Fill in blank (iii):
(iv) [1 Pts] Fill in blank (iv):
(v) [0.5 Pts] Fill in blank (v):

## page 11

Data C100/C200 Final, Page 11 of 30 SID:
3 Skater and Critic [18 points]
We have skate_record, a DataFrame where each row describes a skating performance with
the following columns:
• critic_1: Critic 1’s rating on the performance. (type = numpy.int64)
• critic_2: Critic 2’s rating on the performance. (type = numpy.int64)
• comment: An audience comment on that performance. (type = str)
• self_rating: The skater’s self-rating on the performance. (type = numpy.int64)
All ratings are between 0 to 100 inclusive. A sample of skate_record is shown below:
(a) Given the following statistics of critic_1:
Statistic Mean Standard Deviation Median
Value 85 13 82
For a constant model that predicts critic_1, fill in the correct values:
(i) [0.5 Pts] What is the model’s optimal (ii) [0.5 Pts] What is the model’s optimal
predicted value with L1 loss? predicted value with L2 loss?
ˆ ˆ
θ = θ =
(b) [1 Pt] Training the above model with L2 loss, Rose found a model bias of 3, a model variance
of 5, and a model risk of 15. Calculate the observational variance of this model.
Observational Variance = __________

## page 12

Data C100/C200 Final, Page 12 of 30 SID:
(c) Fill in the blanks to add the two following columns to skate_record:
• number_of_W: The number of words where an uppercase W is surrounded by 1 or more
adjacent uppercase letters on each side (e.g., UWU, OWNed, SHOWDOWN) in comments.
• mean_Q: The average of two critics’ ratings for each row.
You are not allowed to use functions from the library re in this subpart (3(c)).
skate_record["number_of_W"] = (
__________(i)__________.findall(__________(ii)__________)
.__________(iii)__________()
)
__________(iv)__________ = (__________(v)__________) / 2
(i) [1 Pts] Fill in blank (i):
This space is kept empty for scanning purposes
(ii) [2 Pts] Fill in blank (ii):
(iii) [0.5 Pts] Fill in blank (iii):
(iv) [0.5 Pts] Fill in blank (iv):
(v) [0.5 Pts] Fill in blank (v):

## page 13

Data C100/C200 Final, Page 13 of 30 SID:
(d) [2 Pts] We now use the following model equation to predict self_rating:
(cid:92) ˆ ˆ
self _rating = θ + θ × critic_1
0 1
ˆ
For each action, determine whether it would change the θ value.
1
⃝ True ⃝ False Subtracting all values of critic_1 by its median.
⃝ True ⃝ False Dividing all values of critic_1 by 2.
⃝ True ⃝ False Using the square of critic_1 as the predictor variable.
⃝ True ⃝ False Subtracting all values of self_rating by its mean.
(e) We now use the following model to predict self_rating:
d
(cid:92) (cid:88)
self _rating ˆ ˆ (critic_1)i
= θ + θ ×
0 i
i=1
and trains it with L2 regularization and hyper-parameter λ. We perform 4-fold cross-validation
and find the following table of cross-validation errors for each (λ, d) pair:
λ = 0.01 λ = 0.05 λ = 0.1
d = 1 5.5 1.6 2.5
d = 2 5 0.6 3.3
d = 3 6.5 3.5 6.3
(i) [1 Pts] How many times do we need to evaluate a model on a validation set to construct
the above table?
Answer = _________________
(ii) [1 Pts] From the above table, which pair of hyperparameters (λ,d) is expected to lead
to the highest model bias squared?
Answer: (λ = _________, d = _________)
(iii) [1 Pts] From the above table, which pair of hyperparameters (λ,d) is expected to lead
to the highest model variance?
Answer: (λ = _________, d = _________)

## page 14

Data C100/C200 Final, Page 14 of 30 SID:
(f) [1 Pt] We now train the following model to predict self_rating:
(cid:92) ˆ ˆ (critic_1)2
self _rating = θ × (critic_1) + θ ×
1 2
Evaluate the following statements about training this model with L1 regularization.
ˆ ˆ
⃝ True ⃝ False The optimal values of θ and θ have closed-form solutions.
1 2
⃝ True ⃝ False With regularization hyper-parameter λ, the objective function of this
ˆ ˆ
model is augmented by adding λ(θ + θ ).
1 2
(g) [1.5 Pts] We now train the following model to predict self_rating:
(cid:92) ˆ ˆ (critic_1)2
self _rating = θ + θ ×
0 1
ˆ ˆ
We find the following optimal parameters for the model: θ = 2, θ = 1.
0 1
We evaluate our model on the following dataset:
Using ridge regression with hyper-parameter λ = 1, what is the empirical risk of our model
3
on the above dataset?
Answer = _________________

## page 15

Data C100/C200 Final, Page 15 of 30 SID:
(h) [1 Pt] We would like to investigate the following model to predict self_rating. We train
it with L2 loss:
(cid:92) ˆ ˆ
self _rating = θ + θ × critic_1
0 1
To test the null hypothesis that θ = 0, we use bootstrap samples drawn from skate_record.
0
Evaluate the following statements about this inference process.
⃝ True ⃝ False Bootstrap samples are sampled with replacement from the dataset.
ˆ
⃝ True ⃝ False If the 95% confidence interval of θ from the bootstrapped samples
0
includes 0, then the true value of θ is 0.
0
(j) [3 Pts] We now use a subset of skate_record to train the following model:
(cid:92) ˆ ˆ ˆ
self _rating = θ + θ × (critic_1) + θ × (critic_2)
0 1 2
The correlation matrix for the predictor and response variables in our subset of skate_record
is shown below:
1.0
critic_1 1.00 -0.70 0.10
0.5
critic_2 -0.70 1.00 -0.75
0.0
self_rating 0.10 -0.75 1.00
0.5
critic_1 critic_2 self_rating
Based on the above correlation matrix, evaluate the following statements about our model.
⃝ True ⃝ False The selected features make our model prone to collinearity.
⃝ True ⃝ False In our subset, critic_2 is a more helpful predictor variable than
critic_1.
⃝ True ⃝ False If the model’s solution is non-unique, critic_1 must be a scalar
multiple of critic_2 for all rows.
⃝ True ⃝ False There needs to be at least 2 distinct data points for having a unique
model solution.
⃝ True ⃝ False If the model’s solution is unique, standardizing critic_1 and
⃗
critic_2 ˆ
results in different values for θ .
⃝ True ⃝ False If the model’s solution is unique, standardizing critic_1 and .
(cid:92)
critic_2 results in different values for self_rating

## page 16

Data C100/C200 Final, Page 16 of 30 SID:
4 So... How Many of You Came to the Discussion? [6 points]
We have discussions, a DataFrame where each row describes one discussion section with
the following columns:
• dist_from_bell: Distance between discussion section location and the Campanile in
meters. (type=np.float32)
• section_no: The week of the discussion section, between 1 and 13 inclusive.
(type=np.int64)
• weather: Weather during discussion section. Can be "sunny", "cloudy", or "rainy".
(type=str)
• attendance_rate: The attendance rate of the discussion section, between 0 and 1 in-
clusive. (type=np.float32)
A sample of discussions is shown below:
(a) [1.5 Pts] Evaluate the following statements about training a ridge regression model with reg-
ularization hyper-parameter λ.
⃝ True ⃝ False As λ increases, model variance tends to 0.
⃝ True ⃝ False As λ decreases, observational variance tends to 0.
⃝ True ⃝ False When λ = 0, there always exists a unique model solution.
(b) [1.5 Pts] Sam uses the following model to predict attendance_rate:
(cid:92) ˆ ˆ ˆ
attend ance_rate = θ + θ × (dist_from_bell) + θ × (section_no)
0 1 2
Sam one-hot encoded weather into three new features. Evaluate the following statements.
⃝ True ⃝ False If Sam adds all three one-hot encoded features to his current model,
a unique OLS solution will not exist.
⃝ True ⃝ False If Sam adds any one of the three one-hot encoded features to his
current model, the model bias squared will increase.
⃝ True ⃝ False With the same training set, adding more features to Sam’s model will
not result in higher training loss.

## page 17

Data C100/C200 Final, Page 17 of 30 SID:
(c) Sam uses the following model to predict attendance_rate:
(cid:92) ˆ ˆ ˆ
attend ance_rate = θ + θ × (dist_from_bell) + θ × (section_no)
0 1 2
He trains three versions of this model: one without regularization, one with L1 regularization,
and one with L2 regularization. He finds different optimal parameters from each version of
⃗ ⃗ ⃗
ˆ(a), ˆ(b), ˆ(c).
training: θ θ and θ
     
0 1 0.05
⃗ ⃗ ⃗
ˆ(a) ˆ(b) ˆ(c)
θ = 0.1, θ = 0.5, θ = 0.08
0 2 0.03
(i) [0.5 Pts] The optimal parameter from training without regularization is most likely:
⃗ ⃗ ⃗
ˆ(a) ˆ(b) ˆ(c)
⃝ θ ⃝ θ ⃝ θ
(ii) [0.5 Pts] The optimal parameter from training with L1 regularization is most likely:
⃗ ⃗ ⃗
ˆ(a) ˆ(b) ˆ(c)
⃝ θ ⃝ θ ⃝ θ
This space is kept empty for scanning purposes
(iii) [0.5 Pts] The optimal parameter from training with L2 regularization is most likely:
⃗ ⃗ ⃗
ˆ(a) ˆ(b) ˆ(c)
⃝ θ ⃝ θ ⃝ θ
(d) [1.5 Pts] Malavikha trains the following model without regularization:
√
(cid:92) ˆ ˆ (dist_from_bell)2 ˆ
attend ance_rate = θ + θ × + θ × section_no
0 1 2
After applying bootstrapping to this model, Malavikha observed a high model bias squared.
Evaluate whether the following suggestions can reduce model bias squared.
⃝ True ⃝ False Remove the intercept from this model.
⃝ True ⃝ False Train the model with regularization instead.
⃝ True ⃝ False Use dist_from_bell as an additional predictor variable.

## page 18

Data C100/C200 Final, Page 18 of 30 SID:
5 I’m Not Throwin’ Away My Shot [10 points]
Answer the following questions to help Shreya prepare for archery competitions.
(a) [1 Pt] Evaluate the following statements about the advantages of using stochastic gradient
descent on a convex loss function.
⃝ True ⃝ False With the same initialization and number of epochs, stochastic gradi-
ent descent can find lower loss than batch gradient descent.
⃝ True ⃝ False Stochastic gradient descent is computationally more expensive per
update than batch gradient descent.
(b) [3 Pts] To adjust her bowstring, Shreya uses the following model with parameters θ and θ :
1 2
yˆ = θ θ x
2 1
Shreya came up with the following loss function to optimize:
L(yˆ,y) = yˆ − θ y
2
Perform one iteration of stochastic gradient descent on this loss function with learning rate
α = 0.5 to obtain the parameters at iteration t + 1. The parameter values at iteration t and the
datapoint to compute gradients with are:
θ(t) = 3,θ(t) = π, (x,y) = (2,1)
1 2
Grading will be done based on your work in the box below.
θ(t+1) _________________, θ(t+1) _________________
= =
1 2

## page 19

Data C100/C200 Final, Page 19 of 30 SID:
(c) Shreya collected the following data about her points from the competition:
Probability of scoring this value Obtained points
0.25 0
0.5 10
0.25 12
(i) [1 Pts] What is the expected number of points Shreya scores from the competition?
Grading will be done based on your work in the box below.
Answer = _________________
This space is kept empty for scanning purposes
(ii) [2 Pts] What is the standard deviation in the number of points Shreya scores from the
competition? Grading will be done based on your work in the box below.
Answer = _________________

## page 20

Data C100/C200 Final, Page 20 of 30 SID:
(d) Shreya wants to model her rate of perfect shots using the estimator:
X
pˆ =
n
X is a random variable that represents the number of times Shreya makes a perfect shot out
of n trials. Each trial is independent.
Let the actual probability of Shreya making a perfect shot be an unknown constant p. For each
subpart below, grading will be done based on the work you show in the boxes below.
(i) [2 Pts] What is the variance of pˆ? Express and simplify your answer in terms of n, pˆ,
p, and any real number.
Answer = _________________
(ii) [1 Pts] What is the bias of this estimator: E[pˆ]−p? Express and simplify your answer
in terms of n, pˆ, p, and any real number.
Answer = _________________

## page 21

Data C100/C200 Final, Page 21 of 30 SID:
6 But Would O-Ski Lose? [17 points]
The dataset hockey_record describes the performance data of ice hockey teams across many
games. The columns of hockey_record are as described below:
• team_name: The team name. (type = str)
• game_id: The ID of the game. (type = np.int64)
• aggressiveness: The team’s aggressiveness in this game. All values are between 0 and
10 inclusive, with 0 being the least aggressive. (type = np.float32)
• luck: The luckiness of the team in this game. All values are between 0 and 10 inclusive,
with 0 being the least lucky. (type = np.float32)
• defensiveness: The defensiveness of the team in this game. All values are between 0
and 10 inclusive, with 0 being the least defensive. (type = np.float32)
• won: Indicates if the team won the game: 0 for a loss and 1 for a win. (type = int)
A sample of hockey_record is shown below:
(a) [1 Pt] Evaluate the following statements about training a logistic regression model on a lin-
early separable dataset.
⃝ True ⃝ False It is possible to find a classifier that achieves 100% accuracy.
⃝ True ⃝ False For all linearly separable datasets, there exists a finite number of op-
timal solutions for model parameters.

## page 22

Data C100/C200 Final, Page 22 of 30 SID:
(b) [1 Pt] Evaluate the following statements about components of a logistic regression model.
⃝ True ⃝ False For any t ≥ 0, the sigmoid function σ satisfies σ(t) ∈ [0.5,1).
⃝ True ⃝ False In binary classification, a logistic regression model can predict the
probability of a datapoint belonging to class 0.
(c) [1 Pt] Jessica designed the following loss function to optimize her logistic regression model.
(cid:2) (cid:0) p)3(cid:1)(cid:3)
L(θ) = − y log(p) + (1 − y)log (1 −
Where p is the probability that the corresponding datapoint belongs to class 1.
Evaluate the following statements about L and cross-entropy loss.
⃝ True ⃝ False The loss function L incurs more cost on making false positive pre-
dictions than cross-entropy loss.
⃝ True ⃝ False Whenever a logistic regression model classifies a datapoint into class
0, the loss component y log(p) is equal to 0.
(d) Fill in the blanks to create a DataFrame that contains all rows from hockey_record
where aggressiveness is greater than 7 and the team’s luck average across all games is
greater than 5.
(
hockey_record[_____________(i)_____________]
.groupby("team_name")
.__________(ii)__________(__________(iii)__________ 5)
)
(i) [1 Pts] Fill in blank (i):
(ii) [0.5 Pts] Fill in blank (ii):
(iii) [1 Pts] Fill in blank (iii):

## page 23

Data C100/C200 Final, Page 23 of 30 SID:
(e) [2 Pts] What will happen to a logistic regression classifier’s metrics if the classifier’s thresh-
old is lowered? Evaluate the following statements.
⃝ True ⃝ False The precision will never increase.
⃝ True ⃝ False The recall will never decrease.
⃝ True ⃝ False The confidence our model needs to predict yˆ = 1 will increase.
⃝ True ⃝ False The classifier becomes closer to a perfect predictor.
(f) [1.5 Pts] The RoC curve of Jessica’s logistic regression model is shown below:
5HFHLYHU2SHUDWLQJ&KDUDFWHULVWLF5R&&XUYH
HWD5HYLWLVR3HXU7
$&&,'(17$//<63,//('&2))((+(5(
The RoC curve is plotted correctly. However, the x-axis label of the plot is incorrect.
Evaluate the following statements regarding the above RoC curve and the model it describes.
⃝ True ⃝ False The x-axis measures the proportion of datapoints belonging to Class
0 that were classified into Class 1.
⃝ True ⃝ False A classifier that randomly predicts p(y = 1) to be uniformly between
0 and 1 for all data points would have an area under the ROC curve
that’s lower than the area under the above ROC curve.
⃝ True ⃝ False Only a perfect predictor’s ROC curve can contain the point (0,1) on
the ROC curve.
(g) Jessica’s logistic regression model makes predictions on a test set and outputs the following
results. What are the values of the following metrics on these datapoints?
True Label 1 1 1 0 0 1 0 1 1
Prediction 1 0 1 0 0 0 1 1 1
(i) [1 Pts] The model’s recall: (ii) [1 Pts] The model’s False Positive Rate:
Recall: FPR:

## page 24

Data C100/C200 Final, Page 24 of 30 SID:
For subparts 6(h) and 6(j), we use a logistic regression model to predict if a team wins or not. This
model is called Model D, and uses the following model to predict the probability that a team wins:
1 1
ˆ ˆ aggressiveness ˆ luck); ˆ ˆ ˆ
P(y = 1|⃗x) = σ(θ + θ × + θ × θ = 1,θ = ,θ =
0 1 2 0 1 2
2 3
(h) [2 Pts] Using Model D, what’s the predicted probability that the team in Datapoint F doesn’t
win? Grading will be based on your work below. Your answer must not include σ.
Answer = __________________
(j) The following classifier has a 100% validation accuracy:
1 1
classify yˆ = 1 when × (aggressiveness) + × (luck) ≥ 1
4 6
(i) [2 Pts] Setting the threshold of Model D to a value T makes Model D have the same
D
decision boundary as the above classifier. What is T ? You may use σ in your answers.
D
T = ____________
D
(ii) [2 Pts] If the validation set contains datapoints from Class 1, what is the largest known
range of logistic regression thresholds T for Model D to achieve 100% validation accu-
racy? Express your answer as an interval. You may use σ in your answers.
Note: An interval can appear in one of these formats: (x,y), (x,y], [x,y), [x,y]
Answer = _____________,_____________

## page 25

Data C100/C200 Final, Page 25 of 30 SID:
7 PCA in Cooking [7.5 points]
Minoli is using PCA to find two-dimensional representations of cooking show contestants. She
collected the following dataset, cooks, where each row describes a contestant. cooks has the
following columns:
• license_grade: The contestant’s culinary license grade, between 1 and 3 inclusive.
(type=np.int64)
• num_stores: Number of restaurants the contestant owns. (type=np.int64)
• avg_ratings: Contestant’s online rating, between -5 and 5 inclusive. (type=np.float32)
• num_points: Total number of points the contestant won in the show, between 0 and 5
inclusive. (type=np.float32)
Below is a sample of cooks:
(a) [1.5 Pts] Evaluate the statements below based on the following scree plot that Minoli obtained
from applying PCA on cooks:
Scree Plot
0.8
oitaR
0.6
ecnairaV
0.4
denialpxE
0.2
0.0
1 2 3 4
Principal Components
⃝ True ⃝ False We should use 2 principal components for PCA on this dataset.
⃝ True ⃝ False The rank of this dataset is at least 4.
⃝ True ⃝ False There can be 5 principal components for cooks.

## page 26

Data C100/C200 Final, Page 26 of 30 SID:
(b) [1.5 Pts] Given matrix X has a singular value decomposition of X = USV T, evaluate the
following statements regarding the properties of matrices U, S, and V .
⃝ True ⃝ False The columns of matrix U are always the eigenvectors of XTX.
⃝ True ⃝ False S is a diagonal matrix.
⃝ True ⃝ False The first row of V is the direction of maximum variance.
Your answers in subparts 7(c), 7(d) should be based on the information below.
Angela collected a dataset of 3 data points. Upon applying PCA to this dataset, Angela obtains
matrices U, S, and V . For your convenience, matrices U and V have been rounded:
     
0.8 0.6 0 4 0 0 0.8 −0.3 −0.3
U ≈ −0.4 0.6 −0.7,S = 0 1 0,V ≈ 0.4 0.6 0.6 
−0.4 0.6 0.7 0 0 0 0 0.7 −0.7
This space is kept empty for scanning purposes
(c) Answer the following questions about using principal components based on the rounded re-
sults of PCA above. Grading will be done based on your work in the box below.
(i) [0.5 Pts] What is the component score of the first principal component?
Answer = _________________
(ii) [0.5 Pts] What is the variance captured by the second principal component?
Answer = _________________
(iii) [0.5 Pts] What is the reconstruction loss from using 2 principal components?
Answer = _________________

## page 27

Data C100/C200 Final, Page 27 of 30 SID:
(d) [3 Pts] The dataset Angela used to compute the above PCA is as follows:
Angela receives a new contestant’s performance as shown below:
What is this contestant’s coordinate (x,y) on a PCA plot based on Angela’s PCA results from
the previous page? Grading will be done based on the work you show in the box below.
This space is kept empty for scanning purposes.
(x,y) = ______________________________

## page 28

Data C100/C200 Final, Page 28 of 30 SID:
8 Soccer Player Cluster [8.5 points]
Using unsupervised learning algorithms, Abby obtained two-dimensional representations for four
soccer teams:
,FHEHUN
3DQGDV
Team Name Two-dimensional Coordinates
Team O-Ski (1,1)
<
Team SantaQlaus (3,1)
Team Pandas (5,4)
Team Ice-berk (1,5) 26NL 6DQWD4/DXV
;
Your work in the above coordinate plane will not be graded.
Abby wants to cluster the above two-dimensional representations.
(a) Abby wants to use k-Means clustering to group teams into two clusters, A and B. Initially,
cluster A has a center at (0,5), and cluster B has a center at (6,0).
(i) [1 Pts] Which cluster is Team SantaQLaus assigned to in the first iteration of k-Means
clustering?
⃝ Cluster A
⃝ Cluster B
(ii) [1 Pts] Which cluster is Team Pandas assigned to in the second iteration of k-Means
clustering?
⃝ Cluster A
⃝ Cluster B
(iii) In the following blanks, write the centers of each cluster when the algorithm converges.
(i) [1 Pts] Center of cluster A at conver- (ii) [1 Pts] Center of cluster B at conver-
gence: gence:
(cid:16) (cid:17) (cid:16) (cid:17)
, ,

## page 29

Data C100/C200 Final, Page 29 of 30 SID:
For your convenience, the data points of each team are repeated below:
,FHEHUN
3DQGDV
Team Name Two-dimensional Coordinates
Team O-Ski (1,1)
<
Team SantaQlaus (3,1)
Team Pandas (5,4)
Team Ice-berk (1,5) 26NL 6DQWD4/DXV
;
Your work in the above coordinate plane will not be graded.
This space is kept empty for scanning purposes
(b) Next, Abby uses hierarchical agglomerative clustering to cluster teams together.
(i) [1.5 Pts] If Abby uses single linkage, up to the iteration where there are two clusters,
which teams are in the same cluster as Team Pandas?
⃝ True ⃝ False Team Ice-berk
⃝ True ⃝ False Team O-Ski
⃝ True ⃝ False Team SantaQlaus
(ii) [1.5 Pts] If Abby uses complete linkage, up to the iteration where there are two clusters,
which teams are in the same cluster as Team O-Ski?
⃝ True ⃝ False Team Ice-berk
⃝ True ⃝ False Team Pandas
⃝ True ⃝ False Team SantaQlaus
(c) [1.5 Pts] Evaluate the following statements regarding assessments of clustering outcomes.
⃝ True ⃝ False The elbow method can be used to choose a value for k in k-Means
clustering.
⃝ True ⃝ False A data point with a high silhouette score is far from other points in
its cluster.
⃝ True ⃝ False Dendrograms present the process of hierarchical agglomerative clus-
tering as trees.

## page 30

Data C100/C200 Final, Page 30 of 30 SID:
You are done with the final! Congratulations!
Draw next semester’s DATA 100/200 Logo OR your favorite DATA 100/200 memories!
