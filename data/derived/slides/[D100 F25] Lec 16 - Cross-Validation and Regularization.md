# [D100 F25] Lec 16 - Cross-Validation and Regularization

- Source: `data/raw/data100/slides/[D100 F25] Lec 16 - Cross-Validation and Regularization.pdf`
- SHA-256: `E0C0E7326A1A624C1CBEDBCBEE08C7BA45F4D99018ED16305DEFB315393B46A9`
- Pages: 82

## slide 1

2649291
Join at slido.com
#2649291
Click Present with Slido or install our Chrome extension to display joining
ⓘ
instructions for participants while presenting.

## slide 2

2649291
Lecture 16
Cross-Validation, Regularization
Different methods for ensuring the generalizability of our models to unseen data.
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
2

## slide 3

📣 Announcements!
Fill out the midterm 2 availability form . Important!
2649291
Lab 7 due today.
Project A1 due tomorrow.
You will receive a custom link to the mid-semester survey via email.
● Completing the survey is a required component of Project A2 (due 10/31).
● Responses received sooner are appreciated 🙂
The Midterm 1 reschedule knocked out a lecture slot, so there may be a short supplemental
video if we don't finish today.
3

## slide 4

2649291
Feature Engineering
• One-Hot Encoding
• Polynomial Features
• Complexity and Overfitting
One-Hot Encoding
Lecture 15, Data 100 Fall 2025
4

## slide 5

Last time: One-hot Encoding
2649291
Sunday Thursday Friday Saturday
Original data
i=1 Sunday 1 0 0 0
i=2 Sunday 1 0 0 0
One-hot
encoding
i=3 Thursday 0 1 0 0
i=4 Friday 0 0 1 0
i=5 Saturday 0 0 0 1
5

## slide 6

Regression Using the One-Hot Encoding
The one-hot encoded features can then be used in the design matrix to train a model. 2649291
Raw features One-hot encoded features
Why is the bias column and intercept missing? Answered in a few slides! 6

## slide 7

Regression Using the One-Hot Encoding
Interpreting the day_Fri coefficient: 2649291
Interpretation: 0.75 is the predicted tip for
a $0 bill with 0 customers on Friday.
Not a very useful interpretation!
7

## slide 8

One-hot Encode Wisely!
Any set of one-hot encoded columns will always sum to a column of all ones: 2649291
Sunday Thursday Friday Saturday Bias
1 0 0 0 1
1 0 0 0 1
0 1 0 0 1
0 0 1 0 1
0 0 0 1 1
If we also include a bias column in the design matrix, there will be linear dependence in the
model. is not invertible, and our OLS estimate fails.
8

## slide 9

One-hot Encode Wisely!
How to resolve? 2649291
1. Designate a one-hot encoded column as a reference level and remove the column from X.
2. Do not include a bias column (i.e., remove the intercept).
3. Regularize. More later today 🙂.
or
No information is lost. The omitted column is a linear combination of the remaining columns.
This choice is about interpretation. Predictions are always the same for Options 1 and 2.
9

## slide 10

One-Hot Encoding with Omitted Column
What happens if we omit the day_Fri column and include an intercept? 2649291
Interpretation: For a $0 bill for a party of
size 0, what is the predicted tip for the
reference level day (i.e., Friday)?
Interpretation: For the same bill and group
size, how much larger are predicted
Saturday tips, relative to Friday?
More useful interpretation than before!
The omitted column approach gives
exactly the same predictions as before,
but is better for interpretability.
10

## slide 11

2649291
Demo: One-Hot Encoding
lec15.ipynb
11

## slide 12

2649291
Feature Engineering
• One-Hot Encoding
• Polynomial Features
Polynomial
• Complexity and Overfitting
Features
Lecture 15, Data 100 Fall 2025
12

## slide 13

Accounting for Curvature
We’ve seen a few cases now where models with linear features have performed poorly on 2649291
datasets with a clear non-linear curve.
MSE: 23.94
When our model uses only a single linear
feature (horsepower, or hp), it cannot
capture non-linearity in the relationship
Solution: Incorporate a non-linear feature!
13

## slide 14

Polynomial Features
We create a new feature: the square of the hp 2649291
This is still a linear model. Even though there are non-linear features, the model is linear with
respect to (though it is not linear with respect to hp).
Degree of model: 2
MSE: 18.98
Looking a lot better: Our predictions
capture the curvature of the data.
14

## slide 15

Polynomial Features
What if we add more polynomial features? 2649291
MSE continues to decrease with each additional polynomial term. Should we keep going?
15

## slide 16

2649291
Feature Engineering
• One-Hot Encoding
• Polynomial Features
• Complexity and Overfitting
Complexity and
Overfitting
Lecture 15, Data 100 Fall 2025
16

## slide 17

How Far Can We Take This?
2649291
17

## slide 18

Model Complexity
As we continue to add more polynomial features, the MSE decreases. 2649291
Equivalently: As the model complexity increases, its training error decreases.
General trend for an arbitrary dataset
Our experiment using vehicles
ESM
gniniarT
Degree of polynomial
18

## slide 19

An Extreme Example: Perfect Polynomial Fits
Given N data points with different x-values, we can always find a polynomial of degree N-1 2649291
that goes through all those points.
For example, a degree-4 polynomial curve can perfectly model a dataset of 5 datapoints.
19

## slide 20

Model Performance on Unseen Data
More realistic example: 2649291
● We are given a training dataset of just 6 data points.
● We want to train a model to then make predictions on a different set of points
We may be tempted to make a highly complex model (e.g., degree 5):
…but performs horribly on new data!
Complex model makes perfect predictions
on the training data…
20

## slide 21

Model Performance on Unseen Data
2649291
What went wrong?
● The complex model overfit to the training
data – it “memorized” the 6 training points.
● The overfitted model does not generalize
well to new data.
This is a problem: we want models that are
generalizable to “unseen” data
21

## slide 22

Model Variance
2649291
Complex models are sensitive to the specific dataset used to train them.
In other words, they have high variance, because the fitted model will vary a lot across different
training samples, even if they were are randomly drawn from the same population!
22

## slide 23

Error, Variance, and Complexity
We know that we can decrease training error by increasing model complexity 2649291
However, models that are too complex (e.g., high-degree polynomial) do not generalize well.
Underfitting Overfitting
zone zone
Our goal: Find this “sweet spot”
Error
Out-of-sample
(test) error
In-sample
(training)
error
Source
Model complexity
23

## slide 24

2649291
1. How does model performance
change on "seen" vs. "unseen" data?
2. How do we control model
Goals for this
complexity?
Lecture
Lecture 16, Data 100 Fall 2025
24

## slide 25

Where We Left Things
2649291
The last lecture introduced two concepts:
● "Unseen" data (i.e., data not used to train the model)
● Model complexity
Underfitting Overfitting
zone zone Today: Estimate "test" error with
cross-validation!
Error
Out-of-sample
Today: Identify this complexity
(test) error
In-sample sweet spot with regularization!
(training)
error
Source
Model complexity
25

## slide 26

2649291
Cross-Validation
• Training, Test, and Validation Sets
• K-Fold Cross-Validation
Regularization
• Constraining Model Parameters
• L2 Regularization (Ridge)
Agenda • L1 Regularization (LASSO)
Lecture 16, Data 100 Fall 2025
26

## slide 27

2649291
Cross-Validation
• Training, Test, and Validation Sets
• K-Fold Cross-Validation
Regularization
Training, Test, and
• Constraining Model Parameters
• L2 Regularization (Ridge)
Validation Sets • L1 Regularization (LASSO)
Lecture 16, Data 100 Fall 2025
27

## slide 28

Where We Left Things
will not perform well on data it did not encounter during training. 2649291
An overly complex model
How to quantify performance on this "unseen" data? Introduce a test set.
FYI for today: In practice, the term "test data" can refer to several things. Sometimes, it's a general reference to unseen data. Other times, it's a held-out
dataset that we only see once. We can also think of testing as the evaluation of our model "in production." (i.e, implemented in the real world)
28

## slide 29

Test Sets
A test set is a portion of our dataset that we "hold out" from model training. 2649291
● The test set is only used once: to compute the performance (MSE, RMSE, etc) of the
model after model fitting is finalized.
Our new workflow: First, perform a train-test split (see documentation ). Fit the model on the
training data. Evaluate on the test set.
Training
Full Set
Dataset Train/Test
Split
Test Set
29

## slide 30

Validation Sets
2649291
What if we are dissatisfied with our one-time test set performance? We can’t go back and
adjust our model—that's cheating!
We’d be factoring in information from the test set to redesign our model. The test set would
no longer fairly represent performance on unseen data.
Solution: Introduce a validation set.
30

## slide 31

Validation Sets
A validation set is a "held-out" portion of the training set that can be used more than once. 2649291
● Train model on training set. Evaluate model on the validation set. Adjust model. Repeat.
● At the very end, evaluate on the test set once.
Training
Training Set
Full Set
Dataset Train/Test
Validation
Validation Set
Split Split
Test Set
Test Set
31
Our final model is typically trained on the combined training and validation sets. Use all possible data!

## slide 32

Training, validation, and test error
2649291
Demo
lec16.ipynb
32

## slide 33

Updating Our Understanding of Model Complexity
Computing the validation error allows us to visualize under- and overfitting. 2649291
Our experiment using vehicles General trend for an arbitrary dataset
33

## slide 34

Updating Our Understanding of Model Complexity
2649291
Typically, as model complexity increases:
● Training error decreases
● Variance increases
● Error on validation set decreases,
then increases
Our goal: Choose the model complexity
that minimizes validation error.
Variance: How much our model changes if fit to a new random sample of data. 34

## slide 35

2649291
Cross-Validation
• Training, Test, and Validation Sets
• K-Fold Cross-Validation
Regularization
K-Fold
• Constraining Model Parameters
• L1 Regularization (LASSO)
Cross-Validation • L2 Regularization (Ridge)
Lecture 16, Data 100 Fall 2025
35

## slide 36

Issue with the standard train-validation split
2649291
What if we get an "unlucky"
Training validation set?
Training Set
Set In other words, a split that leads to
Validation an overly optimistic or pessimistic
Validation Set
Split estimate of test error?
36

## slide 37

Validation Folds
In our original validation split, we set aside x% of the training data to use for validation. 2649291
● For example, 20% of the training data is used for validation
Training Val
We could have selected any 20% portion of the training data for validation.
V V V V
2 3 4 5
In total, there are 5 non-overlapping “chunks” of data we could hold out for validation.
37

## slide 38

Validation Folds
A fold is a chunk of data. 2649291
● Our training data has 5 folds, each containing 20% of the data.
Another perspective: we actually have 5 validation sets "hidden" in our training set.
In cross-validation (CV), we evaluate the model on each of these folds.
38

## slide 39

K-Fold Cross-Validation
For a dataset with K folds: 2649291
● Pick one fold to hold out.
● Train model on data from every other fold.
● Compute the error on the held-out fold.
● Repeat for all K folds.
The cross-validation (CV) error is the average error across all K held-out folds.
Train model on Compute
all other folds MSE on V
1
Validation error #1 Validation error #2 Validation error #3 Validation error #4 Validation error #5
CV error = mean of validation errors #1 to #5 39

## slide 40

Model Selection Workflow
2649291
Validation
Set
Validation
Training
Set
Training Set
Set
Full Validation
Dataset Set
Train/Test Validation
Split Split Validation
Validation
Set
Test set Cross-Validation
Test Set
40
The picture above shows 4-fold cross validation. Number of folds can be anything greater than 1. Most often, 5 or 10.

## slide 41

Hyperparameters
Cross-validation is often used for hyperparameter selection. 2649291
Hyperparameter: A parameter of a learning process chosen by us.
● Cannot solve for hyperparameters via calculus, OLS, gradient descent, etc.
● Examples
○ Degree of polynomial model
○ Gradient descent learning rate, 𝛼
○ Regularization penalty, 𝞴 (to be introduced later this lecture)
Think of hyperparameters as
the settings on an oven.
41

## slide 42

Hyperparameter Tuning
Selecting a hyperparameter with CV: 2649291
● List out several “guesses” for the ideal hyperparameter (i.e., a "grid" of values)
● For each value, compute the CV error.
● Select the hyperparameter value with lowest CV error.
Example: Guesses for the ideal 𝛼 are 0.1, 1, and 10. We decide to apply 3-fold cross-validation.
V V V
1 1 1
Choose the hyperparameter
with lowest CV error
V V V
2 2 2
Select
V V V
3 3 3
CV error: 4.67 CV error: 7.01 CV error: 10.22 42

## slide 43

2649291
To select the best polynomial degree for
our model out of 5 possible options, how
many times will we compute the MSE on a
validation fold during 4-fold
cross-validation?
Click Present with Slido or install our Chrome extension to activate this poll
ⓘ
while presenting.

## slide 44

5 hyperparameter choices with 4-fold CV
4-fold CV requires us to fit 4 models. 2649291
Average the validation error of the 4 folds to get the CV error for one hyperparameter value.
We have 5 candidate hyperparameter values.
4 * 5 = 20
44

## slide 45

2649291
To select the best polynomial degree for
our model out of 5 possible options, how
many times would we train the model?
Click Present with Slido or install our Chrome extension to activate this poll
ⓘ
while presenting.

## slide 46

5 hyperparameter choices with 4-fold CV
4-fold CV requires us to fit 4 models. 2649291
We have 5 candidate polynomial model specifications.
4 * 5 = 20
46

## slide 47

2649291
Interlude
Lecture 16, Data 100 Fall 2025
47

## slide 48

2649291
Cross-Validation
• Training, Test, and Validation Sets
• K-Fold Cross-Validation
Regularization
Constraining
• Constraining Model Parameters
• L2 Regularization (Ridge)
Model Parameters • L1 Regularization (LASSO)
Lecture 16, Data 100 Fall 2025
48

## slide 49

Restricting Model Complexity
Model complexity must be optimized: 2649291
● Too complex: Model overfits (i.e., "memorizes" training data)
● Too simple: Model underfits
Our goal: find this "sweet spot"
How do we control complexity?
49

## slide 50

Restricting Model Complexity
Idea: Only use each feature "a little" in the model. 2649291
Regularization restricts complexity by putting a limit on the magnitudes of 𝞱 's.
𝒋
Restricting 𝞱 restricts how much each feature contributes to the model.
𝒋
Regularization
"biases" the model
towards a flat line.
50

## slide 51

Restricting Model Complexity
Regularization restricts complexity by limiting the magnitudes of the model parameters 𝞱 's. 2649291
𝒋
Example: The sum of all absolute parameters could be no larger than some number Q.
We’ve given the model a budget for how much weight it can assign to each feature.
Assign larger 𝞱 only to the most predictive features. Use your budget where it counts!
𝒋
51

## slide 52

Think Back to Gradient Descent
In gradient descent: Visualize the loss surface as a contour map. Our goal is to find the 2649291
combination of parameters that gives the lowest loss.
With no constraint, the
optimal is here.
Loss surface: Each point represents the model’s
loss for a particular combination of . We're
looking at a 3D parabolic surface from above!
We typically do not regularize the intercept .
52
We will see why shortly.

## slide 53

Constraining Model Parameters
2649291
When we apply the constraint , only parameter combinations inside the diamond
are allowed.
Q is some arbitrary number.
53

## slide 54

Constraining Model Parameters
2649291
When we apply the constraint , only parameter combinations inside the diamond
are allowed.
Under this constraint, we choose
the parameters that bring us
closest to the true minimum loss.
Q is some arbitrary number.
54

## slide 55

Smaller Q
2649291
If we change the value of Q, the region of allowed parameter combinations changes.
55

## slide 56

Larger Q
2649291
If we change the value of Q, the region of allowed parameter combinations changes.
Notice that the combination of model
parameters that brings us closest to
minimum loss has changed.
56

## slide 57

2649291
How does the size of Q
relate to model complexity?
Click Present with Slido or install our Chrome extension to activate this poll
ⓘ
while presenting.

## slide 58

Size of Q
If we change the value of Q, the region of allowed parameter combinations changes. 2649291
Small Q: 𝞱 are small in value; features Large Q: 𝞱 are large in value; features
𝒋 𝒋
→ contribute more to the model → model
only contribute a little to the model
becomes more complex.
model becomes simpler.
58

## slide 59

Size of Q
When Q is very large, our restriction essentially has no effect. The allowed region includes the 2649291
OLS solution!
59

## slide 60

2649291
If we pick a very small value
of Q, what kind of model will
we have?
Click Present with Slido or install our Chrome extension to activate this poll
ⓘ
while presenting.

## slide 61

Size of Q
When Q is very small, parameters are set to (essentially) 0. 2649291
If the model has no intercept term:
If the model has an intercept term:
Remember: The intercept term is excluded from the constraint.
Otherwise, we bias towards predicting 0 instead of the mean of Y.
61

## slide 62

Complexity and Q
2649291
Large Q:
Small Q:
● Complex model
● Simple model
● Overfitting
● Underfitting

## slide 63

2649291
Cross-Validation
• Training, Test, and Validation Sets
• K-Fold Cross-Validation
Regularization
L1 Regularization
• Constraining Model Parameters
• L1 Regularization (LASSO)
(LASSO) • L2 Regularization (Ridge)
Lecture 16, Data 100 Fall 2025
63

## slide 64

L1 Regularization
How do we actually apply our constraint ? 2649291
Recall our OLS framework: Find 𝞱 's that minimize the objective function:
𝒋
In L1 regularization: Find 𝞱 's that minimize the objective function:
𝒋
such that
64

## slide 65

L1 Regularization
By the Lagrangian Duality*, these two problems are equivalent. 2649291
Our original problem: Find 𝞱 's that minimize the objective function:
𝒋
such that
Equivalent problem: Find 𝞱 's that minimize the augmented objective function:
𝒋
*Details out of scope for Data 100; take EECS 127 to learn more
65

## slide 66

L1 Regularization
In L1 regularization, we find 𝞱 's that minimize our new objective function: 2649291
𝒋
Keep MSE on the data low… …while also keeping the size of
parameters small
𝞴 is the regularization penalty hyperparameter. When 𝞴 is large, larger 𝞱 's are penalized →
𝒋
model will adjust by reducing 𝞱 's and decreasing complexity.
𝒋
How to choose the best value for 𝞴? Cross-validation!
L1 regularization is also called LASSO: "least absolute shrinkage and selection operator".
66

## slide 67

L1 Regularized OLS in sklearn
𝞱 2649291
There is no formula (i.e., "closed form solution") for the optimal 's with LASSO.
𝒋
In sklearn, we use the Lasso model class.
● Runs gradient descent to minimize the L1 objective function.
import sklearn. linear_model as lm
lasso_model = lm.Lasso(alpha = 1 ) # alpha represents the hyperparameter lambda
lasso_model. fit (X_train, Y_train)
lasso_model. coef_
67

## slide 68

One Issue With Our Approach
Our dataset has features with wildly different numerical scales! 2649291
68

## slide 69

Coefficients From Earlier
2649291
69

## slide 70

Pitfalls of Unscaled Data
The features with larger values will naturally contribute more to Ŷ for each observation. 2649291
● Compared to hp8 , LASSO model needs to “spend” more of its parameter budget on hp
First datapoint:
The large values of hp^8 dominate the prediction.
The parameter for hp must be very large for hp to
influence the prediction.
70

## slide 71

Making Things Fair
Ideally, our data should all be on the same scale. 2649291
● One approach: Standardize the data. Subtract mean and divide by SD.
Resulting features will be all on the same scale with mean 0 and SD 1.
lasso_model_scaled = lm.Lasso(alpha= 1 )
lasso_model_scaled. fit (X_train_standardized, Y_train)
lasso_model_scaled. coef_
Why the zeroes? More shortly!
71

## slide 72

2649291
Cross-Validation
• Training, Test, and Validation Sets
• K-Fold Cross-Validation
Regularization
L2 Regularization
• Constraining Model Parameters
• L1 Regularization (LASSO)
(Ridge) • L2 Regularization (Ridge)
Lecture 16, Data 100 Fall 2025
72

## slide 73

Changing The Constraint
We could have applied a different constraint to our parameters: The sum of their squares must 2649291
be less than some number Q.
73

## slide 74

L2 Regularization
As with L1 regularization, we can express this constraint in two forms: 2649291
Original formulation:
such that
L2 objective function:
74

## slide 75

L2 Regularization
In L2 regularization, we find thetas that minimize our new objective function: 2649291
Keep MSE on the data low… …while also keeping the size of
parameters small
L2 regularization is commonly called ridge regression.
75

## slide 76

L2 Regularized OLS in sklearn
In sklearn, we use the Ridge model class. 2649291
● Runs gradient descent to minimize the L2 objective function
import sklearn. linear_model as lm
ridge_model = lm.Ridge(alpha = 1 ) # alpha represents the hyperparameter lambda
ridge_model. fit (X_train, Y_train)
ridge_model. coef_
76

## slide 77

LASSO versus ridge regression
2649291
The optimal LASSO solution often "zeroes out" 𝞱 's! See the corners of the constraint.
𝒋
77

## slide 78

H
o
w
to D
o
c n
h o
a
n t 2649291
g e
e d
it
th
e
d
e
s
ig
n
Why could it be useful to
zero out one or more
parameters?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 79

LASSO and Feature Selection
We often use L1 regularization for feature selection – features with non-zero parameters 2649291
are more informative for modeling!
● Intuition: We often achieve the lowest lost at a corner of our constraint diamond.
LASSO: “least absolute shrinkage and selection operator”
Shrink parameter sizes Select important features
Beyond Data 100 scope: Sometimes data scientists will use LASSO to select features, and then fit an unregularized
model with just the selected features. Better for interpretability since regularization biases the coefficients. 79

## slide 80

Closed Form Solution for L2 Regularization
Recall that L1 regularization has no closed-form solution. 2649291
Applying vector calculus (out of scope) allows us to find a closed-form solution for L2
regularization!
This solution exists even if is not full rank.
80

## slide 81

Summary of Regression Methods
Our regression models are summarized below. 2649291
● The objective function is what the gradient descent optimizer minimizes.
Name Model Loss Reg. Objective Function Solution
OLS Squared loss None
If is full-column rank
Ridge
Squared loss L2
Regression
LASSO Squared loss L1 No closed form
81

## slide 82

2649291
Lecture 16
Cross Validation, Regularization
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
82
