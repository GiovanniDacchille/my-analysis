# [D100 F25] Lec 12 - Ordinary Least Squares (Multiple Regression)

- Source: `data/raw/data100/slides/[D100 F25] Lec 12 - Ordinary Least Squares (Multiple Regression).pdf`
- SHA-256: `92A7C0A01D4303D69DD50213E6C79B27A54359607DA84B3B4883296BE68257CA`
- Pages: 81

## slide 1

3144164
Join at slido.com
#3144164
Click Present with Slido or install our Chrome extension to display joining
ⓘ
instructions for participants while presenting.

## slide 2

⚠ Reminder to start the Zoom recording!
3144164
Can anyone guess the theme to the songs today?
⚠ Reminder to initiate the Askademia live stream!
LECTURE 12
Ordinary Least Squares (OLS)
Using linear algebra to derive the multiple linear regression model.
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
2

## slide 3

📣 Announcements!
We lost a lecture due Midterm 1 rescheduling. I don't want to rush OLS. So, we may have a 3144164
recorded video to supplement today's lecture.
HW5 is long. Due Monday (10/13). Questions 1, 2, 3, and 5 are good prep for Midterm 1.
Reminder about morning coffee chats with Josh.
3

## slide 4

📣 Announcements!
Midterm 1 logistics post is now on Ed. Read it! 3144164
Midterm Review Session on Friday (10/10) @ 3pm in VLSB 20260
● Recording will be uploaded
Transformations will not be on Midterm 1. Clarification Ed post incoming.
Tentative plan for Midterm 1 retakes during dead week:
● You are only eligible for a retake if you score below the class median on Midterm 1.
● To boost your score up to the median, you need to demonstrate mastery on the retake.
● Tentative definition of mastery: 90% correct. This is a high bar. All or nothing.
● Retakes will be computer-based + randomized.
4

## slide 5

Plan for Next Few Lectures: Modeling
3144164
?
Question & Data
Problem Acquisition
Formulation
Prediction and Exploratory
Inference Data Analysis
Reports, Decisions,
and Solutions
(today)
Modeling I: Modeling II: Modeling III:
Intro to Modeling, Simple Different models, loss Multiple Linear
Linear Regression functions, linearization Regression
5

## slide 6

3144164
OLS Problem Formulation
● Multiple Linear Regression Model
● Mean Squared Error
Geometric Derivation
Performance: Residuals, Multiple R2
OLS Properties
● Residuals
● The Bias/Intercept Term
Today’s Roadmap
● Existence of a Unique Solution
● Uniqueness of the OLS Solution
Lecture 12, Data 100 Fall 2025
6

## slide 7

3144164
OLS Problem Formulation
● Multiple Linear Regression Model
● Mean Squared Error
Geometric Derivation
Performance: Residuals, Multiple R2
OLS Properties
Multiple Linear
● Residuals
● The Bias/Intercept Term
Regression Model
● Existence of a Unique Solution
● Uniqueness of the OLS Solution
Lecture 12, Data 100 Fall 2025
7

## slide 8

Incoming Tsunami of Notation!
3144164
Multiple Regression
Matrix Notation
Be kind to yourself 💙
8

## slide 9

Multiple Linear Regression
Define the multiple linear regression model: 3144164
.
Predicted
value of
This is a linear combination of
‘s, each scaled by .
single
prediction
single observation
(p features)
9

## slide 10

Multiple Linear Regression
Define the multiple linear regression model: 3144164
.
Predicted
value of
single
prediction
single observation
(p features)
Example: Predict cat's ages as a
linear model of 2 features:
length and weight .
intercept parameter parameter
for length for weight
10 10

## slide 11

NBA 2018-2019 Dataset
How many points does an athlete score per game? 3144164
PTS (average points/game)
To name a few factors:
● FG: average # 2 point field goals
● AST: average # of assists
3PA FG
● 3PA: average # 3 point field goals attempted
assist: a pass to a teammate
that directly leads to a goal
Rows correspond to
individual players.
11

## slide 12

Multiple Linear Regression Model
How many points does an athlete score per game? 3144164
PTS (average points/game)
To name a few factors:
● FG: average # 2 point field goals
● AST: average # of assists
3PA FG
● 3PA: average # 3 point field goals attempted
assist: a pass to a teammate
that directly leads to a goal
0.4
0.8
1.5
Rows correspond to
individual players.
12
FG AST 3PA

## slide 13

Today’s Goal: Ordinary Least Squares
3144164
1. Choose a model Multiple Linear
Regression
In statistics, this model + loss is called
L2 Loss
Ordinary Least Squares (OLS) .
2. Choose a loss
Mean Squared Error
function
(MSE)
Minimize
The solution to OLS are the minimizing
3. Fit the model
average loss
loss for parameters , also called the
with calculus geometry
least squares estimate .
Visualize,
4. Evaluate model
Root MSE,
performance
Multiple R2
13

## slide 14

Today’s Goal: Ordinary Least Squares
For each of our data points: 3144164
1. Choose a model Multiple Linear
Regression
L2 Loss
2. Choose a loss
Mean Squared Error
function
(MSE)
Minimize
3. Fit the model
average loss
with calculus geometry
Visualize,
4. Evaluate model
Root MSE,
performance
Multiple R2
14

## slide 15

From One Feature to Many Features
Dataset for Dataset for Dataset for Multiple Linear 3144164
SLR Constant Model Regression
15

## slide 16

From One Feature to Many Features
3144164
Dataset for Multiple Linear
Regression
Observation i
Model
Feature 2
16

## slide 17

[Linear Algebra] Vector Dot Product
The dot product (or inner product) is a vector operation that 3144164
● Can only be carried out on two vectors with the same number of entries,
● Sums up the products of the corresponding entries of the two vectors, and
● Returns a single number.
"u dot v"
17

## slide 18

[Linear Algebra] Vector Dot Product
The dot product (or inner product) is a vector operation that 3144164
● Can only be carried out on two vectors with the same number of entries,
● Sums up the products of the corresponding entries of the two vectors, and
● Returns a single number.
"u dot v"
Sidenote (not in scope): We can interpret dot product geometrically:
● It is the product of three things: the magnitude of both vectors, and the cosine of the
angles between them.
● Another interpretation: 3Blue1Brown
18

## slide 19

Linear in Theta
An expression is “ linear in theta ” if it is a linear combination of parameters 3144164
.
1.
2.
3. Which of these expressions are
linear in theta?
19

## slide 20

3144164
Which of the following
expressions are linear in
theta?
Click Present with Slido or install our Chrome extension to activate this poll
ⓘ
while presenting.

## slide 21

Linear in Theta
An expression is “ linear in theta ” if it is a linear combination of parameters 3144164
.
1.
“Linear in theta” means the expression
can separate into a product of two terms:
2. a vector of thetas, and a vector (or
matrix!) not involving thetas.
3.
❌
21

## slide 22

Vector Notation
3144164
We want to collect
all the ‘s into a
single vector.
This part looks a little like a dot product…
😤What about
this one???
22

## slide 23

Vector Notation
3144164
We want to collect
all the ‘s into a
single vector.
bias term,
intercept term
23

## slide 24

Matrix Notation
We can now condense our earlier result: 3144164
Parameter vector
where is datapoint/observation 1
where is datapoint/observation 2
where is datapoint/observation n
24

## slide 25

Matrix Notation
3144164
where is datapoint/observation 1
where is datapoint/observation 2
where is datapoint/observation n
25

## slide 26

Matrix Notation
3144164
Dimension check
also called scalars
where is datapoint/observation 1
where is datapoint/observation 2
where is datapoint/observation n
26

## slide 27

Matrix Notation
3144164
… … …
n row vectors, each Expand each datapoint’s
with dimension (p+1) transposed input
27

## slide 28

Matrix Notation
3144164
…
n row vectors, each Vectorize predictions and parameters
with dimension (p+1) to encapsulate all n equations into a
single matrix equation.
28

## slide 29

Matrix Notation
3144164
…
Design matrix with
dimensions n x (p + 1)
29

## slide 30

The Multiple Linear Regression Model Using Matrix Notation
We can express our linear model on our entire dataset as follows: 3144164
Note that our
true output is
also a vector:
Prediction vector Design matrix Parameter vector
30

## slide 31

The Design Matrix
We can use linear algebra to represent our s 3144164
a l
o s
G s nt pt
predictions of all data points at the same time. st m
d oi
el si e
s P
Fi 3- tt
A A
One step in this process is to stack all of our input
features together into a design matrix :
A row corresponds to one
observation , e.g., all (p+1)
features for datapoint 3
A column corresponds to a feature ,
e.g., feature 1 for all n data points
Special all-ones feature often Example design matrix
31
called the bias/intercept 708 rows x (3+1) cols

## slide 32

Linear in Theta
An expression is “ linear in theta ” if it is a linear combination of parameters 3144164
.
1.
2.
Which of these expressions are
linear in theta?
32

## slide 33

H
o
w
to D
o
c n
h o
a
n t 3144164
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
Which of these
expressions are linear in
theta?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 34

Linear in Theta
An expression is “ linear in theta ” if it is a linear combination of parameters 3144164
.
1.
“Linear in theta” means the expression
can separate into a matrix product of two
2.
terms: a vector of thetas, and a
matrix/vector not involving thetas.
34

## slide 35

3144164
OLS Problem Formulation
● Multiple Linear Regression Model
● Mean Squared Error
Geometric Derivation
Performance: Residuals, Multiple R2
OLS Properties
Mean Squared
● Residuals
● The Bias/Intercept Term
Error
● Existence of a Unique Solution
● Uniqueness of the OLS Solution
Lecture 12, Data 100 Fall 2025
35

## slide 36

Today’s Goal: Ordinary Least Squares
✅
3144164
1. Choose a model Multiple Linear
Regression
L2 Loss
2. Choose a loss
Mean Squared Error
function
(MSE)
Minimize
3. Fit the model
average loss
with calculus geometry
Visualize,
4. Evaluate model
Root MSE,
performance
Multiple R2
36

## slide 37

[Linear Algebra] Vector Norms and the L2 Vector Norm
The norm of a vector is some measure of that vector’s size/length. 3144164
● The two norms we need to know for Data 100 are the L and L norms (sound familiar?).
1 2
● Today, we focus on L norm. We’ll define the L norm another day.
2 1
For the n-dimensional vector , the L2 vector norm is
Note: The square of the L2 norm of a vector is
the sum of the squares of the vector’s elements:
37

## slide 38

[Linear Algebra] The L2 Norm as a Measure of Length
The L2 vector norm is 3144164
a generalization of the 2
In
Pythagorean theorem
into n dimensions.
It can therefore be used as a measure of length of a vector
● The vector on the right has length
38

## slide 39

[Linear Algebra] The L2 Norm as a Measure of Distance
The L2 vector norm is 3144164
a generalization of the 2
In
Pythagorean theorem
into n dimensions.
It can also be used as a measure of distance between two vectors.
● For n-dimensional vectors , their distance is .
In
39

## slide 40

Mean Squared Error with L2 Norms
We can rewrite mean squared error as a squared L2 norm: 3144164
40

## slide 41

Ordinary Least Squares
The least squares estimate is the parameter that minimizes the objective function : 3144164
How should we interpret the OLS problem?
A. Minimize the mean squared error for the linear model
B. Minimize the distance
between true and predicted values and
C. Minimize the length of the residual vector,
D. All of the above
E. Something else
41

## slide 42

3144164
How should we interpret the
OLS problem?
Click Present with Slido or install our Chrome extension to activate this poll
ⓘ
while presenting.

## slide 43

Ordinary Least Squares
The least squares estimate is the parameter that minimizes the objective function : 3144164
How should we interpret the OLS problem?
A. Minimize the mean squared error for the linear model
B. Minimize the distance
between true and predicted values and
Important
C. Minimize the length of the residual vector,
for today
D. All of the above
E. Something else
43

## slide 44

3144164
2-minute stretch break!
Lecture 12, Data 100 Fall 2025
44

## slide 45

3144164
3D Demo!
OLS Problem Formulation
● Multiple Linear Regression Model
Note: Demo will be
● Mean Squared Error
brought to Warren
for use in OH.
Geometric Derivation
Performance: Residuals, Multiple R2
OLS Properties
Geometric
● Residuals
● The Bias/Intercept Term
Derivation
● Existence of a Unique Solution
● Uniqueness of the OLS Solution
Lecture 12, Data 100 Fall 2025
45

## slide 46

Today’s Goal: Ordinary Least Squares
✅
3144164
1. Choose a model Multiple Linear
Regression
✅
L2 Loss
2. Choose a loss
Mean Squared Error
function
(MSE)
Minimize
The calculus derivation requires
3. Fit the model
average loss
matrix calculus (out of scope, but
with calculus geometry
here’s a link if you’re interested).
Instead, we will derive using a
Visualize, geometric argument.
4. Evaluate model
Root MSE,
performance
Multiple R2
46

## slide 47

Two Different Ways to Visualize SLR Data
3144164
47
Note: Not drawn to scale!

## slide 48

Two Different Ways to Visualize SLR Data
3144164
y-axis Row 2 Axis
(x ,y ) Row 3 Axis
1 1
(x ,y )
3 3
(x ,y ) (x ,x ,x ) (1,1,1) (y ,y ,y )
2 2 1 2 3 1 2 3
x-axis Row 1 Axis
# dimensions = 2
# dimensions = # data points
48
Note: Not drawn to scale!

## slide 49

[Linear Algebra] Span
The set of all possible linear combinations of the columns of 3144164
is called the span of (denoted ), also called the
column space.
● Intuitively, this is all of the vectors
you can "reach" using the columns of .
● If each column of has length n,
is a subspace of .
Josh reminder:
Turn off screen share
for demo!
49

## slide 50

[Linear Algebra] Matrix-Vector Multiplication
3144164
Approach 1 : So far, we’ve thought of our model as horizontally stacked predictions per datapoint:
Ŷ = The columns of X…
… scaled by their corresponding parameter.
50
Big idea: We just did matrix multiplication without considering the rows of X!

## slide 51

[Linear Algebra] Matrix-Vector Multiplication
3144164
Approach 1 : So far, we’ve thought of our model as horizontally stacked predictions per datapoint:
A recipe for chocolate milk: Think of θ as a "recipe" for Ŷ.
Mix 10 parts milk Ŷ is θ "parts" X col 1,
1
with 1 part chocolate syrup. and θ "parts" X col 2.
2
Approach 2 : However, you can also think of matrix-vector multiplication by columns.
We can think of as a linear combination of feature vectors , scaled by parameters .
51

## slide 52

Prediction is a Linear Combination of Columns
The set of all possible linear combinations of the columns of X 3144164
is called the span of the columns of X (denoted ), also
called the column space.
● Intuitively, this is all of the vectors
you can “reach” using the columns of X.
● If each column of X has length n,
is a subspace of .
Our prediction is a linear combination
of the columns of . Therefore .
Interpret: Our linear prediction will be in ,
even if the true values might not be.
Goal: Find the vector in that is closest to . Josh reminder:
Turn off screen share
for demo!
52

## slide 53

A Thought Experiment
If you’re a human being who can only stand on the blue sheet 3144164
of paper , and you need to get as close as possible in distance
to the light bulb located at the tip of the red arrow.
Where do you stand on the blue sheet?
53

## slide 54

A Thought Experiment
If you’re a human being who can only stand on the blue sheet 3144164
of paper , and you need to get as close as possible in distance
to the light bulb located at the tip of the red arrow.
Where do you stand on the blue sheet?
Right below the lightbulb - that’s the closest you
can get because you can’t travel vertically!
⛓
Josh reminder:
Turn off screen share
for demo!
54

## slide 55

This is the 3144164
residual vector,
.
Goal:
Minimize the L norm of
2
the residual vector.
i.e., get the predictions
to be “as close” to our
Length of residual vector
true values as
possible.
55

## slide 56

3144164
How do we minimize
this distance – the norm
of the residual vector
(squared)?
56

## slide 57

3144164
How do we minimize
this distance – the norm
of the residual vector
(squared)?
The vector in
that is closest to is
the orthogonal
projection of onto
.
We will not prove this property
of orthogonal projection: see
Khan Academy .
57

## slide 58

[Linear Algebra] Orthogonality
1. Vector a and Vector b are orthogonal if and only if their dot product is 0: 3144164
This is a generalization of the notion of two vectors in 2D being perpendicular.
v
2. A vector v is orthogonal to , the span of the columns of a matrix M,
if and only if v is orthogonal to each column in M.
Let’s express 2 in matrix notation. Let , where :
zero vector
v is orthogonal to each
(d-length vector
column of M, 58
full of 0s).

## slide 59

Ordinary Least Squares Proof
The least squares estimate is the parameter that minimizes the objective function : 3144164
Design
Residual
matrix
vector
Equivalently, this is the such that the residual vector is orthogonal to .
Definition of orthogonality
of to
(0 is the vector)
Rearrange terms
The normal equation
If is invertible
59

## slide 60

Ordinary Least Squares Proof
The least squares estimate is the parameter that minimizes the objective function : 3144164
Design
Residual
matrix
vector
Equivalently, this is the such that the residual vector is orthogonal to .
Definition of orthogonality
of to
(0 is the vector)
Rearrange terms
The normal equation
If is invertible
60

## slide 61

Ordinary Least Squares Proof
The least squares estimate is the parameter that minimizes the objective function : 3144164
Design
Residual
matrix
vector
Equivalently, this is the such that the residual vector is orthogonal to .
Definition of orthogonality
of to
(0 is the vector)
Rearrange terms
The normal equation
If is invertible
61

## slide 62

🎉🎉🎉
3144164
This result is so important that it deserves its own slide.
It is the least squares estimate and the solution to the normal equation .
62

## slide 63

Least Squares Estimate
3144164
1. Choose a model Multiple Linear
Regression
L2 Loss
2. Choose a loss
Mean Squared Error
function
(MSE)
✅
Minimize
3. Fit the model
average loss
with calculus geometry
Visualize,
4. Evaluate model
Root MSE,
performance
Multiple R2
63

## slide 64

3144164
OLS Problem Formulation
● Multiple Linear Regression Model
● Mean Squared Error
Geometric Derivation
We will come back here! R2
Performance: Residuals, Multiple
OLS Properties
● Residuals
● The Bias/Intercept Term
OLS Properties
● Existence of a Unique Solution
● Uniqueness of the OLS Solution
Lecture 12, Data 100 Fall 2025
64

## slide 65

Residual Properties
When using the optimal parameter vector, our residuals are 3144164
orthogonal to .
Proof: First line of our OLS estimate proof ( slide ).
For all linear models:
Since our predicted response is in by definition, , and hence it is orthogonal
to the residuals.
For all linear models with an intercept term , , the sum of
residuals is zero .
You will prove and use these
properties in homework.
(Proof hint) 65

## slide 66

Properties When Our Model Has an Intercept Term
For all linear models with an intercept term , the sum of residuals is zero . 3144164
● This is the reason why we don’t
directly use residuals as loss.
● This is also why positive and negative residuals will cancel out in any residual plot where
the linear model contains an intercept term, even if the model is terrible.
It follows from the property above that for linear models with intercepts,
the average predicted value is equal to the average true value.
These properties are always true when there is an intercept term θ .
0
● No guarantees if you exclude the intercept term.
66

## slide 67

Does a Unique Solution Always Exist?
3144164
Model Estimate Unique?
Constant Model + Yes. Any set of n values
MSE has a unique mean.
Yes, if n is odd.
Constant Model + No, if n is even. Return
MAE average of middle 2
values.
Yes. Any set of n
Simple Linear
(non-constant) values has a
Regression +
unique mean, SD, and
MSE
correlation coefficient.
Ordinary Least
Squares
???
(Linear Model +
MSE)
67

## slide 68

Does a Unique Solution Always Exist?
3144164
Model Estimate Unique?
Constant Model + Yes. Any set of n values
MSE has a unique mean.
Yes, if n is odd.
Constant Model + No, if n is even. Return
MAE average of middle 2
values.
Yes. Any set of n
Simple Linear
(non-constant) values has a
Regression +
unique mean, SD, and
MSE
correlation coefficient.
Ordinary Least
Yes, if is full col rank
Squares
(i.e., all cols linearly
(Linear Model +
independent)
MSE)
68

## slide 69

Uniqueness of a Solution: Interpretation
The Least Squares estimate is unique if and only if is full column rank. 3144164
If is not full column rank, is not invertible, so we can't solve the normal equation!
Two scenarios where is not full column rank:
1. If our design matrix is “ wide ”
○ If fewer observations than features (n < p+1), is p + 1 features
not unique. For example, if n=1, there are ∞ SLR
n data
models that minimize MSE. Hint: Draw a picture! points
○ Often, n >> p , so this is a less common issue.
2. If our design matrix has features that are linear combinations of other features .
○ By definition, rank of is # of linearly independent columns.
○ Example: If “Width”, “Height”, and “Perimeter” are all columns:
■ Perimeter = 2 * Width + 2 * Height → is not full rank.
69

## slide 70

3144164
OLS Problem Formulation
● Multiple Linear Regression Model
● Mean Squared Error
Geometric Derivation
Performance: Residuals, Multiple R2
OLS Properties
● Residuals
● The Bias/Intercept Term
Performance
● Existence of a Unique Solution
● Uniqueness of the OLS Solution
Lecture 12, Data 100 Fall 2025
70

## slide 71

Least Squares Estimate
✅
3144164
1. Choose a model Multiple Linear
Regression
✅
L2 Loss
2. Choose a loss
Mean Squared Error
function
(MSE)
✅
Minimize
3. Fit the model
average loss
with calculus geometry
Visualize,
4. Evaluate model
Root MSE,
performance
Multiple R2
71

## slide 72

[Visualization] Residual Plots
Simple linear regression
3144164
Plot residuals vs
the single feature x.
Compare
lec12.ipynb
72

## slide 73

[Visualization] Residual Plots
Simple linear regression Multiple linear regression
3144164
Plot residuals vs Plot residuals vs
the single feature x. fitted (predicted) values .
Compare
Same interpretation as before (Data 8 textbook ):
● A good residual plot shows no pattern, and has a similar
lec12.ipynb vertical spread across the plot (homoscedasticity).
● If heteroscedasticity (e.g., spreading out/in when moving
across plot), the accuracy of the predictions is not reliable.
73

## slide 74

[Metrics] Multiple R²
Simple linear regression Multiple linear regression
3144164
Error Error
RMSE RMSE
Linearity Linearity
Correlation coefficient, r Multiple R2 , also called the
coefficient of determination
See previous lecture for
Compare
additional intuition about R2.
lec12.ipynb
74

## slide 75

[Metrics] Multiple R²
We define the multiple R² value as the proportion of variance 3144164
or our fitted values (predictions) to our true values .
Also called the coefficient of determination .
R2 ranges from 0 to 1 and is effectively
“the proportion of variance that the model explains .”
Compare
For OLS with an intercept term (e.g. ),
lec12.ipynb is equal to the square of correlation between , .
● For SLR, , the correlation between x, .
● The proof of these last two properties is beyond this course.
75

## slide 76

[Metrics] Multiple R²
3144164
As we add more features, our fitted values tend to become closer and closer
to our actual y values. Thus, R² increases.
● The SLR model (AST only) explains 45.7% of the variance in the true y. .
● The AST & 3PA model explains 60.9%.
Adding more features doesn’t always mean our model is better, though!
We will see why later in the course.
Compare
R² = 0.457
R² = 0.609
lec12.ipynb
76

## slide 77

3144164
Lecture 12
Ordinary Least Squares
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
77

## slide 78

3144164
Bonus: Proof of
Unique OLS
Solution
Lecture 12, Data 100 Fall 2025
78

## slide 79

Understanding The Solution Matrices
In most settings, 3144164
# observations # features
n >> p
79

## slide 80

Understanding The Solution Matrices
In practice, instead of directly inverting matrices, we can use more efficient 3144164
numerical solvers to directly solve a system of linear equations.
The Normal Equation :
Note that at least one solution always exists:
Intuitively, we can always draw a line of best fit for a given set of data, but there may be
multiple lines that are “equally good”. (Formal proof is beyond this course.)
80

## slide 81

Uniqueness of a Solution: Proof
Claim 3144164
The Least Squares estimate is unique if and only if is full column rank .
Proof
● The solution to the normal equation is the least square estimate .
● has a unique solution if and only if the square matrix is invertible , which happens
if and only if is full rank.
○ The rank of a square matrix is the max # of linearly independent columns it contains.
○ has shape (p +1) x (p + 1), and therefore has max rank p + 1.
● and have the same rank (proof out of scope).
● Therefore has rank p + 1 if and only if has rank p + 1 (full column rank).
81
