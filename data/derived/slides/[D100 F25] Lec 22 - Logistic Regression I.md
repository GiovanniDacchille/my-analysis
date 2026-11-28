# [D100 F25] Lec 22 - Logistic Regression I

- Source: `data/raw/data100/slides/[D100 F25] Lec 22 - Logistic Regression I.pdf`
- SHA-256: `24FB31E1AD986894CAF7562C7B1F60C1C38620B4ADE7281F2E5E88F3A0C19F56`
- Pages: 89

## slide 1

3442548
Join at slido.com
#3442548
ⓘ Start presenting to display the joining instructions on this slide.

## slide 2

3442548
LECTURE 22
Logistic Regression I
Moving from regression to classification.
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
2

## slide 3

Announcements!
3442548
Midterm 2 is Thursday.
● OLS+GD+Probability material is a lot more math-heavy than Midterm 1 material.
● For this reason, many students will find Midterm 2 harder than Midterm 1.
● Study hard! Don't be complacent.
Evaluations open in one week!
3

## slide 4

Course Evaluations Research from Peterson et al. (2019)
3442548
Four large classes, two male + two female instructors w/ lots of experience.
Randomize students within each course:
1. Standard evaluation.
OR
2. Standard evaluation + unconscious bias statement:
“Student evaluations of teaching play an important role in the review of faculty. Your opinions influence the review
of instructors that takes place every year. Iowa State University recognizes that student evaluations of teaching
are often influenced by students’ unconscious and unintentional biases about the race and gender of the
instructor. Women and instructors of color are systematically rated lower in their teaching evaluations than
white men, even when there are no actual differences in the instruction or in what students have learned. As
you fill out the course evaluation please keep this in mind and make an effort to resist stereotypes about
professors. Focus on your opinions about the content of the course (the assignments, the textbook, the in-class
material) and not unrelated matters (the instructor’s appearance).”
4

## slide 5

Course Evaluations Research from Peterson et al. (2019)
3442548
Control: Standard evaluation
Treatment: Stanford evaluation + unconscious bias statement
Overall rating of course.
Male instructors
5
4
No significant differences.
3
2
1
5

## slide 6

Course Evaluations Research from Peterson et al. (2019)
3442548
Control: Standard evaluation
Treatment: Stanford evaluation + unconscious bias statement
5
4
Overall rating of course.
Female instructors
About a 0.5 point average increase!
3
2
1
6

## slide 7

Course Evaluations Research from Peterson et al. (2019)
3442548
What do we learn from this experiment (and others)?
● Unconscious biases possibly had strong effects on evaluations.
● Course evaluations are definitely fickle; we can be easily swayed!
This is concerning, especially since evaluations often influence re-hiring and promotion.
How do we combat these limitations?
● Awareness. Hunger, sleep, weather, and other biases may influence your judgment.
● Think big picture. Don't fixate on the most recent lecture or little annoyances.
● It's good to complain! Just be constructive. "I didn't like X; I would have preferred Y."
Fickle: likely to change frequently without necessarily good reason 7

## slide 8

3442548
• Regression vs. Classification
• The Logistic Regression Model
• Log odds and linearity
• Cross-Entropy Loss
Regression vs.
Classification
Lecture 22, Data 100 Fall 2025
8

## slide 9

Beyond Regression
Up until this point, we have been working exclusively with linear regression. 3442548
In the machine learning “landscape,” there are many other types of learning problems:
9

## slide 10

Beyond Regression
Up until this point, we have been working exclusively with linear regression. 3442548
In the machine learning “landscape,” there are many other types of learning problems
Take CS 188
or Data 102
✅
This week Next week
10

## slide 11

So Far: Regression
In regression, we use quantitative features to predict a numeric unbounded output. 3442548
-∞ ∞
Input: numeric features Model: linear combination Output: numeric prediction
Examples:
● Predict tip from total bill
● Predict mpg from hp
● Predict goal difference from turnover %
11

## slide 12

Now: Classification
In classification, we use quantitative features to predict a qualitative (categorical) output. 3442548
Examples:
● Predict day of week from total bill
● Predict model of car from hp
● Predict which team won from turnover %
We model probabilities of each class and transform them into a predicted outcome:
WÔN=0
Win?
or
If p ≥ 0.5: Predict a win
If p < 0.5: Predict a loss WÔN=1
Model: linear combination
Input: numeric features Decision rule Output:
transformed by sigmoid
Predicted class
12

## slide 13

Kinds of Classification
y 3442548
We want to predict some categorical variable , or response , .
🪙 Binary classification [Data 100]
● Two classes disease or no
win or lose spam or ham
y disease
● Responses ( ) are either 0 or 1
🤹 Multiclass classification
● Many classes
● Image labeling and sentiment analysis (positive, negative, or neutral).
Structured prediction tasks
● Predicting a structured object instead of a discrete class
● Examples: Translation and ChatGPT.
13

## slide 14

The Modeling Process
Regression ( ) Classification ( )
3442548
Linear Regression
1. Choose a model
??
2. Choose a loss
Squared Loss or
??
function
Absolute Loss
Regularization Regularization
3. Fit the model
Sklearn/Gradient descent Sklearn/Gradient descent
4. Evaluate model ??
R2, Residuals, etc.
performance (Next lecture!)
14

## slide 15

3442548
• Regression vs. Classification
• The Logistic Regression Model
• Log odds and linearity
• Cross-Entropy Loss
The Logistic
Regression Model
Very confusing language!
We use logistic regression to perform
Lecture 22, Data 100 Fall 2025 classification. Here, “regression” refers to fitting a
function mapping inputs to outputs, not the task
being performed.
15

## slide 16

The games Dataset
New modeling task, new dataset. 3442548
The games dataset describes the win/loss results of basketball teams.
Difference in field goal
success rate between
teams
If a team won their game, then WON=1
16

## slide 17

Why Not OLS?
I suppose it is tempting, if the only tool you have is a hammer, to treat
3442548
everything as if it were a nail.
– Abraham Maslow, The Psychology of Science
Demo
Problems:
● The output can be outside the label range {0, 1}.
● Some outputs can’t be interpreted: What does a class of
“-0.6” mean? 17

## slide 18

Back to Basics: the Graph of Averages
Clearly, OLS is a suboptimal fit to our data with binary outcomes. We need to start fresh. 3442548
In Data 8, you built up to the idea of linear regression by considering the graph of averages .
For an input x, compute the average value of y for all nearby x, and predict that. [Data 8 textbook ]
18

## slide 19

Graph of Averages for Our Classification Task
For an input x, compute the average value of y 3442548
for all nearby x , and predict that.
[Data 8 textbook ]
Demo
19

## slide 20

Graph of Averages for Our Classification Task
3442548
Better fit to our data than OLS!
Some observations:
● All predictions are between 0 and 1.
● Our predictions are non-linear.
○ Specifically, we see an “S” shape.
20

## slide 21

Graph of Averages for Our Classification Task
3442548
To compute the average of a bin, we:
● Count the number of wins in the bin.
● Divide by the total # of datapoints in the bin.
P(Y=1 | Bin 0) P(Y=1 | Bin 10)
This is the probability that Y=1 in that bin!
"The probability that Y=1…" "...given that we are in a particular bin."
21

## slide 22

Predicting Probabilities
Our curve models the probability that Y = 1 for a particular value of x. 3442548
This is consistent with our observation that all predictions should be between 0 and 1.
● The predictions represent probability estimates.
New modeling goal: Model the probability of a datapoint belonging to Class 1.
22

## slide 23

Transforming real-valued features into [0,1] probabilities
Our S-shaped probability curve doesn’t match any relationship we’ve seen before. 3442548
● We need to identify a function that maps (-∞, ∞) inputs to (0,1) outputs.
23

## slide 24

H
o
w
to D
o
c n
h o
a
n t
g 3442548 e
e d
it
th
e
d
e
s
ig
n
Suppose I apply the logarithm to a set of
values between 0 and ∞. What's the
widest possible range of the transformed
values?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 25

Log(x) maps (0, ∞) inputs to (-∞, ∞) outputs
3442548
As x increases, log(x) also
increases without bound
Also note that the logarithm
is strictly increasing. Thus,
log(x) maps (0, ∞) to the
range (-∞, ∞)
As x approaches 0 (from the
positive side), log(x) decreases
without bound
25

## slide 26

H
o
w
to D
o
c n
h o
a
n t
g 3442548 e
e d
it
th
e
For our classification task, we have (-∞, d
e
s
ig
n
∞) real-valued inputs and 0, 1] outputs
(i.e., probabilities).
Which of the following functions maps
real-valued inputs to values between 0
and 1, similar to our S-shaped curve?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 27

Which functions maps (-∞, ∞) inputs to (0, 1) outputs?
log(x) 3442548
ex
Not S-shaped, and Not S-shaped, maps S-shaped, maps -∞ to 0
undefined for negative x. positive x to values greater and ∞ to 1.
than 1 (thus, not in [0,1])
27
There are other functions that do this, too.

## slide 28

The sigmoid (𝝈) function
Also known as the logistic function or the inverse logit function. 3442548
In Data 100, we will default to this formulation of the sigmoid function.
28

## slide 29

The sigmoid (𝝈) function
The S-shaped curve is formally known as the sigmoid function. 3442548
Domain Range
Reflection/
Symmetry
Derivative
Inverse
29

## slide 30

Transforming the sigmoid (𝝈) function
We can shift and scale the sigmoid function just like any other function: 3442548
Bigger A → Horizontal shrink. Steeper!
Bigger B → Negative horizontal shift
30

## slide 31

Transforming the sigmoid (𝝈) function
We can shift and scale the sigmoid function just like any other function: 3442548
Looks like SLR!
Bigger 𝜽 → Horizontal shrink. Steeper!
( Desmos ) 1
Bigger 𝜽 → Negative horizontal shift.
31
0

## slide 32

"Simple logistic regression"
We've discovered the (simple) logistic regression model! It just fits a sigmoid to the data. 3442548
How do we identify the optimal 𝜃's? More shortly! 32

## slide 33

"Simple logistic regression"
Consider a logistic regression model with one feature and an intercept term ( Desmos ): 3442548
𝜽 and 𝜽 transform the default sigmoid function:
0 1
● 𝜽 controls the position of the curve along the horizontal axis.
0
● The magnitude of 𝜽 controls the steepness of the sigmoid.
1
● The sign of 𝜽 controls the orientation of the curve.
1
33

## slide 34

Logistic regression with two inputs
Just like OLS, we're not limited to one input: 3442548
34

## slide 35

3442548
2-minute stretch break!
Lecture 22, Data 100 Fall 2025
35

## slide 36

Logistic regression with p inputs
The logistic regression model for modeling P(Y=1|x): 3442548
To predict a probability:
● Compute a linear combination of the features:
● Apply the sigmoid function:
36

## slide 37

Computing estimated probability for a new data point
I fit a logistic regression model with no intercept using my training data, and estimate these 3442548
optimal parameters:
What is the the estimated probability of Y=1 for a single observation where x = 15 and x = 1?
0 1
37

## slide 38

H
o
w
to D
o
c n
h o
a
n t
g 3442548 e
e d
it
th
e
d
e
s
ig
n
What is the the estimated
probability of Y1 if x_0 = 15
and x_1  1?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 39

Computing estimated probability for a new data point
I fit a logistic regression model with no intercept using my training data, and estimate 3442548
the optimal parameters:
What is the the estimated probability of Y=1 if x =15 and x = 1?
0 1
Because the response is more likely to
be 1 than 0, we might predict
(More on this decision in a bit!)
39

## slide 40

Formalizing the Logistic Regression Model
The main takeaways of this section: 3442548
● Model the probability P(Y = 1 | x) using a sigmoid transformation of a linear model.
Estimated probability that the Sigmoid function 𝜎( )
response is 1, given the features x at the value
The logistic regression model is often written as follows:
Looks like linear
regression. Now
wrapped with 𝞼( )!
Two Qs: (1) How do we interpret the 𝜽's? (2) How do we estimate the 𝜽's?
40

## slide 41

3442548
• Regression vs. Classification
• The Logistic Regression Model
• Log odds and linearity
• Cross-Entropy Loss
Log odds and
linearity
Lecture 22, Data 100 Fall 2025
41

## slide 42

Interpreting logistic regression coefficients
3442548
Unlike SLR, the change in the predicted outcome is not the same for every fixed increase in x.
To make interpretation a little easier, we can isolate the linear combination 𝜽 + 𝜽 x.
0 1
42

## slide 43

Algebra time: Isolate the linear combination 𝜽 + 𝜽 x
0 1
3442548
43

## slide 44

Algebra time: Isolate the linear combination 𝜽 + 𝜽 x
0 1
3442548
44

## slide 45

Interpreting coefficients just like SLR, but with a new outcome
3442548
"For every one unit increase in x, goes up by 𝜽 ."
1
Is this an interpretable expression?
45

## slide 46

Odds and probability
3442548
Does have a meaningful interpretation?
Suppose someone says "Cal has 10 to 1 odds of winning the game."
10:1 odds means that P(Cal wins) = 10 * P(Cal loses).
is the odds of the outcome Y=1 for a particular value of x.
46
This slide assumes Cal either wins or loses. No ties.

## slide 47

Interpreting logistic regression coefficients as log odds
3442548
"For every one unit increase in x, goes up by 𝜽 ."
1
"For every one unit increase in x, log(Odds(Y=1|x)) goes up by 𝜽 ."
1
Come to office hours if you want to learn more out-of-scope tricks for interpreting logistic regression coefficients!
47

## slide 48

There is linearity in the logistic regression model!
Probability is a nonlinear function 3442548
Log odds are a linear function of
of the features.
the features.
Probability is not linear in 𝜽.
Log odds are linear in 𝜽.
P(Y=1|x) = 𝝈(𝜽 + 𝜽 x)
log(Odds(Y=1|x)) = 𝜽 + 𝜽 x
0 1
0 1
Two ways of showing exactly the same logistic regression model!
48

## slide 49

Applying a Decision Rule
Logistic regression estimates the probability that a datapoint belongs to Class 1. 3442548
The model itself does not classify (i.e, choose whether a prediction is Class 0 or Class 1).
A decision rule tells us how to convert model outputs into classifications. It's our decision.
49

## slide 50

Thresholds
We often make decision rules by specifying a threshold , . If the predicted probability is 3442548
greater than or equal to , predict Class 1. Otherwise, predict Class 0.
The threshold T is often 0.5, but not always. We’ll discuss using next lecture.
50

## slide 51

Converting probabilities to predicted class
Suppose you have a fitted logistic regression model with the following form: 3442548
P(Y=1|x) = 𝝈(1 + 2x + 3x )
1 2
You decide to classify all new data points with P(Y=1|x) ≥ 0.5 as Class 1, and all points with
P(Y=1|x) < 0.5 as Class 0.
In other words, 0.5 is our chosen probability threshold for classification.
We emphasize this threshold is a choice. 0.5 is not necessarily the best option! 51

## slide 52

H
o
w
to D
o
c n
h o
a
n t
g 3442548 e
e d
it
th
e
d
e
s
ig
n
What are the log odds
corresponding to a
probability of 0.5?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 53

Probability of 0.5 implies a log odds of 0
Recall: 3442548
log(Odds(Y=1|x)) =
With P(Y=1|x) = 0.5, this becomes:
log(Odds(Y=1|x)) =
53

## slide 54

Linearity and logistic regression
P(Y=1|x) = 𝝈(1 + 2x + 3x )
3442548
1 2
Equivalent way to write our model: log (Odds(Y=1|x)) = 1 + 2x + 3x
1 2
You decide to classify all new data points with P(Y=1|x) ≥ 0.5 as Class 1, and all points with
P(Y=1|x) < 0.5 as Class 0.
This is the same as labeling all points with log (Odds(Y=1|x)) ≥ 0 as Class 1, and all
points with log (Odds(Y=1|x)) < 0 as Class 0.
log (Odds(Y=1|x)) = 0 = 1 + 2x + 3x is a linear decision boundary for classification.
1 2
54

## slide 55

Logistic regression provides a linear decision boundary
x
3442548
2 New data above the decision
𝜽 , 𝜽 , and 𝜽 from logistic regression model
0 1 2
boundary is classified as Class 1.
log (Odds(Y=1|x)) ≥ 0
Pr(Y=1|x) ≥ 0.5
0 = 1 + 2x + 3x
1 2
Log odds threshold for
classification.
x
log (Odds(Y=1|x)) = 0
1
Pr(Y=1|x) = 0.5
Decision boundary
New data below the decision
shifts based on
boundary is classified as Class 0.
chosen classification
log (Odds(Y=1|x)) < 0
threshold.
Pr(Y=1|x) < 0.5
55

## slide 56

3442548
• Regression vs. Classification
• The Logistic Regression Model
• Log odds and linearity
• Cross-Entropy Loss
Cross-Entropy
Loss
Lecture 22, Data 100 Fall 2025
56

## slide 57

The Modeling Process
Regression ( ) Classification ( )
3442548
✅
Linear Regression Logistic Regression
1. Choose a model
2. Choose a loss
Squared Loss or
??
function
Absolute Loss
Regularization Regularization
3. Fit the model
Sklearn/Gradient descent Sklearn/Gradient descent
4. Evaluate model ??
R2, Residuals, etc.
performance (next time)
57

## slide 58

The Modeling Process
Regression ( ) Classification ( )
3442548
✅
Linear Regression Logistic Regression
1. Choose a model
2. Choose a loss
Squared Loss or
Can squared (L2) loss still work?
function
Absolute Loss
Regularization Regularization
3. Fit the model
Sklearn/Gradient descent Sklearn/Gradient descent
4. Evaluate model ??
R2, Residuals, etc.
performance (next time)
58

## slide 59

Toy Dataset: L2 Loss and computing optimal θ
Logistic Regression model:
3442548
Assume no intercept.
So x and θ are scalars.
Mean Squared Error:
Demo
The MSE loss surface ⚠
for logistic regression
has many issues!
59

## slide 60

Pitfalls of Squared Loss
1. Non-convex . Gets stuck in local minima. 3442548
Secant line crosses function, so
R''(θ) is not greater than 0 for all θ.
Demo
60

## slide 61

Pitfalls of Squared Loss
1. Non-convex . Gets stuck in local minima. 3442548
Secant line crosses function, so
R''(θ) is not greater than 0 for all θ.
Gradient Descent: Different initial
guesses will yield different
optimal estimates.
from scipy.optimize import minimize
minimize(mse_loss_toy_nobias, x0 = 0 )[ "x" ][ 0 ]
Demo
0.5446601825581691
minimize(mse_loss_toy_nobias, x0 = -5 )[ "x" ][ 0 ]
-10.343653061026611
61

## slide 62

Pitfalls of Squared Loss
1. Non-convex . Gets stuck in local minima. 3442548
Secant line crosses function, so
R''(θ) is not greater than 0 for all θ.
Gradient Descent: Different initial
guesses will yield different
optimal estimates.
Demo
62

## slide 63

H
o
w
to D
o
c n
h o
a
n t
g 3442548 e
e d
it
th
e
A logistic regression model outputs the d
e
s
ig
n
estimated probability of belonging to
Class 1.
What is the largest possible L2 loss for a
single data point if we use logistic
regression?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 64

For binary classification, L2 Loss is capped at 1
A logistic regression model outputs the estimated probability of belonging to Class 1. 3442548
What is the largest possible L2 loss for a single data point if we use logistic regression?
Solution:
Best case scenario:
- Estimate matches outcome. L2 loss = (0-0)2 = (1-1)2 = 0. Perfect prediction!
Worst case scenarios:
- Estimated probability = 0, Actual outcome = 1. L2 loss = (0-1)2 = 1
- Estimated probability = 1, Actual outcome = 0. L2 loss = (1-0)2 = 1
So, largest possible L2 loss is 1. Not a very big penalty for a big error!
64

## slide 65

Pitfalls of Squared Loss
1. Non-convex. Gets stuck in local minima. 3442548
2. Bounded . Not a good measure of model error.
● We’d like loss functions to penalize “off” predictions.
● MSE never gets very large, because both response and
estimated probability are bounded by 1.
If true y=1 but predicted
probability = 0:
Demo
65

## slide 66

Choosing a Different Loss Function
Regression ( ) Classification ( )
3442548
✅
Linear Regression Logistic Regression
1. Choose a model
2. Choose a loss
Squared Loss or
Cross-Entropy Loss
function
Absolute Loss
Regularization Regularization
3. Fit the model
Sklearn/Gradient descent Sklearn/Gradient descent
4. Evaluate model ??
R2, Residuals, etc.
performance (next time)
66

## slide 67

Loss in Classification
y
Let be a binary label {0, 1}, and p be the model’s estimated probability of Class 1.
3442548
In a classification task, how do we want our loss function to behave?
y .
● When the true is 1, we should incur high loss when the model estimates low p
y .
● When the true is 0, we should incur high loss when the model estimates high p
y.
In other words, the behavior of our loss function depends on the value of the true class,
We want a loss
function where this
is a lot larger than 1!
67

## slide 68

Cross-Entropy Loss
y
Let be a binary label {0, 1}, and p be the model’s estimated probability of Class 1.
3442548
The cross-entropy (CE) loss is defined as:
For y = 1,
● p → 0: ∞ loss
● p → 1: zero loss
For y = 0,
● p → 0: zero loss
● p → 1: ∞ loss
There are other classification loss functions .
68

## slide 69

Cross-Entropy Loss: Two Loss Functions In One!
3442548
The Cross-Entropy (CE) loss function is often written more compactly as the
product of the label and the log probability, summed over both classes.
for y = 1 , only this for y = 0 , only this
term stays term stays
69

## slide 70

Empirical Risk: Average Cross-Entropy Loss
For a single datapoint, the 3442548
CE loss =
cross-entropy (CE) loss is convex.
What about average CE loss, i.e., empirical risk?
p =
Empirical risk over a sample of size n, for logistic regression:
Estimated P(Y=1|x) from
logistic regression
Optimization problem: Find the estimated that minimizes R(θ):
70
Can we add L1 or L2 regularization! Absolutely!

## slide 71

Convexity Proof By Picture
3442548
Squared Loss Surface
Cross-Entropy Loss Surface
A straight line crosses the curve Convex!
Non-convex 71

## slide 72

3442548
LECTURE 22
Logistic Regression I
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
72

## slide 73

3442548
It may have seemed like we just pulled
cross-entropy loss out of thin air.
Bonus Material:
CE loss is justified by a probability analysis
Maximum
technique called maximum likelihood
estimation. Read on if you would like to
Likelihood
learn more.
Estimation
Recorded walkthrough: link .
Lecture 22, Data 100 Fall 2025
73

## slide 74

The No-Input Binary Classifier
Suppose you observed some outcomes of a coin (1 = Heads, 0 = Tails): 3442548
Training data has only
{0, 0, 1, 1, 1, 1, 0, 0, 0, 0}
responses (no features )
For the next flip, do you predict heads or tails?
74

## slide 75

The No-Input Binary Classifier
Suppose you observed some outcomes of a coin (1 = Heads, 0 = Tails): 3442548
Training data has only
{0, 0, 1, 1, 1, 1, 0, 0, 0, 0}
responses (no features )
For the next flip, do you predict heads or tails?
A reasonable model is to assume all flips are IID (i.e., same coin; same prob. of heads θ).
1. Of the below, which is the best theta θ? Why?
A. 0.8 B. 0.5 C. 0.4
D. 0.2 E. Something else
Parameter θ: Prediction:
Probability that 1 or 0
flip == 1 (Heads)
2. For the next flip, would you predict 1 or 0?
🤔
75

## slide 76

The No-Input Binary Classifier
Suppose you observed some outcomes of a coin (1 = Heads, 0 = Tails): 3442548
Training data has only
{0, 0, 1, 1, 1, 1, 0, 0, 0, 0}
responses (no features )
For the next flip, do you predict heads or tails?
A reasonable model is to assume all flips are IID (i.e., same coin; same prob. of heads θ).
1. Of the below, which is the best theta θ? Why?
A. 0.8 B. 0.5 C. 0.4
D. 0.2 E. Something else
Parameter θ: Prediction:
Probability that 1 or 0
flip == 1 (Heads)
76

## slide 77

The No-Input Binary Classifier
Suppose you observed some outcomes of a coin (1 = Heads, 0 = Tails): 3442548
Training data has only
{0, 0, 1, 1, 1, 1, 0, 0, 0, 0}
responses (no features )
For the next flip, do you predict heads or tails?
A reasonable model is to assume all flips are IID (i.e., same coin; same prob. of heads θ).
1. Of the below, which is the best theta θ? Why?
A. 0.8 B. 0.5 C. 0.4
D. 0.2 E. Something else
Parameter θ: Prediction:
Probability that 1 or 0
flip == 1 (Heads) 0.4 is the most “intuitive” for two reasons:
1. Frequency of heads in our data.
2. Maximizes the likelihood of our data.
77

## slide 78

The No-Input Binary Classifier
Suppose you observed some outcomes of a coin (1 = Heads, 0 = Tails): 3442548
Training data has only
{0, 0, 1, 1, 1, 1, 0, 0, 0, 0}
responses (no features )
For the next flip, do you predict heads or tails?
A reasonable model is to assume all flips are IID (i.e., same coin; same prob. of heads θ).
1. Of the below, which is the best theta θ? Why?
A. 0.8 B. 0.5 C. 0.4
D. 0.2 E. Something else
Parameter θ: Prediction:
Probability that 1 or 0
flip == 1 (Heads)
2. For the next flip, would you predict 1 or 0?
The most frequent outcome in the sample which is tails.
78

## slide 79

Likelihood of Data; Definition of Probability
Y 3442548
A Bernoulli random variable with parameter p has distribution:
Given that all flips are IID from the same coin
(probability of heads = p), the likelihood of our
data is proportional to the probability of observing the datapoints.
Training data: [0, 0, 1, 1, 1, 1, 0, 0, 0, 0]
Data likelihood: .
79

## slide 80

Likelihood of Data
Y 3442548
A Bernoulli random variable with parameter p has distribution:
Given that all flips are IID from the same coin
(probability of heads = p), the likelihood of our
data is proportional to the probability of observing the datapoints.
Training data: [0, 0, 1, 1, 1, 1, 0, 0, 0, 0]
Data likelihood: .
An example of a bad estimate is parameter An example of a bad estimate is parameter
since the likelihood of observing the training since the likelihood of observing the training
data is going to be : data is going to be :
80

## slide 81

Generalization of the Coin Demo
For training data: {0, 0, 1, 1, 1, 1, 0, 0, 0, 0} 3442548
0.4 is the most “intuitive” θ for two reasons:
1. Frequency of heads in our data Parameter θ: Prediction:
2. Maximizes the likelihood of our data: Probability that 1 or 0
IID flip == 1 (Heads)
How can we generalize this notion of
likelihood to any random binary sample?
data (1’s and 0’s) likelihood
81

## slide 82

A Compact Representation of the Bernoulli Probability Distribution
How can we generalize this notion of 3442548
likelihood to any random binary sample?
data (1’s and 0’s) likelihood
Y p
Let be Bernoulli( ). The probability
distribution can be written compactly:
For P(Y = 1 ), only For P(Y = 0 ), only
this term stays this term stays
(long, non-compact form):
82

## slide 83

Generalized Likelihood of Binary Data
How can we generalize this notion of 3442548
likelihood to any random binary sample?
data (1’s and 0’s) likelihood
Y p
Let be Bernoulli( ). The probability
distribution can be written compactly:
For P(Y = 1), only For P(Y = 0), only
this term stays this term stays
If binary data are IID with same probability p,
then the likelihood of the data is:
Ex: {0, 0, 1, 1, 1, 1, 0, 0, 0, 0} →
83

## slide 84

Generalized Likelihood of Binary Data
How can we generalize this notion of 3442548
likelihood to any random binary sample?
data (1’s and 0’s) likelihood
Y p
Let be Bernoulli( ). The probability
distribution can be written compactly:
For P(Y = 1), only For P(Y = 0), only
this term stays this term stays
If binary data are IID with same probability p,
then the likelihood of the data is:
If data are independent with different
p
probability , then the likelihood of the data is:
i
(spoiler: for logistic
regression, ) 84

## slide 85

Maximum Likelihood Estimation (MLE)
Our maximum likelihood estimation problem:
3442548
Y p
● For i = 1, 2, …, n, let be independent Bernoulli( ). Observe data .
i i
● We’d like to estimate .
Find that maximize
85

## slide 86

Maximum Likelihood Estimation (MLE)
Our maximum likelihood estimation problem:
3442548
Y p
● For i = 1, 2, …, n, let be independent Bernoulli( ). Observe data .
i i
● We’d like to estimate .
Find that maximize
Equivalent, simplifying optimization problems (since we need to take the first derivative):
maximize (log is an increasing function. If a > b, then log(a) > log(b).)
86

## slide 87

Maximum Likelihood Estimation (MLE)
Our maximum likelihood estimation problem:
3442548
Y p
● For i = 1, 2, …, n, let be independent Bernoulli( ). Observe data .
i i
● We’d like to estimate .
Find that maximize
Equivalent, simplifying optimization problems (since we need to take the first derivative):
maximize (log is an increasing function. If a > b, then log(a) > log(b).)
minimize
87

## slide 88

Maximizing Likelihood == Minimizing Average Cross-Entropy
3442548
Minimizing cross-entropy loss is
maximize
equivalent to maximizing the
likelihood of the training data .
Log is increasing; ● We are choosing the model
max/min properties
parameters that are “most likely”,
given this data.
minimize Assumption: all data drawn
independently from the same logistic
regression model with parameter θ
For logistic regression,
● It turns out that many of the
let
model + loss combinations we’ve
seen can be motivated using MLE
minimize
(OLS, Ridge Regression, etc.)
● You will study MLE further in
probability and ML classes. But
now you know it exists.
Cross-Entropy Loss!!
88

## slide 89

We Did it!
Regression ( ) Classification ( )
3442548
✅
Linear Regression Logistic Regression
1. Choose a model
✅
Average Cross-Entropy Loss
2. Choose a loss
Squared Loss or
function
Absolute Loss
Regularization Regularization
3. Fit the model
Sklearn/Gradient descent Sklearn/Gradient descent
4. Evaluate model ??
R2, Residuals, etc.
performance (next time)
89
