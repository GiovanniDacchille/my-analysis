# [D100 F25] Lec 10 - Modeling & SLR

- Source: `data/raw/data100/slides/[D100 F25] Lec 10 - Modeling & SLR.pdf`
- SHA-256: `E1C05DA712DBBB62063A77F03A9B54F6D08606725C10BCFE9700D41FC68F2197`
- Pages: 57

## slide 1

1978029
Join at slido.com
#1978029
Click Present with Slido or install our Chrome extension to display joining
ⓘ
instructions for participants while presenting.

## slide 2

1978029
LECTURE 10
Introduction to Modeling, SLR
Understanding the utility of models and the simple linear regression (SLR) model
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
2

## slide 3

📣 Announcements!
Lab 4 due Wednesday. 1978029
HW 4 due Thursday.
Josh's OH on Zoom today 1-2pm. See Ed for Zoom link.
Folks on Zoom who want to "talk with neighbors" → We unfortunately do not have capacity to
manage breakout rooms for those who do/do not want to interact. Maybe post on Ed to find a
group and set up a separate Zoom during lecture?
Midterm 1 now on-paper on 10/16! Complete midterm availability form by Wed 10/1 midnight.
Fill out the form →
3

## slide 4

Plan for Next Few Lectures: Modeling
1978029
?
Ask a question Obtain data
Understand the Understand
world the data
Reports, Decisions,
and Solutions
(today)
Modeling I: Modeling II: Modeling III:
Intro to Modeling, Simple Different models, loss Multiple Linear
Linear Regression functions, linearization Regression
4

## slide 5

1978029
• What is a Model?
• Data 8 Review
• Regression Line, Correlation
• The Modeling Process
• Choose a Model
• Choose a Loss Function
• Fit the Model
• Evaluate the Model
Today’s Roadmap
Lecture 10, Data 100 Fall 2025
5

## slide 6

1978029
• What is a Model?
• Data 8 Review
• Regression Line, Correlation
• The Modeling Process
• Choose a Model
• Choose a Loss Function
• Fit the Model
• Evaluate the Model
What is a Model?
Lecture 10, Data 100 Fall 2025
6

## slide 7

What is a Model?
A model is an idealized representation of a system. 1978029
Essentially, all models
are wrong, but some
are useful.
Example:
We model the fall of an object on Earth as subject to a constant
acceleration of 9.81 m/s² due to gravity.
● Approximate description of a system.
● It doesn’t account for air resistance, topography, etc.
● But in practice, it’s often accurate enough to be useful!
George Box, Statistician
(1919-2013)
7

## slide 8

Three Reasons for Building Models
Reason 1: Inference Reason 2: Prediction Reason 3: Causality 1978029
Make sense of phenomena . Make accurate predictions on Assess whether one thing causes
● How do parents' heights new data. something else.
relate to children's heights? ● Is an email spam or not? ● Does smoking cause lung
● What is the correlation of ● Generate a summary of a cancer?
income and education? 10-page article ● Does a job training program
increase employment?
We often want simple and Here, we want accurate
interpretable models to help us predictions, at the cost of a less Harder! Most statistical tools infer
understand relationships. interpretable or black-box model association, not causation.
(e.g., deep learning).
Causality will not be the focus of
Data 100.
Most of the time, we want to strike a balance between
See Stat 156 or Data 102.
interpretability and accuracy .
8
Note: These three reasons can overlap! The distinctions are not always clear cut.

## slide 9

1978029
• What is a Model?
• Data 8 Review
• Regression Line, Correlation
• The Modeling Process
Data 8 Review:
• Choose a Model
• Choose a Loss Function
Regression Line & • Fit the Model
• Evaluate the Model
Correlation
Lecture 10, Data 100 Fall 2025
9

## slide 10

Incoming Tsunami of Notation!
1978029
Notation of
Statistical Models
Be kind to yourself 💙
Don't take symbols for granted → Ask+clarify why we use them!
Pattern-memorizing is a short-term quick fix. It will bite you in the long run. Beware!
10

## slide 11

[Data 8 Review] The Regression Line
From Data 8 ( textbook ): 1978029
The regression line is the unique straight line
that minimizes the mean squared error of
estimation among all straight lines.
For every chapter of the novel Little Women,
Estimate the # of characters based on the
number of periods in that chapter.
11

## slide 12

[Data 8 Review] Correlation
From Data 8 ( textbook ): 1978029
Define the following:
The correlation is the average of
data
the product of x and y, both
measured in standard units.
means standard deviations
in standard units:
Standard units of → The # of SDs from the mean ( )
Correlation measures
the strength of a
linear association
between two variables.
r = –0.12 r = 0.95 r = –0.72 ⚠ r = 0.06
12
Don't worry about memorizing the correlation formula! Understand what standardizing is, though.

## slide 13

Correlation - Intuition
1978029
Intuition: When x and y have the same sign [ in standard units ] , the (x , y ) pair contributes
i i i i
positively to correlation. Opposite signs contribute negatively.
If = 0, = 0, 𝝈 =1, 𝝈 =1:
x y
x <0
i
Correlation measures x >0 y >0
i i
the strength of a y >0
i
linear association
between two variables.
x <0 x >0
r = –0.12 r = 0.95 r = –0.72 ⚠ r = 0.06
i i
13
y <0 y <0
i i

## slide 14

[Data 8 Review] The Regression Line
● When and measured in standard units , 1978029
the regression line for predicting from
has slope and passes through the origin:
Intuition: If r=1, we have
perfect prediction!
● In the original units of the data, this becomes:
14

## slide 15

[Data 8 Review] The Regression Line
Recall regression line equation 1978029
Goal: Derive and define
everything on this slide!
slope:
intercept:
15

## slide 16

[Data 8 Review] The Regression Line
Recall regression line equation: 1978029
Goal: Derive and define
everything on this slide!
slope:
intercept:
16

## slide 17

1978029
• What is a Model?
• Data 8 Review
• Regression Line, Correlation
• The Modeling Process
• Choose a Model
• Choose a Loss Function
The Modeling • Fit the Model
• Evaluate the Model
Process
Lecture 10, Data 100 Fall 2025
17

## slide 18

Models in Data 100
In Data 100, we’ll treat a model as a function describing the relationship between variables. 1978029
Dataset Observation Prediction
If we use to predict , the
predictions are denoted as
● Independent ● Dependent
variable variable
Models
● Input ● Output
● ● Some models we will see in the next
Feature Outcome
● Attribute ● Response few lectures:
Parametric
models
18

## slide 19

Models in Data 100: Parametric Models
Parametric models are described by parameters 1978029
● The values are not parameters → Think of them as given/fixed/constant.
● Parameters are like sound settings → Different songs sound best with different settings!
Any linear model with
Model parameter(s)
parameters
19

## slide 20

Models in Data 100: Parametric Models
Parametric models are described by parameters 1978029
● The values are not parameters → Think of them as given/fixed/constant.
● Parameters are like sound settings → Different songs sound best with different settings!
is an estimate of a parameter based on a sample of values.
○ The "hat" denotes a estimated or predicted quantity.
○ is a prediction. is estimated from data. is one possible sound setting.
We pick the " best " estimated parameters according to some chosen criterion. More soon.
Any linear model with
Model parameter(s)
parameters
Estimated parameter(s),
The "best" fitting linear model
"best" fit to data
with parameters
20

## slide 21

Models in Data 100: Parametric Models
Parametric models are described by parameters 1978029
● The values are not parameters → Think of them as given/fixed/constant.
● Parameters are like sound settings → Different songs sound best with different settings!
is an estimate of a parameter based on a sample.
○ The "hat" denotes a estimated or predicted quantity.
○ is a prediction. is estimated from data.
We pick the " best " estimated parameters according to some chosen criterion. More soon.
Note: Not all statistical models have parameters!
KDEs and k-Nearest Neighbor classifiers (and others!) are
Any linear model with
Model parameter(s) non-parametric models.
parameters
Estimated parameter(s),
The "best" fitting linear model
"best" fit to data
with parameters
21

## slide 22

The Modeling Process
1978029
How should we represent the world? What
1. Choose a model
are the parameters of the chosen model?
2. Choose a loss
How do we quantify prediction error?
function
How do we choose the "best" values of the
3. Fit the model
parameter(s) of our model given the data?
4. Evaluate model
How do we evaluate whether our fitted
performance
model is "good"?
22

## slide 23

1978029
• What is a Model?
• Data 8 Review
• Regression Line, Correlation
• The Modeling Process
• Choose a Model
• Choose a Loss Function
• Fit the Model
• Evaluate the Model
Choose a Model
Lecture 10, Data 100 Fall 2025
23

## slide 24

Simple Linear Regression: Our First Model
Simple Linear Regression Model ( SLR ) 1978029
Data 8 Data 100
notation: notation:
SLR is a parametric model : The slope and intercept
are parameters that determine the shape of the model.
24

## slide 25

The Modeling Process
✅
1978029
How should we
SLR model
1. Choose a model
represent the world?
2. Choose a loss
How do we quantify
function prediction error?
How do we choose the
3. Fit the model best parameters of our
model given our data?
How do we evaluate
4. Evaluate model
whether this process gave
performance
rise to a good model?
25

## slide 26

1978029
• What is a Model?
• Data 8 Review
• Regression Line, Correlation
• The Modeling Process
• Choose a Model
• Choose a Loss Function
• Fit the Model
• Evaluate the Model
Loss Functions
Lecture 10, Data 100 Fall 2025
26

## slide 27

The Modeling Process
✅
1978029
How should we
SLR model
1. Choose a model
represent the world?
2. Choose a loss
How do we quantify
function prediction error?
How do we choose the
3. Fit the model
best parameters of our
model given our data?
How do we evaluate
4. Evaluate model
whether this process gave
performance
rise to a good model?
27

## slide 28

Which is best?
1978029
Based on your interpretation of the data, which of
these three sets of parameters is best?
In this Slido, we have 3 options to choose from.
For every chapter of the novel Little Women,
In practice, our parameter domain is all real #s,
Estimate the # of characters based on the
i.e.,
# of periods in that chapter.
🤔
28

## slide 29

1978029
Which of these lines
matches the data better?
Click Present with Slido or install our Chrome extension to activate this poll
ⓘ
while presenting.

## slide 30

Loss Functions
We need a metric of how "good" or "bad" our predictions are. 1978029
A loss function characterizes the cost or error from a particular model.
● Loss quantifies how bad a prediction is for a single observation.
● If our prediction is close to the actual value , we want low loss .
● If our prediction is far from the actual value , we want high loss .
There are many different loss functions! Our choice depends on the estimation task:
○ Are outputs quantitative or qualitative?
○ How much should outliers influence the analysis?
○ Are all errors equally costly? (e.g., false negative test v. false positive test for cancer)
30

## slide 31

1978029
If we want to penalize large residuals more
than small residuals, which loss function
is more ideal?
Click Present with Slido or install our Chrome extension to activate this poll
ⓘ
while presenting.

## slide 32

L2 and L1 Loss
Squared Loss Absolute Loss 1978029
Also called " L2 loss ". Also called " L1 loss ".
→ good prediction → loss=0 → good prediction → loss=0
far from → bad prediction → lots of loss far from → bad prediction → some loss
For our SLR model For our SLR model
32

## slide 33

Residuals as Loss Function?
Why don't we use residual error as the loss function? 1978029
Doesn't make sense: Big negative errors shouldn't
cancel out big positive errors!
For every chapter of the novel Little Women,
Estimate the # of characters based on the
number of periods in that chapter.
33

## slide 34

Empirical Risk is Average Loss over Data
We care about prediction quality on our entire dataset, not just loss on one point. 1978029
The average loss (aka empirical risk ) across all points (x ,y ) … (x ,y )
1 1 n n
:
"The average loss of a model for a
given/fixed/constant dataset is a function of the
value of the model parameters."
Why is average loss a function of ? Our choice of determines → For example,
Two common examples of average loss:
Mean Mean
Squared Absolute
Error (MSE) Error (MAE)
L2 loss L1 loss
34
Why does R have a hat? It's estimated from a sample of data. The "true" risk is computed over the entire population (unobserved!).

## slide 35

The Modeling Process
✅
1978029
How should we
SLR model
1. Choose a model
represent the world?
✅
Squared loss
2. Choose a loss
How do we quantify
function prediction error?
How do we choose the
3. Fit the model
best parameters of our
MSE for SLR
model given our data?
The combination of model + loss
How do we evaluate
4. Evaluate model that we focus on today is known as
whether this process gave
performance least squares regression .
rise to a good model?
35

## slide 36

1978029
2-minute stretch break!
GPT4o
36

## slide 37

The Modeling Process
✅
1978029
How should we
SLR model
1. Choose a model
represent the world?
✅
Squared loss
2. Choose a loss
How do we quantify
function prediction error?
How do we choose the
3. Fit the model
best parameters of our
model given our data?
We want to find that minimize
this objective function .
How do we evaluate
4. Evaluate model
whether this process gave
performance
rise to a good model?
37

## slide 38

1978029
• What is a Model?
• Data 8 Review
• Regression Line, Correlation
• The Modeling Process
• Choose a Model
• Choose a Loss Function
• Fit the Model
• Evaluate the Model
Fit the Model
Lecture 10, Data 100 Fall 2025
38

## slide 39

Minimizing MSE for the SLR Model
Recall: We wanted to pick the regression line 1978029
that minimizes the Mean Squared Error :
MSE(θ ,θ )
0 1
θ
1
θ
Optimality conditions → Lowest MSE
0
→ Best parameters θ and θ !
0 1 39
Technically, we should show 2nd derivatives are positive. But, for MSE, this is guaranteed.

## slide 40

Partial Derivative of MSE with Respect to
1978029
Derivative of
Derivative of
sum is sum
sum is sum
of derivatives
of derivatives
Chain rule Chain rule
Simplify
Simplify
constants
constants
40

## slide 41

Partial Derivative of MSE with Respect to
1978029
Derivative of
Derivative of
sum is sum
sum is sum
of derivatives
of derivatives
Chain rule Chain rule
Simplify
Simplify
constants
constants
41

## slide 42

Partial Derivative of MSE with Respect to
1978029
Derivative of
Derivative of
sum is sum
sum is sum
of derivatives
of derivatives
Chain rule Chain rule
Simplify
Simplify
constants
constants
42

## slide 43

Estimating Equations
To find the best values, we set derivatives equal to zero to obtain the optimality conditions: 1978029
“Equivalent”
Estimating equations
To find the best , we need to solve the estimating equations on the right.
Lots of algebra! No advanced math required. See skipped slides.
43

## slide 44

Estimating Equations
Estimating equations are the equations that the model fit has to solve. They help us: 1978029
● Derive the estimates.
● Understand what our model is paying attention to.
For SLR:
● The residuals should sum to zero .
● The residuals should be orthogonal to the predictor variable .
● See OLS lecture for more intuition.
44

## slide 45

From Estimating Equations to Estimators
Goal: Choose to solve two estimating equations: 1978029
1 2
and
1
Separating terms
45

## slide 46

From Estimating Equations to Estimators
Goal: Choose to solve two estimating equations: 1978029
1 2
and
1
{ {
Separating terms
46

## slide 47

From Estimating Equations to Estimators
Goal: Choose to solve two estimating equations: 1978029
1 2
and
1
{ {
Separating terms
47

## slide 48

From Estimating Equations to Estimators
Goal: Choose to solve two estimating equations: 1978029
1 2
and
Now, let's try: 2 - 1 *
48

## slide 49

From Estimating Equations to Estimators
1978029
Reminder
Plug in definitions of correlation and SD:
Solve for :
49

## slide 50

We end up with equations from Data 8!
1978029
See skipped slides for the full derivation. 50

## slide 51

1978029
• What is a Model?
• Data 8 Review
• Regression Line, Correlation
• The Modeling Process
• Choose a Model
• Choose a Loss Function
• Fit the Model
• Evaluate the Model
Evaluate the Model
Lecture 10, Data 100 Fall 2025
51

## slide 52

The Modeling Process
✅
1978029
How should we
SLR SLR model model
1. Choose a model
represent the world?
✅
Squared loss
2. Choose a loss
How do we quantify
function prediction error?
✅
How do we choose the
3. Fit the model MSE for SLR
best parameters of our
model given our data?
How do we evaluate
4. Evaluate model
whether this process gave
performance
rise to a good model?
52

## slide 53

Evaluating Models
What are some ways to determine if our model was a good fit to our data? 1978029
1. Visualize data:
Plot the data. Does it look like a linear relationship?
2. Performance metrics:
Root Mean Square Error (RMSE)
● Square root of mean squared error (MSE) → So RMSE is in the same units as .
● Lower RMSE → More "accurate" predictions (i.e., lower "average loss" across data)
3. Visualize residuals:
Look at a residual plot of to visualize the difference between actual and
predicted values. Is there a pattern? For a good linear model, there shouldn't be!
53

## slide 54

Four Mysterious Datasets (Anscombe’s quartet)
1978029
Model evaluation steps:
1. Visualize original data
2. Performance Metrics
For our simple linear least square model, use RMSE.
3. Residual Visualization
4 datasets could have similar aggregate
statistics but still be wildly different:
x_mean : 9.00, y_mean : 7.50
Demo x_stdev: 3.16, y_stdev: 1.94
r = Correlation(x, y): 0.816
theta_0_hat: 3.00, theta_1_hat: 0.50
lec05.ipynb RMSE: 1.119
54

## slide 55

Four Mysterious Datasets (Anscombe’s quartet)
The four datasets each have the same mean of x, mean of y, SD of x, 1978029
SD of y, and r value.
• Since our SLR model only depends on these quantities, they all
have the same regression line .
However, only one of these four sets of data makes sense to model
using SLR.
Before
modeling, you
Demo
should always
visualize your
lec05.ipynb data first!
55

## slide 56

Anscombe’s quartet: Residuals
1978029
Model evaluation steps:
1. Visualize original data, Compute Statistics
2. Performance Metrics
For our simple linear least square model, use RMSE.
3. Residual Visualization
From Data 8:
The residual
Demo
plot of a good
regression
lec05.ipynb shows no
pattern.
56

## slide 57

1978029
Lecture 10
Introduction to Modeling, SLR
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
57
