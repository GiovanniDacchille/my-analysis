# [D100 F25] Lec 15 - Gradient Descent II & Feature Engineering

- Source: `data/raw/data100/slides/[D100 F25] Lec 15 - Gradient Descent II & Feature Engineering.pdf`
- SHA-256: `CC2B7F6402CE79FC4B3FB290B5EE63177C81B3C2F0AD62F55F03AD90C9149FE8`
- Pages: 68

## slide 1

4168159
Join at slido.com
#4168159
Click Present with Slido or install our Chrome extension to display joining
ⓘ
instructions for participants while presenting.

## slide 2

4168159
LECTURE 15
Gradient Descent - Part 2
& Feature Engineering
Building models in code. Transforming data to improve model performance.
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
2

## slide 3

📣 Announcements!
4168159
Unfortunate news: The Soda computer labs may not be repaired until after midterm 2.
This issue is out of our control.
Midterm 2 (50 min) will now take place on paper.
Three sessions w/ randomized exam Qs:
1. Thu 11/20 at 11am
2. Thu 11/20 at 6:30pm
3. Thu 11/20 at 8pm
The most important thing for you to do ASAP:
Fill out the midterm 2 availability form .
If you don't, you will be randomly assigned to one of the three sessions.
Please read the Ed post about these changes before reaching out with questions. 3

## slide 4

📣 Announcements!
Lab 7 deadline pushed to Thursday due to DataHub issues. 4168159
Project A1 is still due on Friday! It has been released since 10/16 🙂
4

## slide 5

Model Implementation
4168159
?
Question & Data
Problem Acquisition
Formulation
Prediction and Exploratory
Inference Data Analysis
Reports, Decisions,
and Solutions
Model Implementation I: Model Implementation II:
scikit-learn Gradient descent II
Gradient Descent I Feature Engineering
5

## slide 6

4168159
• Gradient descent on multi-dimensional
models
• Batch, mini-batch, and stochastic gradient
Gradient descent on
descent
• Feature Engineering
multi-dimensional
• One-Hot Encoding
• Polynomial Features
models • Complexity and Overfitting
Lecture 15, Data 100 Fall 2025
6

## slide 7

Last Lecture: Optimization on Loss Functions
Recall: When modeling, we aim to identify the model parameters that minimize a loss function. 4168159
Goal: choose the value of that minimizes , the model’s loss on the dataset
7

## slide 8

Last Lecture: From Arbitrary Functions to Loss Functions
Goal: Choose the value of that minimizes , the model’s loss on the dataset= 4168159
To reduce loss, adjust 𝜃 in the direction
The 1D gradient descent algorithm:
of the opposite sign of the derivative.
When derivative is positive, increasing 𝜃
by a little will increase loss.
Coarse definition of a
So, to reduce loss, decrease 𝜃.
derivative: What happens
to output when we
increase input by a little?
When derivative is negative, increasing 𝜃
by a little will decrease loss.
So, to reduce loss, increase 𝜃.
8

## slide 9

Last Lecture: Gradient Descent in Multiple Dimensions
Recall our 1D update rule: 4168159
Now, for models with multiple parameters, we work in terms of vectors:
Gradient vector of L(𝜃)
Written in a more compact form:
9

## slide 10

4168159
Suppose the gradient of the loss function
Lθ_0, θ_1) at a particular combination of
θ_0 and θ_1 is 3 2. Which of the
following is true?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 11

Interpreting a 2D gradient
θ 4168159
Gradient element 1: If I were to barely increase , how does loss change?
0
θ
Gradient element 2: If I were to barely increase , how does loss change?
1
If I increase 𝜃 by a little, loss will decrease.
0
If I increase 𝜃 by a little, loss will increase.
1
11

## slide 12

H
o
w
to D
o
c n
h o
a
n t 4168159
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
Suppose the gradient of the loss function
Lθ_0, θ_1) at a particular combination of
θ_0 and θ_1 is 3 2. What should I do to
decrease loss?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 13

Interpreting a 2D gradient
θ 4168159
Gradient element 1: If I were to barely increase , how does loss change?
0
θ
Gradient element 2: If I were to barely increase , how does loss change?
1
If I increase 𝜃 by a little, loss will decrease. To reduce loss, increase 𝜃 by a little.
0 0
If I increase 𝜃 by a little, loss will increase. To reduce loss, decrease 𝜃 by a little.
1 1
13

## slide 14

Last Lecture: The Gradient Vector
On a 3D (or higher) loss surface, the gradient is a vector of partial derivatives. 4168159
A bird’s eye view from above:
L(θ)
θ
1
θ
0
always points towards the
downhill direction of the surface.
Note: The partial derivatives above are the length+direction
of each component of the gradient vector.
Note: The 2D gradient is not tangent to the 3D loss surface!
14

## slide 15

Last Lecture: Visually interpreting a gradient descent rule
θ 4168159
Gradient element 1: If I were to barely increase , how does loss change?
0
θ
Gradient element 2: If I were to barely increase , how does loss change?
1
L(θ)
θ
1
θ
0
Gradient descent update rule
15

## slide 16

Putting It All Together: Gradient Descent for an OLS model with p=2 and no intercept
4168159
Model+loss
???
Compute the gradient at each time step
Gradient descent update rule
1166

## slide 17

You Try:
4168159
17

## slide 18

You Try:
4168159
18

## slide 19

Putting It All Together: Gradient Descent for an OLS model with p=2 and no intercept
4168159
Model+loss
Compute the gradient at each time step
See skipped slides for derivation! Nothing new.
Gradient descent update rule
1199

## slide 20

Gradient Descent with 3D Loss Surface
4168159
Demo Slides
lec13.ipynb
20

## slide 21

Similar Local Minima Concerns with Non-Convex 3D Loss Surfaces!
4168159
Image Credit: Narges Norouzi 21

## slide 22

4168159
• Gradient descent on multi-dimensional
models
• Batch, mini-batch, and stochastic
gradient descent
• Feature Engineering
Mini-batch
• One-Hot Encoding
• Polynomial Features
Gradient Descent • Complexity and Overfitting
Lecture 15, Data 100 Fall 2025
22

## slide 23

Complexity of Gradient Descent
4168159
n loss computations for p parameters
(Gradient vector has length p)
Average loss
O(np)
If we run T for iterations, then the final complexity is O(Tnp)
● Typically, n is the largest term, by far!
Can we reduce the cost of this algorithm using a technique from Data 100?
2233
Derivative of a sum is the sum of derivatives → Gradient of a sum is the sum of gradients!

## slide 24

Epochs and Updates
4168159
Epoch: One pass through all n data points while updating the parameters.
For example: We can calculate the exact gradient with all n data points (i.e., 1 epoch), as before:
Then, we could make one update to the parameter vector:
This is one epoch of gradient descent with one update to the parameter vector.
24

## slide 25

Epochs and Updates
4168159
Dataset with n data points
One exact update to the parameters per one epoch of gradient descent.
Representative sample 1 Dataset randomly split into two pieces Representative sample 2
Two approximate updates per one epoch! A free lunch?
25

## slide 26

Mini-batch Gradient Descent: Sampling the Gradient!
4168159
O(np)
True Gradient:
We can use a random sample to approximate the gradient!
“Mini-batch Gradient”
Sample b records:
O(bp)
Big b : More accurate updates.
Small b : Faster updates.
Tradeoff of accurate updates + speed.
26

## slide 27

Comparing Gradient Descent Techniques
4168159
(Batch) Gradient Descent:
Mini-batch Gradient Descent:
● Computes the true gradient
● Approximates the true gradient
● Always descends towards the
● May not descend towards the true
true minimum of the loss
minimum with each update
27
This is a 3D parabolic-shaped loss function, viewed from above!

## slide 28

4168159
In general, which of these
is the least computationally
expensive?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 29

Computational Expense of Gradient descent
4168159
In general, which of these is the least computationally expensive?
A. One parameter update of gradient descent.
B. One parameter update of mini-batch gradient descent.
C. They are about the same.
One parameter update of mini-batch gradient descent requires us to average the
gradient of loss of b data points to approximate the true gradient. b < # of data points
Computations required for one parameter update:
Gradient descent requires loss computations for all n data points.
29

## slide 30

Skipped Slido: Computational Expense of Gradient descent
4168159
In general, which of these is the least computationally expensive?
A. One epoch of gradient descent updates.
B. One epoch of mini-batch gradient descent updates.
C. They are about the same.
Solution: Both A and B require computation of loss for all n data points.
However, one epoch of mini-batch gradient descent consists of n / b updates to the
parameters, while gradient descent consists of just one update.
Within a single update, the gradient of loss on individual data points can be computed in
parallel. The order of these computations does not matter—we will just average them.
But, multiple updates cannot be computed in parallel; they must be done one after the other
(i.e., serially). Each parameter update depends on the previous update!
30

## slide 31

4168159
In general, which of these
will get you closer to a
minimum of a function?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 32

Efficiency of Gradient Descent
4168159
In general, which of these will get you closer to a minimum of a function?
A. One epoch of gradient descent updates.
B. One epoch of mini-batch gradient descent updates.
C. They are about the same.
Solution: Even though each update of mini-batch gradient descent is only approximate,
mini-batch gradient descent is more efficient per epoch. See next slide!
32

## slide 33

Mini-batch Gradient Descent is More Efficient Per Epoch
4168159
Gradient Descent Mini-batch Gradient Descent
One Epoch, One Exact Update of Parameters One Epoch, Many Approximate Updates
Image Credit: Narges Norouzi One epoch of mini-batch GD gets us closer to the minimum! 33

## slide 34

Taking Mini-batch Gradient Descent to the Extreme
4168159
Dataset with n data points
One exact update to the parameters per one epoch of gradient descent.
Dataset randomly shuffled and split into n pieces
. . . . .
. . . . .
Use the gradient of loss on a single data point to approximate the exact gradient.
n approximate updates per one epoch!
34

## slide 35

Stochastic Gradient Descent (SGD)
4168159
True Gradient: O(np)
We can use a random sample to approximate the gradient!
“Stochastic Gradient”
Sample just 1 record
O(p)
In other words, stochastic gradient descent (SGD) is Mini-batch Gradient Descent with b=1.
35

## slide 36

4168159
Suppose we fit an Ordinary Least
Squares model to a 8192 datapoint
dataset using **stochastic** gradient
descent. How many parameter updates
are there per epoch?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 37

Number of updates with stochastic gradient descent (SGD)
One epoch → One pass through all 8192 data points 4168159
SGD → One data point per approximate gradient computation
(8192 data points) * (1 update / data point) = 8192 parameter updates
37

## slide 38

4168159
2-minute stretch break!
Lecture 15, Data 100 Fall 2025
38

## slide 39

4168159
• Gradient descent on Multi-Dimensional
Models
• Batch, mini-batch, and stochastic gradient
descent
• Feature Engineering
• One-Hot Encoding
Feature
• Polynomial Features
• Complexity and Overfitting
Engineering
Lecture 15, Data 100 Fall 2025
39

## slide 40

Transforming Features
Two observations from previous lectures: 4168159
● We found that applying a transformation could help linearize a dataset.
● We saw that linear modeling works best when our dataset has linear relationships.
40

## slide 41

Feature Engineering
Feature engineering is the process of transforming raw features into more informative 4168159
features for use in modeling.
Allows us to:
● Express non-linear relationships using linear models (e.g., x → log(x))
● Use qualitative/categorical/non-numeric features in models (e.g., grade level)
● Capture domain knowledge (e.g., latitude + longitude → distance to nearest school)
41

## slide 42

Feature Functions
A feature function describes the transformation of raw features to transformed features. 4168159
Example: a feature function that adds a squared feature to the design matrix
Dataset of raw features: After applying the feature function :
42

## slide 43

Feature Functions
A feature function describes the transformation of raw features to transformed features. 4168159
Linear models trained on transformed data often written using Φ ("phi") instead of X:
Shorthand for “the design matrix after
feature engineering”
43

## slide 44

4168159
• Gradient descent on Multi-Dimensional
Models
• Batch, mini-batch, and stochastic gradient
descent
• Feature Engineering
• One-Hot Encoding
• Polynomial Features
• Complexity and Overfitting
One-Hot Encoding • Bonus
Lecture 15, Data 100 Fall 2025
44

## slide 45

Regression Using Non-Numeric Features
Think back to the tips dataset we used when first exploring regression: 4168159
How do you get OLS to
"understand" these
columns? The design
matrix X is numeric?
Before, we were limited to only using numeric features in a model (e.g., total_bill).
By performing feature engineering, we can incorporate qualitative features like the day of
the week (day).
45

## slide 46

One-hot Encoding
One-hot encoding is a feature engineering technique to transform qualitative data into
4168159
numeric features for modeling.
● Each category of a categorical variable gets its own feature
○ Value = 1 if a row belongs to the category
○ Value = 0 otherwise
Sunday Thursday Friday Saturday
Original data
i=1 Sunday 1 0 0 0
i=2 Sunday 1 0 0 0
One-hot
encoding
i=3 Thursday 0 1 0 0
i=4 Friday 0 0 1 0
i=5 Saturday 0 0 0 1
46

## slide 47

Regression Using the One-Hot Encoding
The one-hot encoded features can then be used in the design matrix to train a model. 4168159
Raw features One-hot encoded features
Why is the bias column and intercept missing? Answered in a few slides! 47

## slide 48

4168159
What tip would the model predict for a
party with size 3 and a total bill of $50
eating on a Friday?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 49

Regression Using the One-Hot Encoding
Party of 3, $50 total bill, eating on a Friday: 4168159
49

## slide 50

Regression Using the One-Hot Encoding
Interpreting the day_Fri coefficient: 4168159
Interpretation: 0.75 is the predicted tip for
a $0 bill with 0 customers on Friday.
Not a very useful interpretation!
50

## slide 51

One-hot Encode Wisely!
Any set of one-hot encoded columns will always sum to a column of all ones: 4168159
Sunday Thursday Friday Saturday Bias
1 0 0 0 1
1 0 0 0 1
0 1 0 0 1
0 0 1 0 1
0 0 0 1 1
If we also include a bias column in the design matrix, there will be linear dependence in the
model. is not invertible, and our OLS estimate fails.
51

## slide 52

One-hot Encode Wisely!
How to resolve? 4168159
1. Designate a one-hot encoded column as a reference level and remove the column from X.
2. Do not include a bias column (i.e., remove the intercept).
3. Regularize. Coming in a few lectures 🙂.
or
No information is lost. The omitted column is a linear combination of the remaining columns.
This choice is about interpretation. Predictions are always the same for Options 1 and 2.
52

## slide 53

One-Hot Encoding with Omitted Column
What happens if we omit the day_Fri column and include an intercept? 4168159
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
53

## slide 54

4168159
Demo: One-Hot Encoding
lec15.ipynb
54

## slide 55

4168159
• Gradient descent on Multi-Dimensional
Models
• Batch, mini-batch, and stochastic gradient
descent
• Feature Engineering
• One-Hot Encoding
Polynomial
• Polynomial Features
• Complexity and Overfitting
Features
Lecture 15, Data 100 Fall 2025
55

## slide 56

Accounting for Curvature
We’ve seen a few cases now where models with linear features have performed poorly on 4168159
datasets with a clear non-linear curve.
MSE: 23.94
When our model uses only a single linear
feature (hp), it cannot capture non-linearity
in the relationship
Solution: Incorporate a non-linear feature!
56

## slide 57

Polynomial Features
We create a new feature: the square of the hp 4168159
This is still a linear model. Even though there are non-linear features, the model is linear with
respect to (though it is not linear with respect to hp).
Degree of model: 2
MSE: 18.98
Looking a lot better: Our predictions
capture the curvature of the data.
57

## slide 58

Polynomial Features
What if we add more polynomial features? 4168159
MSE continues to decrease with each additional polynomial term. Should we keep going?
58

## slide 59

4168159
• Gradient descent on Multi-Dimensional
Models
• Batch, mini-batch, and stochastic gradient
descent
• Feature Engineering
• One-Hot Encoding
Complexity and
• Polynomial Features
• Complexity and Overfitting
Overfitting
Lecture 15, Data 100 Fall 2025
59

## slide 60

How Far Can We Take This?
4168159
60

## slide 61

4168159
Which higher-order
polynomial model do you
think fits best?
Click Present with Slido or install our Chrome extension to activate this poll
ⓘ
while presenting.

## slide 62

Model Complexity
As we continue to add more polynomial features, the MSE decreases. 4168159
Equivalently: As the model complexity increases, its training error decreases.
General trend for an arbitrary dataset
Our experiment using vehicles
ESM
gniniarT
Degree of polynomial
62

## slide 63

An Extreme Example: Perfect Polynomial Fits
Given N data points with different x-values, we can always find a polynomial of degree N-1 4168159
that goes through all those points.
For example, a degree-4 polynomial curve can perfectly model a dataset of 5 datapoints.
63

## slide 64

Model Performance on Unseen Data
More realistic example: 4168159
● We are given a training dataset of just 6 data points.
● We want to train a model to then make predictions on a different set of points
We may be tempted to make a highly complex model (e.g., degree 5):
…but performs horribly on new data!
Complex model makes perfect predictions
on the training data…
64

## slide 65

Model Performance on Unseen Data
4168159
What went wrong?
● The complex model overfit to the training
data – it “memorized” the 6 training points.
● The overfitted model does not generalize
well to new data.
This is a problem: we want models that are
generalizable to “unseen” data
65

## slide 66

Model Variance
4168159
Complex models are sensitive to the specific dataset used to train them.
In other words, they have high variance, because the fitted model will vary a lot across different
training samples, even if they were are randomly drawn from the same population!
66

## slide 67

Error, Variance, and Complexity
We know that we can decrease training error by increasing model complexity 4168159
However, models that are too complex (e.g., high-degree polynomial) do not generalize well.
Underfitting Overfitting
zone zone
Our goal: Find this “sweet spot”
Future lecture!
Error
Out-of-sample
(test) error
In-sample
(training)
error
Source
Model complexity
67

## slide 68

4168159
LECTURE 15
Gradient Descent II & Feature Engineering
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
68
