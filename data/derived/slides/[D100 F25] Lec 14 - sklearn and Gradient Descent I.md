# [D100 F25] Lec 14 - sklearn and Gradient Descent I

- Source: `data/raw/data100/slides/[D100 F25] Lec 14 - sklearn and Gradient Descent I.pdf`
- SHA-256: `A3FA9E676513501492476A8A1B99F839A96BB96E855AE285BECB3FF0D21F3A21`
- Pages: 77

## slide 1

7281977
Join at slido.com
#7281977
Click Present with Slido or install our Chrome extension to display joining
ⓘ
instructions for participants while presenting.

## slide 2

⚠ Reminder to start the Zoom recording!
7281977
Songs today are all gradient descent themed!
LECTURE 14
sklearn and Gradient Descent - Part 1
An optimization method to numerically minimize loss functions.
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
2

## slide 3

Midterm Announcements
7281977
Please read the Midterm Logistics post for full midterm logistics.
● Midterm is this Thursday, October 16th
Midterm Logistics
● You have received an email containing your assigned time
+ Study Resources
● Midterm review session recording is posted on Ed
● Seating assignments for the in-person midterm will be sent out this week.
3

## slide 4

📣 Announcements!
Check out Josh's Ed post on Midterm 1 format + study tips . 7281977
Reminder about Askademia. Live contextual help as you watch the lecture recording!
Reminder about midterm retakes → To score higher than the median, it has to happen on the
first attempt. Don't neglect the first attempt.
You have to score >90% on the retake to boost your score to just the class median. It's all or
nothing, and a high bar.
4

## slide 5

Plan for next two lectures: Model Implementation
7281977
?
Question & Data
Problem Acquisition
Formulation
Prediction and Exploratory
Inference Data Analysis
Reports, Decisions,
and Solutions
(today)
Model Implementation I: Model Implementation II:
scikit-learn Gradient descent II
Gradient Descent I Feature Engineering
5

## slide 6

Recall: Ordinary Least Squares (OLS)
✅
7281977
1. Choose a model Multiple Linear
Regression
✅
L2 Loss
2. Choose a loss
Mean Squared Error
function
(MSE)
Minimize
3. Fit the model
average loss
with geometry
Visualize,
4. Evaluate model
Root MSE
performance
Multiple R2
6

## slide 7

OLS with the Normal Equation
7281977
Can we predict bill depth from flipper length and
body mass?
Demo
lec14.ipynb
7

## slide 8

Recall: Model Fitting Process
✅
7281977
1. Choose a model Multiple Linear
Regression
✅
L2 Loss
2. Choose a loss
Mean Squared Error
function
(MSE)
Minimize
3. Fit the model
average loss
with calculus, geometry, algorithms!
Visualize,
4. Evaluate model
Root MSE
performance
Multiple R2
8

## slide 9

Machine Learning (ML) Frameworks
In research and industry, it is common to use libraries for creating and training models.
7281977
In Data 100, we will use scikit-learn , commonly called sklearn
Other ML libraries:
● XGboost
● Pytorch
● TensorFlow
● 🤗Hugging Face
scikit-learn has many great tutorials and is the standard for simple ML tasks.
9

## slide 10

The sklearn Workflow
At a high level, there are three steps to creating an sklearn model: 7281977
Initialize a new model instance.
1 my_model = lm.LinearRegression()
Make a “copy” of the model template
Fit the model to the training data.
2 my_model.fit(X, y)
Save the optimal model parameters
3 Use fitted model to make predictions. my_model.predict(X_new)
To extract the fitted model's parameters: my_model.coef_ and my_model.intercept_
10

## slide 11

Fitting an OLS Model with sklearn
7281977
Do we obtain the same fitted OLS parameters
provided by the normal equation using sklearn?
Demo
lec14.ipynb
11

## slide 12

Scikit-Learn Demo Summary
7281977
1. Create an sklearn object.
2. fit the object to data.
X is a DataFrame of
(n_samples, n_features), hence the double brackets.
y is a Series of (n_samples,), observations to predict.
3. Analyze fit or call predict.
scikit-learn.org/stable/modules/gene
rated/sklearn.linear_model.LinearReg
ression.html
12

## slide 13

7281977
How do these software packages
fit general models?
Numerical Optimization (often a variation of gradient descent)
13

## slide 14

Where We’re Going
Big assumptions with the calculus-based and geometric techniques for minimizing loss: 7281977
● Calculus: We can't always algebraically solve for the zero points of the derivative.
● Geometric: We don't always use a linear model with MSE loss.
To design more complex models with different loss functions, we need a new
gradient descent
optimization technique:
Big Idea: Use an iterative algorithm to
numerically compute the minimum of the loss.
14

## slide 15

7281977
• Minimizing an arbitrary 1D function
• Gradient descent on a 1D model
Minimizing an
• Gradient descent on high-dimensional
models
Arbitrary 1D
• Batch, mini-batch, and stochastic gradient
descent
Function
Lecture 14, Data 100 Fall 2025
15

## slide 16

Minimizing an Arbitrary 1D Function
How do we find the value of x that minimizes this function? 7281977
Minimum of
function
Demo
Minimizing value of x
lec14.ipynb
16

## slide 17

Finding the Minimum
How does a droplet of water "know" how to reach the bottom? 7281977
17

## slide 18

The Droplet's Perspective
7281977
Path of least resistance
18

## slide 19

The Droplet's Perspective
7281977
Path of least resistance
19

## slide 20

The Droplet's Perspective
7281977
Path of least resistance
20

## slide 21

The Droplet's Perspective
7281977
21

## slide 22

The Droplet's Perspective
7281977
Path of least
resistance: Stay put!
22

## slide 23

Driving Instructions for the Droplet
7281977
1. Face the path of least resistance.
2. Move in that direction a little bit.
3. Iterate until the path of least resistance is to stay put.
23

## slide 24

Finding the Minimum, Redux
We could start with a random guess. 7281977
24

## slide 25

Finding the Minimum, Redux
We calculate the tangent slope at that random point by taking a derivative. 7281977
Tangent
Slope
25

## slide 26

Finding the Minimum, Redux
The derivative is a positive real number. So, we go uphill if we move to the right on the x-axis. 7281977
Notice how we are giving directions from the x-axis (1D), and
not just saying "go uphill" (2D). This is important!
26

## slide 27

Finding the Minimum, Redux
So, downhill must be in the opposite direction. We move left on the x-axis to go downhill. 7281977
Notice how we are giving directions from the x-axis (1D), and
not just saying "go downhill" (2D). This is important!
27

## slide 28

Finding the Minimum, Redux
We take a step left to move our point downhill. (How big of a step? We choose!) 7281977
28

## slide 29

Finding the Minimum, Redux
Identify the downhill direction; take another step left to move downhill. 7281977
29

## slide 30

Finding the Minimum, Redux
Repeat until the tangent slope is close to 0. (How close? We choose!) 7281977
30

## slide 31

Finding the Minimum, Redux
What if we had started elsewhere? 7281977
31

## slide 32

Finding the Minimum, Redux
Take a step right to move the point downhill, and iterate like before. 7281977
32

## slide 33

Finding the Minimum, Redux
What if we had started over here? We might not end up at the same minimum! 7281977
33

## slide 34

Slopes Tell Us Where to Move Along the Horizontal Axis
7281977
Negative slope → step to the right Positive slope → step to the left
Move in the positive direction Move in the negative direction
34

## slide 35

Slopes Tell Us Where to Move Along the Horizontal Axis
7281977
Negative slope → step to the right Positive slope → step to the left
Move in the positive direction Move in the negative direction
The opposite sign of the derivative at each point tells us the direction of our next guess.
Demo link (adjust the slider!): desmos.com/calculator/twpnylu4lr
35

## slide 36

H
o
w
to D
o
c n
h o
a
n t 7281977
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
When we step left or right to move our
point downhill, how big of a step should
we take each time?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 37

What if our step size had the same value as the slope?
7281977
Find the the tangent slope at x(t)…
… and negate the slope to get
the step size and direction.
f(x)
x(t+1) x(t)
37

## slide 38

Slopes Tell Us Where to Go
The opposite sign of the derivative at each point tells us the direction of our next guess. 7281977
Negative slope → step to the right Positive slope → step to the left
Move x in the positive direction Move x in the negative direction
A starting algorithm: Take a step with same size as the slope, but in the opposite direction.
Our next guess for the Start at the previous guess …move opposite to the slope
minimizing x
38

## slide 39

Initial Algorithm for Finding a Minimum
At each iteration, take a step with same size as the slope, 7281977
but in the opposite direction.
Demo
Oscillation!
lec14.ipynb
39

## slide 40

Introducing a Learning Rate
Problem: Each step is too big, so we overshoot the minimizing x. 7281977
Solution: Decrease the size of each step.
Updated algorithm: ⍺ represents a learning rate that we choose. It controls the size of each step.
Our next guess for the …starts at the previous …and moves opposite to the
minimizing x guess slope
In Data 100, the learning rate is constant. ⍺ could also decrease over time, or decay.
40

## slide 41

An Improved Algorithm for Finding a Minimum
At each iteration, take a step proportional in size to the 7281977
slope, but in the opposite direction. Adjust the step size
using the learning rate 𝛼 .
Demo
lec14.ipynb
41

## slide 42

Introducing a Learning Rate
7281977
When do we stop updating?
● After a fixed maximum number of updates, OR
● Updates become really small.
Convergence: When the algorithm settles on a solution and stops meaningfully updating.
No convergence! Convergence 😎
42

## slide 43

Multiple Minima
What if our initial guess had been elsewhere? 7281977
Starting guess near
local minimum
43

## slide 44

Multiple Minima
What if our initial guess had been elsewhere? 7281977
The algorithm may have gotten “stuck” in a local minimum.
Starting guess near
local minimum
Final guess fails to find
the true global
minimum
44

## slide 45

H
o
w
to D
o
c n
h o
a
n t 7281977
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
Describe the characteristics of a function
that would avoid the problem of getting
"stuck" in a local minimum.
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 46

Convexity
7281977
In plain English: If I draw a line between any
two points on a convex curve, all values on the
curve must be at or below the line.
Note: You worked with this expression in HW5.
For a convex function, any local minimum is a global minimum.
● The “arbitrary function” in the earlier demo is non-convex
● MSE is convex, which is why it is a popular choice of loss function.
● MAE is also convex.
46

## slide 47

Convexity
7281977
Gradient descent is only guaranteed to converge for convex functions (given enough
iterations and an appropriate step size).
47

## slide 48

7281977
• Minimizing an arbitrary 1D function
• Gradient descent on a 1D model
• Gradient descent on high-dimensional
models
Gradient Descent
• Batch, mini-batch, and stochastic gradient
descent
on a 1D Model
Lecture 14, Data 100 Fall 2025
48

## slide 49

From Arbitrary Functions to Loss Functions
Recall: When modeling, we aim to identify the model parameters that minimize a loss function. 7281977
Terminology clarification:
In past lectures, “loss” referred to the error on a single data point, e.g.,
In applications, we usually care more about the average error across all data points
Moving forward, we will most often use “loss” to refer to a model’s average error across
the dataset. Also known as the empirical risk (R), cost function, or objective function.
49

## slide 50

Optimization on Loss Functions
Recall: When modeling, we aim to identify the model parameters that minimize a loss function. 7281977
Goal: choose the value of that minimizes , the model’s loss on the dataset
50

## slide 51

From Arbitrary Functions to Loss Functions
Goal: Choose the value of that minimizes , the model’s loss on the dataset 7281977
Gradient: The direction of steepest ascent for a function at some specific input.
The 1D gradient descent algorithm:
Earlier algorithm, for reference:
51

## slide 52

Gradient Descent on the tips Dataset
7281977
We want to predict the tip (y) given the price of a meal (x).
1. Choose a model (SLR w/ no intercept):
2. Choose a loss function:
3. Optimize the model parameter with calculus geometry gradient descent!
52

## slide 53

Gradient Descent on the tips Dataset
7281977
Our model:
Our loss function:
The gradient descent update rule:
Take the derivative with respect to θ :
1
53

## slide 54

Gradient Descent on the tips Dataset
7281977
Our model:
Our loss function:
The gradient descent update rule:
Take the derivative with respect to θ :
1
54

## slide 55

Gradient Descent (GD) with tips
Loss function: 7281977
GD update rule:
Did not need all 100
iterations to get close
to the minimizing 𝜃 !
Demo Slides
lec14.ipynb
MSE is minimized when we set
55

## slide 56

MSE is Convex!
When we visualized the MSE loss on the tips data, there was a single global minimum. 7281977
You showed in HW5 that L2 loss is convex, so gradient descent converges to the minimum.
This is one reason why the MSE is a popular
choice of loss function: it behaves “nicely”
for optimization
56

## slide 57

7281977
"I've had a lot of free time this year."
2-minute stretch break!
Lecture 14, Data 100 Fall 2025
57

## slide 58

3D Demo!
7281977
Note: Demo will be
brought to Warren
for use in OH.
• Minimizing an arbitrary 1D function
• Gradient descent on a 1D model
Gradient Descent on
• Gradient descent on multi-dimensional
models
Multi-Dimensional
• Batch, mini-batch, and stochastic gradient
descent
Models
Lecture 14, Data 100 Fall 2025
58

## slide 59

3D Gradient Descent at Mount Diablo
7281977
59

## slide 60

Models with More Than One Parameter
Usually, models will have more than one parameter that needs to be optimized. 7281977
Simple linear regression:
Multiple linear regression:
Idea: Expand gradient descent to update our guesses for all model parameters, all in one go!
60

## slide 61

Example: Gradient of a Function in Column Vector Notation
7281977
For a generic function of p + 1 variables:
61

## slide 62

Example: Gradient of a 2D Function
7281977
Consider the 2D function:
For a function of 2 variables we define the gradient:
62

## slide 63

Example: Gradient of a 2D Function
7281977
Consider the 2D function:
For a function of 2 variables we define the gradient:
63

## slide 64

Example: Gradient of a 2D Function
7281977
Suppose 𝜃 = -1 and 𝜃 = +1. How do we interpret the gradient at this location?
0 1
64

## slide 65

H
o
w
to D
o
c n
h o
a
n t 7281977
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
Suppose 𝜃_0 = 1 and 𝜃_1 = 1. How do we
interpret the gradient at this location?
Select all that apply.
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 66

Example: Gradient of a 2D Function
7281977
Suppose 𝜃 = -1 and 𝜃 = +1. How do we interpret the gradient at this location?
0 1
If I increase 𝜃 by a little, f will decrease.
0
If I increase 𝜃 by a little, f will decrease.
66
1

## slide 67

How to Interpret Gradients
You should read the elements of a gradient vector as: 7281977
1. If I barely increase the 1st parameter's value, how much does f increase or decrease?
2. If I barely increase the 2nd parameter's value, how much does f increase or decrease?
And so on for element 3, element 4, …
The gradient at a specific combination of 𝜃's
tells us the direction of steepest ascent of f.
Think of the gradient as driving
instructions for climbing f at any
combination of parameter values.
To climb f, we may need to increase or decrease
𝜃 , increase or decrease 𝜃 , and so on.
0 1
67

## slide 68

The Gradient Vector
Before, the derivative of the loss function guided us towards the minimizing parameter value. 7281977
On a 3D (or higher) loss surface, the gradient is a vector of partial derivatives.
For the vector of parameter values:
L(θ)
Find the partial derivative of loss with
θ
respect to each parameter:
1
θ
0
always points towards the
downhill direction of the surface.
68
Note: The 2D gradient is not tangent to the 3D loss surface!

## slide 69

The Gradient Vector
Before, the derivative of the loss function guided us towards the minimizing parameter value. 7281977
On a 3D (or higher) loss surface, the gradient is a vector of partial derivatives.
A bird’s eye view from above:
L(θ)
θ
1
θ
0
always points towards the
downhill direction of the surface.
Note: The partial derivatives above are the length+direction
of each component of the gradient vector. 69
Note: The 2D gradient is not tangent to the 3D loss surface!

## slide 70

Gradient Descent in Multiple Dimensions
Recall our 1D update rule: 7281977
Now, for models with multiple parameters, we work in terms of vectors:
Written in a more compact form:
70

## slide 71

7281977
LECTURE 14
sklearn and Gradient Descent I
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
71

## slide 72

Bonus: Time Complexity of the Normal Equation
Solution to the normal equation: 7281977
-1
1
d
n n
T T
X X
d d
n X n Y
n dot products for each of d rows, repeated over d columns
72

## slide 73

Bonus: Time Complexity of the Normal Equation
Solution to the normal equation: 7281977
-1
1
n
d
T
X
d
T
X X
d n Y
2
O(nd ) n dot products for each of d rows
73

## slide 74

Bonus: Time Complexity of the Normal Equation
Solution to the normal equation: 7281977
-1
1
d
X
T
X X d T
d
Y
2
O(nd ) O(nd)
74

## slide 75

Bonus: Time Complexity of the Normal Equation
Solution to the normal equation: 7281977
1
d
X
(XTX)-1 d T
d
Y
2 3
O(nd ) + O(d ) O(nd)
Matrix inversion runs in cubic time
75

## slide 76

Bonus: Time Complexity of the Normal Equation
Solution to the normal equation: 7281977
1 1
d
X
d (XTX)-1 d T
d
Y
2 2 3
O(d ) O(nd ) + O(d ) O(nd)
Final multiplication
76

## slide 77

Bonus: Time Complexity of the Normal Equation
Solution to the normal equation: 7281977
1 1
d
X
d (XTX)-1 d T
d
Y
2 2 3
O(d ) O(nd ) + O(d ) O(nd)
This term dominates the complexity and can be problematic for high
dimensional models and very large datasets.
77
