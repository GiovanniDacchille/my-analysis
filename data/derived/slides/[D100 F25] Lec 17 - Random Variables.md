# [D100 F25] Lec 17 - Random Variables

- Source: `data/raw/data100/slides/[D100 F25] Lec 17 - Random Variables.pdf`
- SHA-256: `52602A81B9312F5D260532E95F585CCB47C5A04A87D83B1846BDD38E152F0CA6`
- Pages: 106

## slide 1

4130068
Join at slido.com
#4130068
Click Present with Slido or install our Chrome extension to display joining
ⓘ
instructions for participants while presenting.

## slide 2

4130068
LECTURE 17
Random Variables
Representations of random events and their properties.
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
2

## slide 3

Announcements
Askademia lecture videos provide live, contextual help from a bot. 4130068
● You can ask things like "What did Josh just say?" and it will answer!
● Try it out on the course website. The Askademia button is next to the YouTube button.
Lab 8 due Wednesday
Project A2 due Friday.
Tutoring section enrollment is open. Great opportunity for the second half of the course!
New: 20-min grad school chats w/ TA Van (Stats PhD at Cal): Sign up here
3

## slide 4

Announcements
Data 100 is a big tent (1100 students!) → We have substantial diversity of backgrounds.
4130068
By design, the pacing of this course will not be perfect for everyone. Probability will be review if
you have taken Data 140, Stat 134, or equivalent. However, these are not prerequisites!
Probability is challenging to learn! If it feels tough, that's expected 🙂
If you haven’t already, fill out the Midterm 2 Availability Form ASAP →
● Otherwise, you will be auto-assigned to one of the three exam times
● We are assigning rooms within 24 hours
4

## slide 5

Why Probability?
4130068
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
5

## slide 6

4130068
Random Variables and Distributions
Expectation and Variance
Sums of Random Variables
Today’s Roadmap
Lecture 17, Data 100 Fall 2025
6

## slide 7

4130068
Random Variables and Distributions
Expectation and Variance
Sums of Random Variables
Random Variables
and Distributions
Lecture 17, Data 100 Fall 2025
7

## slide 8

An Investing Conundrum (From a real interview!)
Imagine you are an analyst at a small-but-mighty venture capital firm. 4130068
You identify a hot new start-up and are considering an investment of $1 million.
Your analysis estimates a 90% chance that the start-up fails and you lose your $1 million.
But, there's a 10% chance the start-up succeeds and your investment grows to $11 million.
You can only invest the $1 million, or do nothing. Do you invest?
8

## slide 9

4130068
You are considering an investment of $1
million. You calculate a 90% chance you
lose your $1 million and a 10% chance
your investment grows to $11 million. Do
you invest?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 10

Incoming Tsunami of Notation!
4130068
Probability Notation
Be kind to yourself 💙
10

## slide 11

[Terminology] Random Variable (RV)
A random variable (RV or r.v.) represents the outcome of a random event.* 4130068
For example, a fair coin can land either heads (𝐻) or tails (𝑇).
Let the random variable (RV) 𝑋 represent the outcome of the ith coin flip in a series of flips:
i
Suppose we repeatedly flip a coin.
- The first flip is heads → X = 1
1
- The second flip is tails → X = 0
2
- The third flip is tails → X = 0
3
- And so on.
*Technically there is a more precise definition but it is out of scope for this class. 11

## slide 12

Coin flips are more interesting than you might think!
4130068
[ Diaconis et al., 2007 ]
12

## slide 13

Coin flips are more interesting than you might think!
4130068
[ Bartos et al., 2023 ]
In Data 100, we will assume heads and tails are equally likely for a fair coin!
13

## slide 14

[Terminology] Discrete and Continuous Random Variables
Random variables (RVs) are either discrete or continuous . 4130068
X ∈ {0, 1}
Discrete: Finite # of possible outcomes. For example, coin flips (heads or tails).
i
Continuous: Infinite # of possible outcomes. For example, let Y be an RV representing the
i
number of seconds a coin is in the air during the ith coin flip.
First flip takes 2.134 seconds. Y = 2.134. Second flip takes 1.789 seconds. Y = 1.789
1 2
Y ∈ ℝ+
Y can (technically) be any real number greater than 0.
i i
14

## slide 15

[Terminology] Probability and Random Variables (RVs)
The outcomes of RVs have corresponding probabilities . 4130068
Discrete RV: Each possible outcome has an associated probability.
For coin flips, P(X=1) = 0.5 and P(X=0) = 0.5
Continuous RV: Individual outcomes have probability 0. No single event is "special"!
For example, if Y represents airtime of coin flips, P(Y = 2.712324 seconds) = 0
But, ranges of outcomes have probability ≥ 0.
For example, we could have a situation where P(0 seconds < Y < 2 seconds) = 0.8
15

## slide 16

[Terminology] Probability Distribution of a Discrete Random Variable
The probability distribution of a discrete RV provides the probability associated with each 4130068
possible outcome.
For coin flips:
Outcome P(X=Outcome)
Heads (1) 0.5
Tails (0) 0.5
More compactly:
We typically use capital letters (X) as a placeholder
x P(X=x) for the outcome of a random variable.
1 0.5
We typically use lowercase letters (x) to denote
possible values that an RV can take on.
0 0.5
16

## slide 17

Working with probability distributions of discrete RVs
4130068
Compute the following probabilities for the discrete RV X
Notice that there is no i subscript! This problem is framed
as a single event, not a series of events.
1. P(X = 4) =
2. P(X < 6) =
3. P(X = 6 or X = 8) =
4. P(X ≤ 8) =
17

## slide 18

Working with probability distributions of discrete RVs
4130068
Compute the following probabilities for the discrete RV X
Notice that there is no i subscript! This problem is framed
as a single event, not a series of events.
1. P(X = 4) = 0.2
2. P(X < 6) = 0.1 + 0.2 = 0.3
3. P(X = 6 or X = 8) = 0.4 + 0.3 = 0.7
4. P(X ≤ 8) = 1
18

## slide 19

[Terminology] Probability Distribution of a Discrete Random Variable
The probabilities associated with each outcome of a discrete RV sum to 1. 4130068
x P(X=x)
P(X = 1) + P(X = 0) = 1
1 0.5
0 0.5
In other words, More compactly,
19

## slide 20

[Terminology] Probability Distribution of a Continuous Random Variable
Probability tables don't work for continuous RVs! 4130068
Let Y be an RV that represents the seconds of airtime for a coin flip.
y P(Y=y)
0.000000001 0
0.000000002 0 ← This doesn't make any sense!
0.000000003 0
0.000000004 0
. . . . . .
20

## slide 21

For continuous random variables, probability comes from area
Distribution of continuous 4130068
random variable Y
The red area under the
Density
(not probability!) curve is P(6.8 ≤ Y ≤ 9.5)
Y
The total area under the density curve of the RV Y is 1.
Continuous RVs work a little differently than discrete RVs.
● Take a probability class (Data 140) to learn more about continuous distributions.
21

## slide 22

H
o
w
to D
o
c n
h o
a
n t
g e 4130068
e d
Let Y be an RV representing your profit it
th
e
d
e
from the start-up investment. What is the s
ig
n
probability distribution of Y?
Recall: It costs $1 million to invest, with a
10% chance of the investment growing
from $1 million to $11 million, and a 90%
chance of failure.)
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 23

$1 million investment. 10% chance it succeeds and turns into $11 million.
4130068
y P(Y=y)
This is the distribution of the RV of whether or
0 0.9
not the investment succeeds.
1 0.1
y P(Y=y)
We gain $10 million if the investment
$0 0.9 succeeds, but there is a $1 million loss if the
investment fails. Loss → negative profit.
$10 million 0.1
In reality, investments are usually continuously
Y is a continuous RV. We can't
distributed. But we've set up a world where
show it in a table.
there are only two possible outcomes.
23

## slide 24

Named Distributions: Bernoulli (p)
Binary random variable that takes on two values 0 or 1. 4130068
The Bernoulli distribution is parameterized by p , the probability that P(X =1).
i
x P(X =x)
i
1 p
0 1-p
Suppose an RV X follows a Bernoulli distribution with p=0.5
i
Then, we can write X ~ Bernoulli(0.5) or X ~ Bern(0.5)
i i
24

## slide 25

Other Named Distributions and their Parameters
Bernoulli (p) → Discrete
4130068
● 1 with probability p, and 0 with probability 1 - p.
Binomial (n, p) → Discrete
● Probability of 0 heads, 1 heads, … or n heads out of n coin flips, where P(Heads) = p
Categorical(p , …, p ) → Discrete
1 k
● Probability that an RV takes on the value of each possible category labeled 1,2,...,k
Uniform(a,b) → Continuous
● All values between a and b have the same density.
Normal(mean=𝜇, variance=𝜎2) → Continuous
25

## slide 26

4130068
Random Variables and Distributions
Expectation and Variance
Sums of Random Variables
Expectation and
Variance
Lecture 17, Data 100 Fall 2025
26

## slide 27

Communicating Information About Random Variables
4130068
Probability distribution Histogram of sampled values
P(X=1) = p
List of sampled values P(X=0) = 1-p
X = 1, X = 0, . . .
1 2
Descriptions Random
Properties (i.e., summaries) Variable X
Other properties:
Expectation Skewness
the “average value” of X Kurtosis
Variance
And more!
the “spread” of X
(Beyond Data 100)
27

## slide 28

[Terminology] Probability Distribution
A probability distribution fully defines an RV. With the distribution of a RV, you can: 4130068
● Compute properties of the RV (e.g., mean, median, variance, …)
● Simulate random draws of the RV (e.g., flip 100 coins, what happens?)
Suppose I flip 100 coins using Python. 57 are heads.
Very often, we don't know
the true distribution. We can only
observe a sample drawn from it.
The empirical distribution of X, for this sample:
The true distribution of X:
x P(X=x)
x P(X=x) 1 0.57
1 0.5 0 0.43
0 0.5
28

## slide 29

Population and Sample Averages
4130068
Let X ~ Bernoulli(0.5). In other words, we're flipping a fair coin.
i
If I were to flip many coins, I expect the average of those 0/1 flips to be 0.5.
If I flip 100 coins and 57 are heads, the average of this sample of 0/1 flips is 0.57.
0.5 is the expected value (i.e., true average) of the RV X .
i
- The expected value is a fixed property of X (i.e., a property of the coin flipping process)
i
0.57 is the sample average, or empirical average, of X , . . ., X
1 100
- The sample average can change from sample to sample. The expected value does not.
29

## slide 30

4130068
Suppose you made 100 of these
investments. On average, how much
should you expect to earn per
investment?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 31

Expected Value of a Categorical Distribution
4130068
x Pr(X=x)
- $1 million 0.9
$10 million 0.1
31

## slide 32

Expected Value of a Categorical Distribution
4130068
Over 100 investments, we would expect to have, on average:
x Pr(X=x)
-$1 million for 90 of the investments
- $1 million 0.9
$10 million for 10 of the investments
$10 million 0.1
100 investment total
= (- $1 million)(90) + ($10 million)(10)
= - $90 million + $100 million = $10 million
Average over 100 investments = $10 million / 100 = $100,000
32

## slide 33

Expected Value of a Categorical Distribution
4130068
Our investment earns $100,000 in expectation (i.e., on average).
x Pr(X=x)
- $1 million 0.9 Our computation:
$10 million 0.1
[ (- $1 million)(90) + ($10 million)(10) ] / 100 = $100,000
Equivalently:
[ (- $1 million)(0.9) + ($10 million)(0.1) ] = $100,000
The expected value (i.e., the expectation) of any discrete RV X:
33

## slide 34

4130068
Suppose PX1 = 0.5.
What is EX?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 35

Expected value of a Bernoulli RV
4130068
Suppose P(X=1) = 0.5. What is E(X)?
x P(X=x)
1 0.5
0 0.5
35

## slide 36

Expected value of a Bernoulli RV
4130068
Suppose P(X=1) = 0.5. What is E(X)?
x P(X=x)
1 0.5
0 0.5
The expectation of X does not need to be a possible value of X.
It's just an average.
36

## slide 37

4130068
Suppose X  Bernoulli(p).
What is EX?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 38

Expected value of a Bernoulli RV
4130068
Suppose X ~ Bernoulli(p). What is E(X)?
x P(X=x)
1 p
0 1-p
38

## slide 39

Expected value of a Bernoulli RV
4130068
Suppose X ~ Bernoulli(p). What is E(X)?
E(X) can be computed as a function of the parameters.
x P(X=x)
1 p
0 1-p
39

## slide 40

Returning to the Investing Conundrum
Your analysis estimates a 90% chance that the start-up fails and you lose your $1 million. 4130068
But, there's a 10% chance the start-up succeeds and your investment grows to $11 million.
Do you invest?
The investment has an expected value of $100,000.
Answer: It depends on your "runway".
If you only have $1 million, there's a 90% chance you end up bankrupt. Variability is your enemy.
If you have $1 billion in the bank and you can make many investments like this, you'll almost
certainly profit in the long run.
This is why venture capitalists tend to be successful even though start-ups have a high failure
rate. Venture capital can "take the hit" of highly variable investments with positive expected value.
40

## slide 41

Spread of a Random Variable
Suppose an RV X has a mean of 𝜇 . In other words, E(X) = 𝜇 . 4130068
- 𝜇 is a fixed property of X (i.e., a constant), not an RV
How much do we expect a random draw of X to differ from 𝜇 ?
Proposal 1: E(X - 𝜇) is the expected difference between X and the value 𝜇.
x P(X=x)
x P(X=x)
100 0.5
1 0.5
-100 0.5
-1 0.5
E(X) = 𝜇 = 0. 50% of the time, X - 𝜇 will E(X) = 𝜇 = 0. 50% of the time, X - 𝜇 will
be 1, else -1. So, E(X - 𝜇) = 0 be 100, else -100. So, E(X - 𝜇) = 0
As it turns out, E(X - 𝜇) is always 0 for any distribution*. Not very helpful!
41
*As long as E(X) is not undefined. See Cauchy distribution .

## slide 42

Spread of a Random Variable
Suppose an RV X has a mean of 𝜇 . In other words, E(X) = 𝜇 . 4130068
- 𝜇 is a fixed property of X (i.e., a constant), not an RV
How much do we expect a random draw of X to differ from 𝜇 ?
Proposal 2: E( | X - 𝜇 | ) is the expected absolute difference between X and 𝜇.
This is better! But absolute values have nasty math.
Final proposal: E( (X - 𝜇)2 ) is the expected squared difference between X and 𝜇.
Since E(X) = 𝜇 , the expression above can be rewritten as E[ ( X - E(X) )2 ].
42
You can draw parallels to MSE and the squared residuals of OLS!

## slide 43

Variance of a Random Variable
Variance is the expected squared deviation from the mean of X (i.e, E(X)). 4130068
Sometimes written like this:
The units of variance are the square of the units of X.
To get back to the natural scale, take the square root to get the standard
deviation of X:
43

## slide 44

Variance of a Categorical Distribution
Variance is the expected squared deviation from the mean of X (i.e, E(X)). 4130068
What is the variance of the investment? Recall that E(X) = $100,000.
x Pr(X=x) x - E(X) ( x - E(X) )2
- $1 million 0.9
$10 million 0.1
44

## slide 45

Variance of a Categorical Distribution
Variance is the expected squared deviation from the mean of X (i.e, E(X)). 4130068
What is the variance of the investment? Recall that E(X) = $100,000.
Var(X) = E[( x - E(X) )2] =
x Pr(X=x) x - E(X) ( x - E(X) )2
(1.21 trillion)(0.9) +
- $1 million 0.9 - $1.1 million $1.21 trillion
(98 trillion)(0.1)
$10 million 0.1 $9.9 million $98 trillion
≈ 10.89 trillion dollars2
SD(X)2 = Var(X). So, SD(X) ≈ $3.3 million.
Typically, our actual outcome deviates from our average outcome by about $3.3 million.
45

## slide 46

Variance: Alternate Calculation
Variance is more conveniently calculated with this formula (proof in appendix): 4130068
What is the variance of the investment? Recall that E(X) = $100,000.
x Pr(X=x) x2
- $1 million 0.9
$10 million 0.1
46

## slide 47

Variance: Alternate Calculation
Variance is more conveniently calculated with this formula (proof in appendix): 4130068
What is the variance of the investment? Recall that E(X) = $100,000.
E(X2) = Var(X) = E(X2)-E(X)2
x Pr(X=x) x2
(1 trillion)(0.9) + 10.9 trillion -
- $1 million 0.9 $1 trillion
$10 million 0.1 $100 trillion (100 trillion)(0.1) 100,0002
= 10.9 trillion ≈ 10.89 trillion
dollars2 dollars2
47

## slide 48

Properties of Bernoulli Random Variables
Let X ~ Bernoulli (p). 4130068
Expectation :
x P(X=x)
1 p
Variance :
0 1-p
48

## slide 49

Properties of Bernoulli Random Variables
Let X ~ Bernoulli (p). 4130068
Expectation :
We will get an average
value of p across many,
x P(X=x)
many samples
1 p
Variance :
0 1-p
Lower Var: p = 0.1 or 0.9
Highest Var: p = 0.5
More info: google(“plot x(1 - x)”)
49

## slide 50

Lots of Named Distributions on Wikipedia
4130068
wikipedia.org/wiki/Probability_distribution
Scientists use lots of different distributions to model
phenomena in the real world.
wikipedia.org/wiki/Bernoulli_distribution
50

## slide 51

4130068
Random Variables and Distributions
Expectation and Variance
Sums of Random Variables
Sums of Random
Variables
Lecture 17, Data 100 Fall 2025
51

## slide 52

Functions of Multiple Random Variables
A function of an RV is also an RV! 4130068
For instance, if are RVs, then these are RVs too:
Counts+means involve sums of RVs ,
so good to learn how sums behave!
E(X) and Var(X) are not RVs → They are constant properties of an RV X
52

## slide 53

A new mystery: Symmetric dice?
Let X be an RV denoting the number facing up on the roll of a die. 4130068
What is E(X)? All sides are equally likely.
1(1/6)+2(1/6)+3(1/6)+4(1/6)+5(1/6)+6(1/6) = (1+2+3+4+5+6)/6 = 3.5
Now, roll two dice.
2
What is E(2X )?
1
What is E(X + X )?
1 2
53

## slide 54

4130068
Roll two dice. For one roll X, recall that
EX3.5.
What is E2X_1? What is EX_1  X_2?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 55

Properties of Expectation
4130068
Recall definition of expectation:
Properties:
a and b are constants
1. Expectation is linear .
Intuition: Summations are linear.
Out-of-scope proof in appendix.
2. Expectation of sum = Sum of expectations.
Intuition: Summations are linear.
Out-of-scope proof in appendix.
3. g(E(X)) ≠ E(g(X)). For example, E(X)2 ≠ E(X2).
Except in some corner cases.
55
Out-of-scope proof in appendix.

## slide 56

Symmetric dice?
Roll two dice. For one roll X, recall that E(X)=3.5 4130068
E(2X ) =
1
E(X + X ) =
1 2
56

## slide 57

Symmetric dice?
Roll two dice. For one roll X, recall that E(X)=3.5 4130068
E(2X ) = 2E(X ) = 2 * 3.5 = 7
1 1
E(X + X ) = E(X ) + E(X ) = 3.5 + 3.5 = 7
1 2 1 2
57

## slide 58

Variance of our symmetric dice
Let's return to our dice mystery. 4130068
We saw that E(2X ) = E(X + X ) = 7.
1 1 2
How much will 2X and X +X vary around their identical means? In other words:
1 1 2
What is Var(2X )?
1
What is Var(X + X )?
1 2
58

## slide 59

4130068
How much should we expect
2X_1 and X_1X_2 to vary
around their identical means?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 60

Variance of 2X vs X + X
1 1 2
4130068
2
Distribution of 2X Distribution of X +X
1 1 2
2x P(2X =2x ) x +x P(X +X = … …
1 1 1 1 2 1 2
x +x )
1 2
… …
60

## slide 61

Variance of 2X vs X + X
1 1 2
4130068
2
Distribution of 2X Distribution of X +X
1 1 2
2x P(2X =2x ) x +x P(X +X = … …
1 1 1 1 2 1 2
x +x )
1 2
2 8
2
4 9
3
6 10
4
8 11
5
10 12
6
12
7
… …
61

## slide 62

Variance of 2X vs X + X
1 1 2
4130068
2
Distribution of 2X Distribution of X +X
1 1 2
2x P(2X =2x ) x +x P(X +X = … …
1 1 1 1 2 1 2
x +x )
1 2
2 1/6 8 5/36
2 1/36
4 1/6 9 4/36
3 2/36
6 1/6 10 3/36
4 3/36
8 1/6 11 2/36
5 4/36
10 1/6 12 1/36
6 5/36
12 1/6
7 6/36
… …
62

## slide 63

Variance of 2X vs X + X
1 1 2
4130068
2
Distribution of 2X Distribution of X +X
1 1 2
Mass is more spread out for 2X → Larger variance!
1
63

## slide 64

Properties of Variance [1/2]
4130068
Recall definition of variance:
Properties:
a and b are constants
1. Variance is non-linear :
Shifting (b) doesn’t change variance, scaling (a) does.
Intuition in skipped slide.
64

## slide 65

Properties of Variance [1/2]
4130068
Recall definition of variance:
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
same amount. So, SD and variance are unaffected by adding a constant. 65

## slide 66

Identically Distributed vs. i.i.d.
Suppose that we have two random variables X and Y.
4130068
X and Y are identically distributed if the distribution of X is the same as the distribution of Y .
X and Y are independent and identically distributed (i.i.d.) if:
● X and Y have the same distribution, and
● Knowing the outcome of X does not influence your belief
of the outcome of Y, and vice versa (“X and Y are independent.”)
In Data 100, we will always tell you when RVs are i.i.d.
i.i.d. RVs
66

## slide 67

Properties of Variance [2/2]
Recall definition of variance: 4130068
Properties:
1. Variance is non-linear:
2. Variance of sums of RVs is affected by the independence of the RVs:
Formula intuition in skipped slides.
Covariance of X and Y. "Unscaled" correlation.
"How much do X and Y tend to move in the same direction?"
Cov(X,Y)=0 if X and Y are independent 67

## slide 68

Covariance and Correlation: The Basics
Covariance is the expected product of deviations from expectation. 4130068
.
Think of covariance as unstandardized correlation (i.e., correlation on a raw scale, not [-1,1])
X in standard units
If r=0 for X and Y, then Cov(X,Y) = 0.
If knowing X tells you nothing about Y, then X and Y are independent, and Cov(X,Y) = 0.
We want you to conceptually understand covariance. Don't worry about computing it by hand.
68
r=0 does not guarantee independence.

## slide 69

Properties of Variance [2/2]
Recall definition of variance: 4130068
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
69

## slide 70

Variance of 2X vs X + X
1 1 2
Let X and X be numbers on two independent dice rolls. 4130068
1 2
2
Var(2X ) =
1
Var(X +X ) =
1 2
70

## slide 71

Variance of 2X vs X + X
1 1 2
Let X and X be numbers on two independent dice rolls. 4130068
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
71
Var(X )=Var(X )=35/12. See appendix.
1 2

## slide 72

Distributions of Sums
Let X and X be numbers on rolls of two dice.
4130068
1 2
● X , X are i.i.d., so X , X have the same distribution.
1 2 1 2
● But 2X and X + X have different distributions!
1 1 2
Let’s show this through simulation.
Demo
72

## slide 73

Variance of 2X vs X + X
1 1 2
4130068
How does this dice example relate to investments?
Often, you're advised to diversify investments to reduce risk. Don't put all $ in one investment.
In other words, don't gamble everything on the first dice roll. Spread your $ over the rolls.
Diversification reduces the variance of your portfolio of investments.
This is related to why we pay for insurance. We pay premiums (i.e., reduce our expected value)
in exchange for help in a catastrophe (i.e., greatly reduced variance). "Spread the risk"
73

## slide 74

[Summary] Expectation and Variance for Linear Functions of Random Variables
Let X be
4130068
a random variable with
distribution P(X = x).
(definition)
(easier computation)
Let a and b be
scalar values.
Let Y be
another random variable.
Zero if X, Y independent.
74

## slide 75

4130068
LECTURE 17
Random Variables
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
75

## slide 76

Appendix 4130068
Supplemental Slides and Extra
Practice
76

## slide 77

4130068
Bernoulli and Sums of Random Variables
• Example: Bernoulli and Binomial
Binomial Random Random Variables
Variables
Lecture 17, Data 100 Fall 2025
77

## slide 78

Continuing our investment story
Suppose we make two investments, each with a 50% chance of success. (Coin flips) 4130068
We could denote the success of each investment as an RV X , where X ~ Bernoulli(0.5).
i i
Assume the success of each investment is independently determined.
Let Y be the total number of successful investments. What's the probability distribution of Y?
Four equally likely possibilities: y P(Y=y)
1. Both fail. Y = 0
0 1 * 1/4
2. First one succeeds, second one fails. Y = 1
3. First one fails, second one succeeds. Y = 1 1 2 * 1/4
4. Both succeed. Y = 2
2 1 * 1/4
78

## slide 79

Continuing our investment story
Suppose we make three investments, each with a 50% chance of success. 4130068
Let Y be the total number of successful investments. What's the probability distribution of Y?
23 = 8 equally likely possibilities: y P(Y=y)
1. All fail. Y = 0
0 1 * 1/8
2. First succeeds, others fail. Y = 1
3. Second succeeds, others fail. Y = 1 1 3 * 1/8
4. Third succeeds, others fail. Y = 1
2 3 * 1/8
5. First fails, others succeed. Y = 2
6. Second fails, others succeed. Y = 2 3 1 * 1/8
7. Third fails, others succeed. Y = 2
8. All succeed. Y = 3
79

## slide 80

Pascal's Triangle and the Binomial Coefficient
y P(Y=y) 4130068
0 1 * 1/4
Row 4, Index 2: "How many
1 2 * 1/4
ways can I arrange 2 balls in
4 boxes?"
2 1 * 1/4
y P(Y=y)
0 1 * 1/8
1 3 * 1/8
2 3 * 1/8
3 1 * 1/8
80

## slide 81

Continuing our investment story
We've discovered the binomial distribution. If Y ~ Binomial(n,p), then: 4130068
In n Bernoulli trials, each with p probability of success, what's the probability of y successes?
Intuition for the formula above:
- (n y) is the number of ways to arrange y successes among n trials.
- p is the probability of success on a single trial. py represents y successes.
- There are n total trials. If y are successful, then n-y are failures. (1-p)n-y represents n-y failures.
81
We don't expect you to compute complex binomial probabilities by hand. Just make sure to understand the logic!

## slide 82

Visualizing the Binomial Distribution for p=0.5 and various n
4130068
y
y y
82

## slide 83

Continuing our investment story
Suppose we now make 100 independent investments, each with 10% probability of success. 4130068
The total number of successful investments is an RV Y, where Y ~ Binomial(n=100, p=0.1).
Equivalently, Y = X + X + . . . + X , where X ~ Bernoulli(p=0.1) and X 's are iid.
1 2 100 i i
What is E(Y), the expected number of successful investments?
83

## slide 84

Continuing our investment story
Suppose we now make 100 independent investments, each with 10% probability of success. 4130068
The total number of successful investments is an RV Y, where Y ~ Binomial(n=100, p=0.1).
Equivalently, Y = X + X + . . . + X , where X ~ Bernoulli(p=0.1) and X 's are iid.
1 2 100 i i
What is E(Y), the expected number of successful investments?
A. 10 investments
B. Less than 10 investments
C. Greater than 10 investments
Intuitively, we might expect 10% of the 100 investments to be successful.
84

## slide 85

Properties of Binomial Random Variables
Let Y be a Binomial (n, p) random variable. 4130068
, where X 's are Bernoulli (p) and i.i.d. Recall that E(X )=p and Var(X )=p(1-p).
i i i
Expectation :
Variance :
85

## slide 86

Properties of Binomial Random Variables
Let Y be a Binomial (n, p) random variable. 4130068
, where X 's are Bernoulli (p) and i.i.d. Recall that E(X )=p and Var(X )=p(1-p).
i i i
Expectation :
Variance : Because all X ' s are independent, Cov(X , X ) = 0, so Var(X + X ) = Var(X ) + Var(X )
i i j i j i j
86

## slide 87

Extra Practice: Expected Value of a Categorical Distribution
4130068
Suppose a waiter earns tips according to this categorical distribution:
x Pr(X=x)
$0 0.1
$10 0.2
$20 0.3
$100 0.4
On a random day, how much should the waiter expect to earn?
A. $100
B. ($0 + $10 + $20 + $100) / 4 = $32.50
C. $0(0.1) + $10(0.2) + $20(0.3) + $100(0.4) = $48
D. Something else
87

## slide 88

Extra Practice: Expected Value of a Categorical Distribution
4130068
x Pr(X=x) In 100 nights of tips, we would expect to see, on average:
$0 0.1 $0 on 10 nights
$10 0.2
$10 on 20 nights
$20 0.3
$20 on 30 nights
$100 0.4
$100 on 40 nights
100 night total = ($0)(10) + ($10)(20) + ($20)(30) + ($100)(40) = $4800
Average over 100 nights = $4800 / 100 = $48
88

## slide 89

Extra Practice: Expected Value of a Categorical Distribution
4130068
x Pr(X=x)
The waiter earns $48 a night, in expectation (i.e., on average).
$0 0.1
Our computation:
$10 0.2
[ ($0)(10) + ($10)(20) + ($20)(30) + ($100)(40) ] / 100 = $48
$20 0.3
Equivalent:
$100 0.4
[ ($0)(0.1) + ($10)(0.2) + ($20)(0.3) + ($100)(0.4) ] = $48
The expected value (i.e., the expectation) of any discrete RV X:
89

## slide 90

Extra Practice: Variance of a Categorical Distribution
4130068
What is the variance of the tips earned by the waiter? Recall that E(X) = $48.
x Pr(X=x) x - E(X) ( x - E(X) )2
$0 0.1
$10 0.2
$20 0.3
$100 0.4
90

## slide 91

Extra Practice: Variance of a Categorical Distribution
4130068
What is the variance of the tips earned by the waiter? Recall that E(X) = $48.
)2 2304(0.1) +
x Pr(X=x) x - E(X) ( x - E(X)
$0 0.1 -$48 2304
1444(0.2) +
$10 0.2 -$38 1444
784(0.3) +
$20 0.3 -$28 784
2704(0.4)
$100 0.4 $52 2704
= 1836 dollars2
91

## slide 92

Extra Practice: Variance: Alternate Calculation
Variance is more conveniently calculated with this formula (proof coming shortly): 4130068
What is the variance of the tips earned by the waiter? Recall that E(X) = $48.
x Pr(X=x) x2
$0 0.1
$10 0.2
$20 0.3
$100 0.4
92

## slide 93

Extra Practice: Variance: Alternate Calculation
Variance is more conveniently calculated with this formula (proof coming shortly): 4130068
What is the variance of the tips earned by the waiter? Recall that E(X) = $48.
0(0.1) +
4140 - 482 =
x Pr(X=x) x2
100(0.2) +
$0 0.1 0 1836 dollars2
$10 0.2 100 400(0.3) +
$20 0.3 400
10000(0.4)
$100 0.4 10000
= 4140 dollars2
93

## slide 94

Extra Practice: Expectation and Variance of a Single Die Roll
Let X be the outcome of a single die roll.
4130068
X is a random variable.
1. What is the expectation, E[X]?
(definitions/properties)
2. What is the variance,
Var(X)?
🤔
94

## slide 95

Extra Practice: Expectation and Variance of a Single Die Roll
Let X be the outcome of a single die roll.
4130068
X is a random variable.
1. What is the expectation, E[X]?
2. What is the variance,
Var(X)?
95

## slide 96

Extra Practice: Expectation and Variance of a Single Die Roll
Let X be the outcome of a single die roll.
4130068
X is a random variable.
1. What is the expectation, E[X]?
2. What is the variance,
Var(X)?
Approach 1: Definition Approach 2: Property
= 91/6
96

## slide 97

Which Would You Pick?
Suppose you win cash based on the number of heads 4130068
you get in a series of 20 coin flips.
Let X , X , …, X be 20 IID Bernoulli(0.5) random variables.
1 2 20
● Since X s are independent: Cov(X X ) = 0 for all i, j.
i i, j
● Since X is Bernoulli(p = 0.5): E[X ] = p = 0.5, Var(X ) = p(1-p) = 0.25.
i i i
A. Y = $10•X + $10•X B. Y = C. Y = $20•X
A 1 2 B C 1
Expectation E[Y ] = 10(0.5) + 10(0.5) = 10 E[Y ] = 0.5 + … + 0.5 = 10 E[Y ] = 20(0.5) = 10
A B C
Variance Var(Y ) = 102(0.25) + 102(0.25) Var(Y ) = 0.25 + … + 0.25 Var(Y ) = 202(0.25)
A B C
= 50 = 20(0.25) = 100
= 5
Std. Deviation SD(Y ) ≈ 7.07 SD(Y ) ≈ 2.24 SD(Y ) = 10
A B C
97

## slide 98

Proof of Property of Expectation #1 (Out of Scope for Data 100)
Recall definition of expectation: 4130068
1. Expectation is linear :
(intuition: summations are linear)
Definition of expectation.
a and b are constants. We only need to iterate
over x. For P(...), subtract b and divide by a.
Linearity of sums.
Constants in sums.
Definition of expectation. Sum of a distribution is 1. 98

## slide 99

Proof of Property of Expectation #2 (Out of Scope for Data 100)
Recall definitions of expectation: 4130068
2. Expectation is linear in sums of RVs :
Definition of expectation. Iterate over
all possible x and y combinations.
Linearity
of sum.
Move x
and y out
of sum.
Law of Total Probability .
99

## slide 100

Proof of Property of Expectation #3 (Out of Scope for Data 100)
Recall definitions of expectation: 4130068
3. g(E(X)) ≠ E(g(X)). For example, E(X)2 ≠ E(X2).
Derived later in lecture.
100

## slide 101

Derive the alternative variance definition. You should understand each step!
Original Definition: Computational Definition: 4130068
Property 1: Property 2:
Useful Properties:
101

## slide 102

Derive the alternative variance definition. You should understand each step!
Original Definition: Computational Definition: 4130068
Property 1: Property 2:
Useful Properties:
Constants inside expectations are colored blue .
Expanding the square
by Property 2
by Property 1
Algebra
102

## slide 103

Derive the alternative variance definition. You should understand each step!
Original Definition: Computational Definition: 4130068
Property 1: Property 2:
Useful Properties:
Constants inside expectations are colored blue .
Expanding the square
by Property 2
by Property 1
Algebra
103

## slide 104

Proof of Non-Linearity of Variance (You Should Understand Each Step)
4130068
Recall definition of variance:
Properties:
1. Variance is non-linear :
Shifting doesn’t change variance, scaling does
Proof:
104

## slide 105

Proof of Non-Linearity of Variance (You Should Understand Each Step)
4130068
Recall definition of variance:
Properties:
1. Variance is non-linear :
Shifting doesn’t change variance, scaling does
Computational Formula
Linearity of Exp.
Algebra
Proof:
Algebra
Linearity of Exp.
Algebra
Computational Formula
105

## slide 106

Proof of Variance of a Sum (Out of Scope for Data 100) Jump back: link
The variance of a sum is affected by the dependence between the two random variables that 4130068
are being added. Let’s expand out the definition of Var(X + Y) to see what’s going on.
Let .
By the linearity of expectation,
and substitution.
106
