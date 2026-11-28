# [D100 F25] Lec 18 - Estimators, Bias, and Variance

- Source: `data/raw/data100/slides/[D100 F25] Lec 18 - Estimators, Bias, and Variance.pdf`
- SHA-256: `BF4702D1E5A8016D1326274D7E640ADDC5427D009D37AF68EB5AE9F3C2814811`
- Pages: 66

## slide 1

2206449
Join at slido.com
#2206449
Click Present with Slido or install our Chrome extension to display joining
ⓘ
instructions for participants while presenting.

## slide 2

2206449
LECTURE 18
Estimators, Bias, and Variance
Exploring the different sources of error in the predictions that our models make.
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
2

## slide 3

Announcements
Project A2 due tomorrow.
2206449
Midterm 1 regrade requests are due Friday 10/31 @ midnight
Tutoring sections are almost full! Sign up ASAP if you want a seat.
New: 20-min grad school chats w/ TA Van (Stats PhD at Cal): Sign up here
3

## slide 4

Variance of 2X vs X + X
1 1 2
2206449
2
Distribution of 2X Distribution of X +X
1 1 2
Mass is more spread out for 2X → Larger variance!
1
4

## slide 5

Properties of Variance [1/2]
Recall definition of variance: 2206449
Properties:
a and b are constants
1. Variance is non-linear :
Shifting (b) doesn’t change variance, scaling (a) does.
Intuition in skipped slide.
5

## slide 6

Properties of Variance [1/2]
Recall definition of variance: 2206449
Properties:
a and b are constants
1. Variance is non-linear :
Shifting (b) doesn’t change variance, scaling (a) does.
Intuition for a: Think of unit conversions.
X is an RV for height in meters.
Y is the same as X, but in centimeters. So, Y=100X.
Suppose SD(X) = 1.
Then, SD(Y) = 100.
100 SD(X) = SD(Y) = SD(100X)
Var(Y) = [ 100 SD(X) ]2 = 1002 SD(X)2 = 1002 Var(X)
Intuition for b: If I add a constant to each element of a list, the elements remain spread out the
same amount. So, SD and variance are unaffected by adding a constant. 6

## slide 7

Identically Distributed vs. i.i.d.
Suppose that we have two random variables X and Y.
2206449
X and Y are identically distributed if the distribution of X is the same as the distribution of Y .
X and Y are independent and identically distributed (i.i.d.) if:
● X and Y have the same distribution, and
● Knowing the outcome of X does not influence your belief
of the outcome of Y, and vice versa (“X and Y are independent.”)
In Data 100, we will always tell you when RVs are i.i.d.
i.i.d. RVs
7

## slide 8

Properties of Variance [2/2]
Recall definition of variance:
2206449
Properties:
1. Variance is non-linear:
2. Variance of sums of RVs is affected by the independence of the RVs:
Formula intuition in skipped slides.
Covariance of X and Y. "Unscaled" correlation.
"How much do X and Y tend to move in the same direction?"
Cov(X,Y)=0 if X and Y are independent 8

## slide 9

Covariance and Correlation: The Basics
Covariance is the expected product of deviations from expectation.
2206449
.
Think of covariance as unstandardized correlation (i.e., correlation on a raw scale, not [-1,1])
X in standard units
If r=0 for X and Y, then Cov(X,Y) = 0.
If knowing X tells you nothing about Y, then X and Y are independent, and Cov(X,Y) = 0.
We want you to conceptually understand covariance. Don't worry about computing it by hand.
9
r=0 does not guarantee independence.

## slide 10

Properties of Variance [2/2]
Recall definition of variance:
2206449
Properties:
1. Variance is non-linear:
2. Variance of sums of RVs is affected by the independence of the RVs:
Intuition: Suppose I have two similar investments X and Y that are positively correlated: If X is
successful, Y is very likely successful, and vice-versa. X+Y will likely be really big or really small →
Correlation makes the summed outcome more likely extreme. This "extremeness" is covariance.
Covariance can be negative, just like correlation. Imagine the opposite scenario: If one investment is
successful, the other one is likely unsuccessful, and vice versa. In this case, X+Y will often be close
to 0, since the investments often cancel each other out. This pull towards 0 is represented by a
negative covariance term.
10

## slide 11

Variance of 2X vs X + X
1 1 2
Let X and X be numbers on two independent dice rolls.
2206449
1 2
2
Var(2X ) =
1
Var(X +X ) =
1 2
11

## slide 12

Variance of 2X vs X + X
1 1 2
Let X and X be numbers on two independent dice rolls.
2206449
1 2
2
Var(2X ) = 22Var(X ) = 4Var(X )
1 1 1
0
Var(X +X ) = Var(X ) + Var(X ) + 2Cov(X , X ) = 2Var(X )
1 2 1 2 1 2 1
X , X independent
1 2
Alternate Solution:
Var(X + X ) = Var(X ) + Var(X ) + 2Cov(X ,X ) = 4Var(X ).
1 1 1 1 1 1 1
Note that Cov(X,X) = E[(X - 𝜇)(X - 𝜇)] = E[(X - 𝜇)2] = Var(X)
12
Var(X )=Var(X )=35/12. See appendix.
1 2

## slide 13

Distributions of Sums
Let X and X be numbers on rolls of two dice.
2206449
1 2
● X , X are i.i.d., so X , X have the same distribution.
1 2 1 2
● But 2X and X + X have different distributions!
1 1 2
Let’s show this through simulation.
Demo
13

## slide 14

Variance of 2X vs X + X
1 1 2
2206449
How does this dice example relate to investments?
Often, you're advised to diversify investments to reduce risk. Don't put all $ in one investment.
In other words, don't gamble everything on the first dice roll. Spread your $ over the rolls.
Diversification reduces the variance of your portfolio of investments.
This is related to why we pay for insurance. We pay premiums (i.e., reduce our expected value)
in exchange for help in a catastrophe (i.e., greatly reduced variance). "Spread the risk"
14

## slide 15

[Summary] Expectation and Variance for Linear Functions of Random Variables
Let X be
2206449
a random variable with
distribution P(X = x).
(definition)
(easier computation)
Let a and b be
scalar values.
Let Y be
another random variable.
Zero if X, Y independent.
15

## slide 16

Why Probability?
2206449
?
Question & Data
Problem Acquisition
Formulation
Prediction and Exploratory
Inference Data Analysis
Reports, Decisions,
and Solutions
(today)
Model Selection Basics: Probability I: Probability II:
Cross Validation Random Variables Bias and Variance
Regularization Estimators Inference/Multicollinearity
16

## slide 17

Today's lecture is conceptually challenging!
2206449
Notation of Parameter
Estimation
Be kind to yourself 💙
17

## slide 18

Last time: Coins!
P(Heads) = 0.5
2206449
P(Tails) = 0.5
Let X be a random variable (r.v.) representing the ith outcome of a series of coin flips.
i
If heads, X = 1. If tails, X = 0
i i
P(X =1) = P(X =0) = 0.5
i i
X ~ Bernoulli(p=0.5), where the X 's are independent and identically distributed (i.i.d.)
i i
If an r.v. X follows a Bernoulli distribution, P(X=1) = p and P(X=0) = 1-p
18

## slide 19

New terminology: Data-generating Process (DGP)
Data-generating process (DGP): 2206449
X = 1 E(X ) [Expected value]:
1 i
What is the long run
average of the X 's ?
i
E(X ) = p = 0.5
X = 0
i
2
Var(X ) [Variance]:
i
How spread out are the
X 's around their average?
i
. . .
X = 0
Var(X ) = p(1-p) = 0.25
3
i
X = 1
∞
19

## slide 20

An equivalent way to think about the coin flip DGP
Randomly sampling with replacement from a warehouse with an infinite
2206449
number of random coin flip outcomes (i.e., a population of coin flips):
X = 1 E(X ) [Expected value]:
1 i
What is the average
value of the X 's ?
i
E(X ) = p = 0.5
X = 0
i
2
Var(X ) [Variance]:
i
How spread out are the
X 's around their average?
i
. . .
X = 0
Var(X ) = p(1-p) = 0.25
3
i
X = 1
∞
20

## slide 21

The structure of the population is usually unknown
Randomly sampling with replacement from a warehouse with all 32,000
2206449
heights of Berkeley undergrads on slips of paper (a population of heights):
X = 69 in
1 E(X ) [Expected value]:
i
What is the average
value of the X 's ?
i
X = 71 in
We don't know!
2
Var(X ) [Variance]:
i
How spread out are the
X 's around their average?
i
. . .
X = 64 in
3 We don't know!
X = 60 in
∞
21

## slide 22

Possible population distribution of heights
Some possible distributions of the 32,000 heights of Berkeley undergrads:
2206449
We do not know the true distribution of heights. But, we may want to estimate its properties.
For example, we might want to estimate the true average height of Berkeley undergrads.
[ Perhaps we are designing doors in a new building. ]
A method we know: Randomly sample 100 undergrads and calculate the sample mean.
22

## slide 23

A familiar approach: Estimate the true mean with a sample mean
Warehouse with all 32,000 heights of Berkeley
2206449
undergrads on slips of paper (a population):
i.i.d. random sample of 100 heights:
X , X , . . . X
1 2 100
Sample mean is 68.1 inches.
= 68.1 inches
Our "best guess" for the population
mean is 68.1 inches.
Harder Q: How do we know if 68.1
inches is a "good" estimate?
Today, we address this question!
Possible distributions of the raw data 23

## slide 24

Thinking about a sample we could have observed
Warehouse with all 32,000 heights of Berkeley
Our universe (Observed sample):
2206449
undergrads on slips of paper (a population):
i.i.d. random sample of 100 heights:
X , X , . . . X
1 2 100
Sample mean is 68.1 inches.
= 68.1 inches
A parallel universe (An unobserved sample):
i.i.d. random sample of 100 heights:
X , X , . . . X
1 2 100
Sample mean is 69.2 inches.
= 69.2 inches
Possible distributions of the raw data 24

## slide 25

There are many possible samples we could have observed!
Warehouse with all 32,000 heights of Berkeley
There are (effectively) infinite possible 2206449
undergrads on slips of paper (a population):
samples of size 100 we could have drawn!
But, we observe just one sample.
= 68.1 inches
This is also a
= 69.2 inches
distribution!
= 67.9 inches
= 68.5 inches
Possible distributions of the raw data 25

## slide 26

The CLT is a story of repeated sampling (i.e., parallel universes)
Warehouse with all 32,000 heights of Berkeley
2206449
Central Limit Theorem (CLT) ( Data 8 )
undergrads on slips of paper (a population):
for multiple samples of size 100
For i.i.d. samples of X 's of size n (X , . . .,X ),
i 1 n
Where n is "big enough",
the distribution of , the sample mean of X 's ,
i
is roughly normal. .
Possible distributions of the raw data 26

## slide 27

The same CLT story, but represented as a DGP
Data-generating process (DGP): 2206449
Central Limit Theorem (CLT) ( Data 8 )
for multiple samples of size 100
For i.i.d. samples of X 's of size n (X , . . .,X ),
i 1 n
Where n is "big enough",
and X ~ Unknown, where E(X )=𝜇 and SD(X )=𝜎 ,
i i i
the distribution of , the sample mean of X 's ,
i
is roughly normal.
Possible distributions of the raw data 27

## slide 28

The same CLT story, but represented as a DGP
Data-generating process (DGP): 2206449
Central Limit Theorem (CLT) ( Data 8 )
𝜇
for multiple samples of size 100
For i.i.d. samples of X 's of size n (X , . . .,X ),
i 1 n
Where n is "big enough",
and X ~ Unknown, where E(X )=𝜇 and SD(X )=𝜎 ,
i i i
the distribution of , the sample mean of X 's ,
i
is roughly normal with mean 𝜇 and SD .
Possible distributions of the raw data 28

## slide 29

H
o
w
to D
o
c n
h o
a
n t
g e 2206449
e d
it
th
e
d
e
s
ig
n
Which of the following is true about a
data-generating process DGP?
Select all that apply.
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 30

DGP Slido
Which of the following is true about a data-generating process (DGP)? Select all that apply.
2206449
✅ A DGP is a model for how data are randomly drawn from a true distribution or population.
✅ We typically do not observe the true structure of a DGP.
✅ We typically use an observed sample of data to estimate properties of a DGP.
❌ After our analysis is complete, we often confirm whether estimated DGP properties are
equal to the true DGP properties.
We rarely observe the DGP! Our analysis often assumes the data is generated with a certain
structure, and we estimate components of that assumed structure.
Like before, "All models are wrong, but some are useful."
30

## slide 31

Central Limit Theorem ( Data 8 + today's terminology)
Sample mean of X
For an i.i.d. sample of X 's of size n,
2206449
i
Where n is "big enough",
and X ~ Unknown, where E(X )=𝜇 and SD(X )=𝜎 ,
i i i
the distribution of , the sample mean of X 's ,
i
is roughly normal with mean 𝜇 and SD .
Proof out of scope
(Let's prove it!)
31

## slide 32

Central Limit Theorem ( Data 8 + today's terminology)
Sample mean of X
For an i.i.d. sample of X 's of size n,
2206449
i
Where n is "big enough",
and X ~ Unknown, where E(X )=𝜇 and SD(X )=𝜎 ,
i i i
the distribution of , the sample mean of X 's ,
i
is roughly normal with mean 𝜇 and SD .
(Let's prove it!)
Variance/Standard Deviation:
Expectation:
32

## slide 33

Central Limit Theorem ( Data 8 + today's terminology)
Sample mean of X
For an i.i.d. sample of X 's of size n,
2206449
i
Where n is "big enough",
and X ~ Unknown, where E(X )=𝜇 and SD(X )=𝜎 ,
i i i
the distribution of , the sample mean of X 's ,
i
is roughly normal with mean 𝜇 and SD .
((LLeett''ss pprroovvee iitt!!))
Variance/Standard Deviation:
Expectation:
→ Cov(X X ) = 0
i.i.d. i, j
33

## slide 34

The Central Limit Theorem (CLT) in Data 100
Data-generating process (DGP): 2206449
Central Limit Theorem (CLT) ( Data 8 )
𝜇
for multiple samples of size 100
Understanding the "parallel universe" setup of
the CLT is critical to the rest of this lecture.
Next lecture, we'll learn how to construct parallel
universes. Today, take them for granted 🙂.
Possible distributions of the raw data 34

## slide 35

2206449
2-minute stretch break!
Lecture 18, Data 100 Fall 2025
35

## slide 36

Properties of the estimator
Data-generating process (DGP): 2206449
There are infinite possible samples of size n we could
have drawn! But, we observe just one sample.
What is the behavior of
across parallel sampling
universes?
Bias of : On average, how close are the 's to 𝜇?
Variance of : How spread out are the 's from each other?
MSE of : What's the expected squared difference between and 𝜇?
36

## slide 37

Generalizing our setup to 𝜽 , an arbitrary property of the DGP
Data-generating process (DGP): is an estimator of 𝜽 calculated with a 2206449
sample of X 's of size n. For example,
i
is an estimator of 𝜇.
𝜽 is a property of the unknown distribution.
[ 𝜇, 𝞼2, median are some example 𝜽's ]
What is the behavior
of across parallel
sampling universes?
Bias of : On average, how close are the 's to 𝜽?
Variance of : How spread out are the 's from each other?
MSE of : What's the expected squared difference between and 𝜽?
37

## slide 38

What is a good estimator?
2206449
Archery Analogy:
● Center of the target is the true
Population parameter
● Each arrow corresponds to a separate
True parameter
parameter estimate obtained from
DGP property
a different random sample. Estimand
For UC Berkeley heights: Estimate
with data
● Center of the target is 𝜇, the true
average height of Berkeley undergrads Sample statistic
Estimator
● Each arrow corresponds to a sample
mean computed from a different
random sample.
38

## slide 39

What is a good estimator?
To evaluate the quality of an estimator , we can think about its behavior 2206449
across parallel sampling universes:
If the bias of an estimator
is zero, then it is said to be an
On average, how close is the estimator to 𝜽, the true parameter?
unbiased estimator .
Population parameter
True parameter
DGP property
How variable is the estimator across different random samples?
Estimand
Estimate
What's the average squared difference between the estimator and 𝜽? with data
Sample statistic
Estimator
39

## slide 40

What is a good estimator?
Archery Analogy: 2206449
● Center of the target is the true
● Each arrow corresponds to a separate
parameter estimate obtained from
a different random sample.
A B
Slido: Which target demonstrates
C
D
high variance and low bias?
40

## slide 41

H
o
w
to D
o
c n
h o
a
n t
g e 2206449
e d
it
th
e
d
e
s
ig
n
Which target demonstrates
high variance and low bias?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 42

What is a good estimator?
Archery Analogy: 2206449
High Bias
● Center of the target is the true High Variance
● Each arrow corresponds to a separate
parameter estimate obtained from
a different random sample.
Low Bias
High Variance
On average, how close is the estimator to 𝜽?
How variable is the estimator across different
ecnairaV
random samples?
Low Bias High Bias
Low Variance Low Variance
Bias
42

## slide 43

Prediction model represented as a DGP
Data-generating process (DGP): Blue points: Random sample of (X ,Y )'s 2206449
i i
For a fixed set of features X ,
i
Y
f
Y
X
Prediction model: How well can we reconstruct
X
f with a sample of (X ,Y )'s?
i i
43

## slide 44

Estimated model parameters are random
Data-generating process (DGP): 2206449
The parameters of our fitted model depend on
For a fixed set of features X , our training data. If the data are random, the
i
fitted model is random, too!
f
Y
X
44

## slide 45

Evaluating the quality of a model across parallel universes
Data-generating process (DGP): Just like an estimator, we can evaluate a 2206449
model's quality by considering its behavior
For a fixed set of features X ,
across different training datasets (i.e., parallel
i
sampling universes):
Model bias: How close is our fitted model to f ,
on average?
Model variance: How much does our fitted
model vary across different random samples?
f
Model risk (MSE): What's the typical squared
Y
error between our model's predictions and the
actual outcomes?
X
45

## slide 46

A new data-generating process
Data-generating process (DGP): Black points are the f(X )'s
2206449
i
Black lines are the random ϵ 's
i
For a fixed set of features X , Blue points are what we observe.
i
f
f(x)
Goal of modeling: How well can we
reconstruct f with just the blue points?
46
The image above is a GIF. Be sure to view in slideshow mode!

## slide 47

A new data-generating process
X is 120 evenly spaced points from -1 to 5.
Data-generating process (DGP): 2206449
X is fixed/given/constant!
f(X) = 1 + X + X2 Var(ϵ) = 9
For a fixed set of features X ,
i We assume f is fixed but unknown to us.
f(x) + 𝝐
f(x)
The image above is a GIF. Be sure to view in slideshow mode! 47

## slide 48

Our model tries to reconstruct the underlying function, but it cannot address noise
Data-generating process (DGP): Suppose we fit the model (X) = 𝜽 + 𝜽 X + 𝜽 X2 . 2206449
0 1 2
On average, our model predicts the same as f.
For a fixed set of features X ,
Model is unbiased, but not perfect. Random noise!
i
f(x) + 𝝐
f(x)
The image above is a GIF. Be sure to view in slideshow mode! 48

## slide 49

If our model has low complexity, it will likely be biased and low variance
Data-generating process (DGP): This time, we fit the model (X) = 𝜽 + 𝜽 X . 2206449
0 1
Model is systematically incorrect, on average.
For a fixed set of features X ,
Model is biased! But, it looks similar across
i
datasets. So, model has low variance.
f(x) + 𝝐
f(x)
The image above is a GIF. Be sure to view in slideshow mode! 49

## slide 50

If our model has high complexity, it will likely have low bias and high variance
Data-generating process (DGP): We fit a 20th degree polynomial. 2206449
Model is correct on average. Unbiased!
For a fixed set of features X ,
But, big changes to across datasets. High variance!
i
f(x) + 𝝐
f(x)
The image above is a GIF. Be sure to view in slideshow mode! 50

## slide 51

H
o
w
to D
o
c n
h o
a
n t
g e 2206449
e d
it
th
e
d
e
s
ig
n
Suppose we fit an OLS model to data
randomly generated by the given DGP.
Which of the given OLS specifications
will have the lowest bias?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 52

Bias and variance with polynomials
Suppose Y = f(X ) + c , where c is an i.i.d. r.v. with E(c) = 0 and Var(c) = 1.
2206449
i i i i
As it turns out, f(x) = 1 + x
Suppose we fit an OLS model to data randomly generated by the DGP above. Which of the
following OLS specifications will have the lowest bias?
A. 𝜽 → Biased! Insufficient complexity to model f(x) = 1 + x.
0
B. 𝜽 +𝜽 X → Unbiased.
0 1
C. 𝜽 +𝜽 X+𝜽 X2 → Also unbiased! Averaging across random samples, estimates of 𝜽 are 0.
0 1 2 2
Is there any reason to prefer B over C, even if both specifications are unbiased?
52

## slide 53

H
o
w
to D
o
c n
h o
a
n t
g e 2206449
e d
it
th
e
d
e
s
ig
n
Suppose we fit an OLS model to data
randomly generated by the given DGP.
Which of the given OLS specifications
will have the lowest variance?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 54

Bias and variance with polynomials
Suppose Y = f(X ) + c , where c is an i.i.d. r.v. with E(c) = 0 and Var(c) = 1.
2206449
i i i i
As it turns out, f(x) = 1 + x
Suppose we fit an OLS model to data randomly generated by the DGP above. Which of the
following OLS specifications will have the lowest bias?
A. 𝜽 → Biased! Insufficient complexity to model f(x) = 1 + x.
0
B. 𝜽 +𝜽 X → Unbiased.
0 1
C. 𝜽 +𝜽 X+𝜽 X2 → Also unbiased! On average, 𝜽 will be 0.
0 1 2 2
Which of the following OLS specifications will have the lowest variance?
A. 𝜽 → Lowest variance. Least model complexity to vary from sample to sample.
0
B. 𝜽 +𝜽 X → Higher variance, but the ideal model since unbiased!
0 1
C. 𝜽 +𝜽 X+𝜽 X2 → Even higher variance.
0 1 2
54

## slide 55

Evaluating the quality of a model across parallel universes
Data-generating process (DGP): 2206449
For a fixed/given/constant set of features X:
For a fixed set of features X ,
i
Model bias: How close is our fitted model to f ,
on average?
Model variance: How much does the fitted
model's prediction vary across samples?
f
Y
Model risk (MSE): What's the average squared
error between our model's prediction and the
actual outcome, across samples?
X
55

## slide 56

Prediction model setup and notation
Goal: What is the model risk for a single observation ? is given, so it is not random. 2206449
1a. The true DGP (i.e., population model) has the form
1b. We assume the function f is fixed but unknown. In other words, f is not random.
1c. ϵ is random noise generated i.i.d. from a distribution with mean 0 and variance 𝞼2.
1d. Y is the observed outcome. Y depends on ϵ, so Y is random.
2a. We have a random sample of training data.
2b. We fit our own model to this random training data. So, is random, too.
2c. We get a prediction by plugging X into . In other words, . So, Ŷ is random.
3. To calculate model risk, we compute .
56

## slide 57

Decomposition of model risk for a single observation
f and are fixed. 2206449
Probability rules:
if X and Y are independent!
57

## slide 58

Decomposition of model risk for a single observation
f and are fixed. 2206449
Probability rules:
if X and Y are independent!
58

## slide 59

Decomposition of model risk for a single observation
f and are fixed. 2206449
Probability rules:
if X and Y are independent!
59

## slide 60

Decomposition of model risk for a single observation
f and are fixed. 2206449
Probability rules:
if X and Y are independent!
60

## slide 61

Decomposition of model risk for a single observation
f and are fixed. 2206449
Probability rules:
if X and Y are independent!
61

## slide 62

Decomposition of model risk for a single observation
f and are fixed. 2206449
Probability rules:
if X and Y are independent!
62

## slide 63

The Grand Finale: Bias-Variance Decomposition
2206449
Model Risk = Irreducible error + Model Variance + (Model Bias)2
Interpretation:
● Irreducible error / observational variance / noise cannot be addressed by modeling.
● Bias-Variance Tradeoff :
○ To decrease model bias, we increase model complexity. As a result, the model will
have higher model variance .
○ To decrease model variance, we reduce model complexity . The model may underfit
the sample data and may have higher model bias .
63

## slide 64

The Bias-Variance Tradeoff has been with us all along!
2206449
64

## slide 65

Practical tips for addressing bias, variance, and irreducible error
2206449
High variance corresponds to overfitting.
● Your model may be too complex.
● You can reduce the # of parameters, or regularize.
High bias corresponds to underfitting.
● Your model may be too simple to capture complexities in the data.
● You may have over-regularized → Regularization biases us towards a constant model in
exchange for reduced variance!
Irreducible error
● For a fixed dataset, nothing you can do. That's why it's irreducible.
65

## slide 66

2206449
LECTURE 18
Estimators, Bias, and Variance
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
66
