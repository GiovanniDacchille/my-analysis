# [D100 F25] Lec 11 - Constant Model, Loss, and Transformations

- Source: `data/raw/data100/slides/[D100 F25] Lec 11 - Constant Model, Loss, and Transformations.pdf`
- SHA-256: `A518B5D213493FB2067C1792B824F79A3B806BE8BEB785E9664CF527F63BF2F2`
- Pages: 76

## slide 1

3111292
Join at slido.com
#3111292
Click Present with Slido or install our Chrome extension to display joining
ⓘ
instructions for participants while presenting.
1

## slide 2

⚠ Reminder to start the Zoom recording!
3111292
LECTURE 11
Constant Model, Loss, and
Transformations
Adjusting the Modeling Process: different models, loss functions, and data
transformations.
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
2

## slide 3

📣 Announcements!
Homework 4 is due tonight. 3111292
My OH are on Zoom today 1-2pm. See Ed for link.
Midterm 1 is on-paper on Thursday, 10/16.
● You will be assigned a time/location based on your response to the availability form ,
which was due last night at midnight. Fill it out if you have not already.
● More midterm logistics (and study resources) coming soon!
3

## slide 4

HW3 Open-ended question
3111292
Lots of submissions look a bit "over-formatted".
Focus on the content!
4

## slide 5

HW3 Open-ended question
3111292
5

## slide 6

HW3 Open-ended question
3111292
6

## slide 7

Plan for Next Few Lectures: Modeling
3111292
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
7

## slide 8

3111292
Modeling Process
• Iteration 1: SLR + MSE (last time!)
• Iteration 2: Constant Model + MSE
• Iteration 3: Constant Model + MAE
Transformations of Linear Models
Notation for Multiple Linear Regression
Today's Roadmap
Lecture 11, Data 100 Fall 2025
8

## slide 9

3111292
Modeling Process
• Iteration 1: SLR + MSE (last time!)
• Iteration 2: Constant Model + MSE
Iteration 2:
• Iteration 3: Constant Model + MAE
Transformations of Linear Models
Constant Model +
Notation for Multiple Linear Regression
MSE
Lecture 11, Data 100 Fall 2025
9

## slide 10

Visualizing the sum of squared error for simple linear regression (SLR)
3111292
Ŷ = 𝞱 + 𝞱 X
i 0 1 i
Y
Goal of SLR: Make the total area of the
boxes as small as possible.
X
10

## slide 11

Visualizing the sum of squared error for a constant model
3111292
Y
Ŷ = 𝞱
i 0
X
Also known as an intercept-only model. 11

## slide 12

R2 measures quality of linear model fit relative to constant model
3111292
Ŷ = 𝞱 + 𝞱 X
i 0 1 i
Ŷ = 𝞱
i 0
For SLR, R2 = correlation2=r2. More on R2 in a later lecture! 12

## slide 13

The Modeling Process: Using a Different Model
3111292
1. Choose a model SLR model
Constant Model
L2 Loss
2. Choose a loss
Mean Squared Error
function
(MSE)
Minimize
3. Fit the model
average loss
with calculus
4. Evaluate model
performance
13

## slide 14

The Constant Model
You work at a local boba shop and want to predict the daily 3111292
number of drinks sold.
Here's your data from 5 randomly selected previous days:
{20, 29, 22, 21, 33}
You have other info (e.g., the weather and day of week), but
you ignore everything except the historical # of drinks sold.
Your model always predicts the same number.
This is a constant model .
14

## slide 15

The Constant Model
The constant model always predicts the same number—i.e., a constant. 3111292
It ignores any relationships between variables:
● For instance, boba tea sales likely depend on the time of year, the weather, how the
customers feel, whether school is in session, etc.
● Ignoring these factors is a simplifying assumption .
Like SLR, the constant model is a parametric, statistical model:
Do we use the constant model very often exactly as we do above? Not really. But, the constant model is used as the "baseline" model
for R2 and it's closely related to multiple regression with multiple intercepts. So, understanding the constant model is important!
15

## slide 16

The Constant Model
Our parameter 𝞱 is 1-dimensional. 3111292
0
Unlike SLR, no input needed to generate a prediction; we always predict
Like before, we can still determine the best 𝞱 that minimizes average loss on our data.
0
16

## slide 17

The Modeling Process: Using a Different Model
✅
3111292
1. Choose a model SLR model
Constant Model
L2 Loss
2. Choose a loss
Mean Squared Error
function
(MSE)
Minimize
3. Fit the model "Average loss"
average loss
with calculus "Objective function"
"Mean squared error"
4. Evaluate model
performance
Why is there a hat above R? We are estimating the average loss with a sample. Estimated values often have
a hat. Technically, there is also a "true" loss for the entire population from which our sample is drawn. We
would write the expression for this "true" loss without a hat. Don't worry about this for Data 100! 17

## slide 18

The Modeling Process: Using a Different Model
✅
3111292
1. Choose a model SLR model
Constant Model
✅
L2 Loss
2. Choose a loss
Mean Squared Error
function
(MSE)
Minimize
3. Fit the model How does this step change?
average loss
with calculus
4. Evaluate model
performance
Why is there a hat above R? We are estimating the average loss with a sample. Estimated values often have
a hat. Technically, there is also a "true" loss for the entire population from which our sample is drawn. We
would write the expression for this "true" loss without a hat. Don't worry about this for Data 100! 18

## slide 19

Fit the Model: Rewrite MSE for the Constant Model
Recall that Mean Squared Error (MSE) is average squared loss (L2 loss) 3111292
over the data :
L2 loss on a
single datapoint
Given the constant model :
We fit the model by finding the optimal that minimizes the MSE.
19

## slide 20

Fit the Model: Where We Are Headed
3111292
With calculus, we can show that the average loss (i.e., our objective function) is minimized by
Given a dataset, we can also find the minimizing 𝞱 with an iterative algorithm. More soon!
0
20

## slide 21

Fit the Model: Calculus for the General Case
1. Differentiate with respect to : 3. Solve for .
3111292
2. Set equal to 0.
21

## slide 22

Fit the Model: Calculus for the General Case
1. Differentiate with respect to : 3. Solve for .
3111292
Derivative of sum is
sum of derivatives
Chain rule
Simplify constants
2. Set equal to 0.
22

## slide 23

Fit the Model: Calculus for the General Case
1. Differentiate with respect to : 3. Solve for .
3111292
Derivative of sum is
sum of derivatives
Chain rule
Simplify constants
2. Set equal to 0.
23

## slide 24

Fit the Model: Calculus for the General Case
1. Differentiate with respect to : 3. Solve for .
3111292
Derivative of sum is
sum of derivatives
Separate sums
Chain rule
c + c + … + c = nxc
Simplify constants
2. Set equal to 0.
24

## slide 25

Fit the Model: Calculus for the General Case
1. Differentiate with respect to : 3. Solve for .
3111292
Derivative of sum is
sum of derivatives
Separate sums
Chain rule
c + c + … + c = nxc
Simplify constants
2. Set equal to 0.
25

## slide 26

Interpreting
The mean of the outcomes achieves the minimum MSE of the constant model. 3111292
Minimum MSE is the sample variance of y →
R2 (from earlier) is interpreted as the fraction of variance in y "explained" by a linear model.
Technical note: The area is the sum of squared errors, not the MSE. Area/n=MSE. 26
Why "explained" is in quotes: There is no causality here!
Also, the R in the average loss expression is unrelated to R2.

## slide 27

Interpreting
3111292
vs
The arg ument that min imizes MSE
The minimum MSE
In modeling, we care less about minimum loss and more about the minimizer of loss.
.
27

## slide 28

The Modeling Process: Using a Different Model
✅
3111292
Constant Model Constant Model
1. Choose a model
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
with calculus
4. Evaluate model
performance
28

## slide 29

[Data] Comparing Two Different Models, Both Fit with MSE
Modeling the relationship of dugong age (y) and length (x). 3111292
A Dugong [ image source ] Not a Dugong, a Dewgong [ image source ]
Constant Model Simple Linear Regression
Demo
Data: Sample of ages. Data: Sample of (length, age)s.
lec11.ipynb
29

## slide 30

[Loss] Comparing Two Different Models, Both Fit with MSE
Constant Model Simple Linear Regression
3111292
is 1-D . is 2-D .
Loss surface is 2-D . Loss surface is 3-D .
Demo
lec11.ipynb
30

## slide 31

[Fit] Comparing Two Different Models, Both Fit with MSE
Constant Model Simple Linear Regression
3111292
Root MSE (RMSE): 7.72 Root MSE (RMSE): 4.31
Demo
Interpretation of RMSE:
● Constant model RMSE is higher than linear model RMSE
lec11.ipynb
● Constant model has a poorer fit than linear model, using
RMSE as our metric.
31

## slide 32

[Fit] Comparing Two Different Models, Both Fit with MSE
Constant Model Simple Linear Regression
3111292
Predictions on a rug plot . Predictions on a scatter plot .
Demo
lec11.ipynb
Not a great linear fit visually?
We’ll come back to this! 32

## slide 33

3111292
Modeling Process
• Iteration 1: SLR + MSE (last time!)
• Iteration 2: Constant Model + MSE
Iteration 3:
• Iteration 3: Constant Model + MAE
Transformations of Linear Models
Constant Model +
Notation for Multiple Linear Regression
MAE
Lecture 11, Data 100 Fall 2025
33

## slide 34

The Modeling Process: Using a Different Loss Function
✅
3111292
1. Choose a model Constant Model
✅
Let's repeat, but with Mean Absolute
L1 Loss
2. Choose a loss Error (MAE) as our average loss.
Mean Absolute Error
function
(MAE)
Minimize
3. Fit the model
average loss
with calculus
4. Evaluate model
performance
34

## slide 35

The Modeling Process: Using a Different Loss Function
✅
3111292
1. Choose a model Constant Model
✅
Let's repeat, but with Mean Absolute
L1 Loss
2. Choose a loss Error (MAE) as our average loss.
Mean Absolute Error
function
(MAE)
Minimize
3. Fit the model
average loss
with calculus How does this step change?
4. Evaluate model
performance
35

## slide 36

Fit the Model: Rewrite M A E for the Constant Model
Recall that Mean Absolute Error (M A E) is average absolute loss (L1 loss) 3111292
over the data :
L1 loss on a
single datapoint
Given the constant model :
We fit the model by finding the optimal that minimizes the MAE.
36

## slide 37

Exploring M A E: A Piecewise function
Boba dataset {20, 21, 22, 29, 33} (Mean=25) 3111292
Absolute (L1) Loss on one observation: MAE (Mean Absolute Error) across all data:
An absolute value curve, Piecewise linear function…
37
centered at = 20. minimized at… = 22?

## slide 38

Fit the Model: Calculus
1. Differentiate with respect to . The following derivation is beyond what
3111292
we expect you to generate on your own.
But you should understand it.
⚠ Absolute value!
38

## slide 39

Fit the Model: Calculus
1. Differentiate with respect to . The following derivation is beyond what
3111292
we expect you to generate on your own.
But you should understand it.
39

## slide 40

Fit the Model: Calculus
1. Differentiate with respect to .
Note: The derivative of the absolute value when the 3111292
argument is 0 (i.e. when ) is technically
undefined. We ignore this case in our derivation, since
thankfully, it doesn’t change our result (proof left to you).
Sum up for :
–1 if observation > our prediction ;
+1 if observation < our prediction .
40

## slide 41

Fit the Model: Calculus
1. Differentiate with respect to .
3111292
Sum up for :
–1 if observation > our prediction ;
+1 if observation < our prediction .
41

## slide 42

Fit the Model: Calculus
1. Differentiate with respect to .
3111292
2. Set equal to 0.
3. Solve for .
42

## slide 43

Fit the Model: Calculus
1. Differentiate with respect to .
3111292
2. Set equal to 0.
3. Solve for .
43

## slide 44

Fit the Model: Calculus
1. Differentiate with respect to .
3111292
2. Set equal to 0.
3. Solve for .
44

## slide 45

Median Minimizes MAE for the Constant Model
The constant model parameter that minimizes MAE must satisfy:
3111292
# observations # observations
greater than less than
needs to be located where there are an equal number of y 's to the left and right .
i
This is the definition of the median!
For example, in our boba tea dataset
{20, 21, 22, 29, 33}, the value 22 is the median.
45

## slide 46

3111292
The next lecture relies on the geometric
interpretation of linear algebra.
We recommend watching this
3Blue1Brown video (or better, the entire
series) to get a solid understanding of the
geometry of linear algebra.
2-minute stretch break!
46

## slide 47

Summary: Loss Optimization, Calculus, and…Critical Points?
First, define the objective function as average loss. 3111292
● Plug in L1 or L2 loss.
● Plug in model so that resulting expression is a function of .
Then, find the minimum of the objective function:
1. Differentiate with respect to .
Repeat w/partial derivatives
2. Set equal to 0.
if multiple parameters
3. Solve for .
Recall critical points from calculus: could be a minimum, maximum, or saddle point!
● We should technically also perform the second derivative test, i.e., show .
● MSE has a property— convexity —that guarantees that is a global minimum.
● The proof of convexity for MAE is beyond this course.
47

## slide 48

The Modeling Process: Using a Different Loss Function
✅
3111292
1. Choose a model Constant Model
✅
L1 Loss
2. Choose a loss
Mean Absolute Error
function
(MAE)
✅
Minimize
3. Fit the model
average loss
with calculus
4. Evaluate model
performance
48

## slide 49

MSE and MAE: Comparing Optimal Parameters
MSE (Mean Squared Error) MAE (Mean Absolute Error) 3111292
Minimized with sample mean : Minimized with sample median :
Demo
lec10.ipynb
49

## slide 50

MSE and MAE: Finding Minimizing Values
MSE (Mean Squared Error) MAE (Mean Absolute Error) 3111292
Minimized with sample mean : Minimized with sample median :
data = {20, 21, 22, 29, 33}
Demo
Smooth . Easy to minimize ⚠ Piecewise . at each of the
lec10.ipynb
using numerical methods “kinks,” it’s not differentiable.
(in a few weeks). Harder to minimize.
50

## slide 51

MSE and MAE: Comparing Uniqueness of Solutions
MSE (Mean Squared Error) MAE (Mean Absolute Error) 3111292
Suppose we add a 6th observation to our bubble tea dataset:
{20, 21, 22, 29, 33, 35}
Unique : ⚠ Infinitely many s . Any
Demo
in range (22, 29) minimizes MAE.
Equal # of y 's to left and right.
lec10.ipynb i
We typically choose the average
of the boundary values (25.5).
51

## slide 52

MSE and MAE: Comparing Sensitivity to Outliers
MSE (Mean Squared Error) MAE (Mean Absolute Error) 3111292
Minimized with sample mean : Minimized with sample median :
1033
data = {20, 21, 22, 29, 33, }
Demo
⚠ Sensitive to outliers (since
lec10.ipynb More robust to outliers.
they change mean substantially).
Sensitivity also depends on the
dataset size.
52

## slide 53

3111292
Which of the following loss
functions for the constant model
are minimized when θo = ȳ?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 54

Which loss functions for the constant model are minimized when 𝜃 = Ȳ?
0
✅ MSE: We saw earlier in lecture that Ȳ minimizes MSE. 3111292
✅ SSE (Sum of squared error): The 1/n constant does not
impact the minimizing 𝜃 .
0
❌ MAE: We saw earlier that the median of Y minimizes the MAE.
❌ SAE (Sum of absolute error): Like above, the 1/n constant does
not impact the minimizing 𝜃 . So, the median of Y also minimizes
0
the SAE.
54

## slide 55

3111292
Modeling Process
• Iteration 1: SLR + MSE (last time!)
• Iteration 2: Constant Model + MSE
• Iteration 3: Constant Model + MAE
Transformations of Linear Models
Transformations
Notation for Multiple Linear Regression
of Linear Models
Lecture 11, Data 100 Fall 2025
55

## slide 56

Back to Least Squares Regression with Dugongs
3111292
From Data 8 ( textbook ): The residual plot of a good regression shows no pattern.
https://inferentialthinking.com/chapters/15/5/Visual_Diagnostics.html 56

## slide 57

Back to Least Squares Regression with Dugongs
Age by Length Residual Plot 3111292
r = 0.83
The scatter plot is non-linear , so the SLR residual plot shows a pattern indicative of a bad fit.
To improve the fit, we can linearize the data with a transformation.
57

## slide 58

Possible Transformations
3111292
Age is unconstrained.
Squish differences with
log(Age) transform.
Length is compressed.
Magnify differences with (Length)2 transform.
58

## slide 59

Effect of log and squaring transformations
No transformation 3111292
[ Raw; natural scale ] Log transformation Squaring transformation
Very subtle improvement in linearity.
Big improvement in linearity.
Hard to see here—wait a few slides!
59

## slide 60

SLR outcomes always linear in the provided feature
3111292
SLR doesn't "know" that the output is logged Age or the input is squared Length.
● To SLR, log(Age) and Length2 are just vectors of values!
● The outcome provided to SLR is always modeled as linear in the provided feature.
60
Note: When squaring a feature, we usually include the linear feature for extra flexibility (e.g., Ŷ = 𝜃 + 𝜃 X + 𝜃 X2). Next lecture!
0 1 2

## slide 61

SLR outcomes always linear in the provided feature
3111292
A lot better!
A tiny bit better.
61
Note: When squaring a feature, we usually include the linear feature for extra flexibility (e.g., Ŷ = 𝜃 + 𝜃 X + 𝜃 X2). Next lecture!
0 1 2

## slide 62

Visualizing log-transformed predictions on natural scale
3111292
We know that the y-variable is log(Age). To the SLR model, it's just numbers!
● To get Age predictions, we exponentiate the log(Age) predictions.
Log(Age) predictions are linear in Length. Age predictions are not linear in Length.
62

## slide 63

Visualizing squared features on natural scale
3111292
Just a tiny bit of curvature!
Black line
We need more flexibility.
is straight!
See footnote.
Unlike SLR, we know that the x-variable is Length2!
● Predictions are already on the Age scale, so no need to change the y-axis.
● We can use the non-transformed feature (Length) on the x-axis to see non-linearities.
Age predictions are linear in Length2, but not linear in Length.
63
Note: When squaring a feature, we usually include a linear term for extra flexibility (e.g., Ŷ = 𝜃 + 𝜃 X + 𝜃 X2). Next lecture!
0 1 2

## slide 64

3111292
Modeling Process
• Iteration 1: SLR + MSE (last time!)
• Iteration 2: Constant Model + MSE
Notation for
• Iteration 3: Constant Model + MAE
Transformations of Linear Models
Multiple Linear
Notation for Multiple Linear Regression
Regression
Lecture 11, Data 100 Fall 2025
64

## slide 65

A Note on Terminology
There are several equivalent terms in the context of regression. 3111292
Feature (s) Output Weight (s)
Covariate(s) Outcome Parameter (s)
Independent variable (s) Response Coefficient(s) 4
Explanatory variable(s) Dependent variable 2
Predictor(s)
Input(s)
Prediction Estimator (s)
Regressor(s)
Predicted response Optimal parameter (s)
Estimated value
1 3 5
Bolded terms are the most Match each column
common in this course. with the appropriate term:
65

## slide 66

3111292
Please rank the variables to match them
with their appropriate terms (i.e., rank 2
should match "Outcome" / "Response"
and rank 3 should match "Prediction"):
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 67

A Note on Terminology
There are several equivalent terms in the context of regression. 3111292
Feature (s) Output Weight (s)
Covariate(s) Outcome Parameter (s)
Independent variable (s) Response Coefficient(s)
Explanatory variable(s) Dependent variable
Predictor(s)
Input(s)
Prediction Estimator (s)
Regressor(s)
Predicted response Optimal parameter (s)
Estimated value
Bolded terms are the most
common in this course.
A datapoint is also called an observation.
67

## slide 68

Extending SLR to more than one input
In SLR, we predict one output with one input. 3111292
In real prediction scenarios, we often want to account for more than one input.
Example: Predict cat's ages as a
linear model of 2 features:
length and weight .
intercept parameter parameter
for length for weight
68

## slide 69

Multiple Linear Regression (i.e., ordinary least squares, or OLS)
Define the multiple linear regression model: 3111292
Parameter vector
69

## slide 70

Multiple Linear Regression (i.e., ordinary least squares, or OLS)
Define the multiple linear regression model: 3111292
Parameter vector
This is a linear combination of 's , each scaled by
In other words, is linear in
single input single
(p features) prediction
70

## slide 71

Multiple Linear Regression (i.e., ordinary least squares, or OLS)
3111292
More on OLS next week!
71

## slide 72

3111292
Lecture 11
Constant Model, Loss, and
Transformations
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
72

## slide 73

3111292
Bonus: Constant
Model MSE,
Algebraic
Approach
Lecture 11, Data 100 Fall 2025
73

## slide 74

MSE Minimization Using an Algebraic Trick
It turns out that in this case, there’s another rather elegant way of performing the same 3111292
minimization algebraically, but without using calculus.
● We present this derivation in the next few slides.
● In this proof, you will need to use the fact that the sum of deviations from the mean is 0
(in other words, that ). We present that proof here:
For example, this mini-proof shows
1 + 2 + 3 + 4 + 5 is the same as
3 + 3 + 3 + 3 + 3.
● Our proof will also use the definition of the variance of a sample. As a refresher:
Equal to the MSE of the sample mean!
74

## slide 75

MSE Minimization Using an Algebraic Trick
3111292
This proof relies on an
algebraic trick. We can write
the difference a - b as
(a - c) + (c - b), where a, b, and
c are any numbers.
Using that fact, we can write
, where
, our sample mean.
Also note: going from line 3 to
4, we distribute the sum to the
individual terms. This is a
from the previous slide property of sums you should
become familiar with!
variance of sample!
75

## slide 76

Minimization Using an Algebraic Trick
In the previous slide, we showed that . 3111292
● Since variance can’t be negative, the first term is greater than or equal to 0.
○ Of note, the first term doesn’t involve at all. Changing our model won’t change
this value, so for the purposes of determining , we can ignore it.
● The second term is being squared, and so also must be greater than or equal to 0.
○ This term does involve , and so picking the right value of will minimize our
average loss.
○ We need to pick the that sets the second term to 0.
○ This is achieved when . In other words:
Looks familiar!
76
