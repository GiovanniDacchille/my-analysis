# QST101_Lecture03_Discrete_Random_Variables

- Source: `raw/slides/QST101_Lecture03_Discrete_Random_Variables.pdf`
- SHA-256: `A9A987FEB34D6808579A10E58C81C6BC75BF6C8137A395B51043F070BA6AFCA1`
- Pages: 12

## slide 1

QST 101 / LECTURE 03
Discrete Random Variables
Model numerical outcomes using probability distributions.
Read a discrete probability distribution and compute its mean and variance.
Use the binomial model for counts of independent successes.
Introduction to Probability and Statistical Inference Slide 1 / 12

## slide 2

LECTURE 03 / DISCRETE RANDOM VARIABLES
Announcements
This week’s tutorial includes a short Python exercise.
Use the standard-library math module. No package installation is needed.
State the number of trials and the success probability when using a binomial model.
QST 101 Slide 2 / 12

## slide 3

LECTURE 03 / DISCRETE RANDOM VARIABLES
Random Variables and Their Distributions
A random variable assigns a numerical value to each outcome.
A discrete random variable takes values from a finite or countable list.
A probability mass function (PMF) gives P(X = x) for each possible value x.
Example
With two coin tosses, X can be the number of heads, so its possible values are 0,
1, and 2.
QST 101 Slide 3 / 12

## slide 4

LECTURE 03 / DISCRETE RANDOM VARIABLES
Checking a Probability Mass Function
Every mass must be nonnegative and all masses must sum to 1.
Find a single missing mass by subtracting the sum of the others from 1.
For an event containing several values, add the masses at all those values.
Example PMF
x 0 1 2
P(X = x) 0.20 0.50 0.30
QST 101 Slide 4 / 12

## slide 5

LECTURE 03 / DISCRETE RANDOM VARIABLES
Expected Value
A discrete random variable’s expected value is its probability-weighted average.
For repeated independent draws from this distribution, the sample average tends
toward E[X] when the mean is finite.
Worked example using the PMF on slide 4
E[X] = Σ x P(X = x)
E[X] = 0(0.20) + 1(0.50) + 2(0.30) = 1.10.
QST 101 Slide 5 / 12

## slide 6

LECTURE 03 / DISCRETE RANDOM VARIABLES
Variance of a Discrete Random Variable
The variance is the probability-weighted average squared distance from E[X].
A shortcut is to compute E[X²] first, using squared values with the original masses.
Worked example using the PMF on slide 4
Var(X) = E[X²] − (E[X])²
E[X²] = 0²(0.20) + 1²(0.50) + 2²(0.30) = 1.70.
Var(X) = 1.70 − (1.10)² = 0.49.
QST 101 Slide 6 / 12

## slide 7

LECTURE 03 / DISCRETE RANDOM VARIABLES
From Bernoulli Trials to a Binomial Count
A Bernoulli trial has two outcomes, success and failure.
To model a count as binomial, fix the number n of trials in advance.
The trials must be independent, with the same success probability p on every trial.
QST 101 Slide 7 / 12

## slide 8

LECTURE 03 / DISCRETE RANDOM VARIABLES
The Binomial Distribution
X counts the successes in the n trials. Its possible values are 0 through n.
The binomial coefficient C(n, k) counts the arrangements with exactly k successes.
The expected number of successes is n p.
Binomial probability for k = 0, …, n
P(X = k) = C(n, k) pᵏ (1 − p)ⁿ⁻ᵏ
QST 101 Slide 8 / 12

## slide 9

LECTURE 03 / DISCRETE RANDOM VARIABLES
Exactly k Successes
For a specific ordering, multiply k success probabilities and n − k failure probabilities.
Then multiply by the number of orderings to get the probability of exactly k
successes.
Worked example
For n = 5 and p = 0.30, P(X = 2) = C(5, 2)(0.30)²(0.70)³.
There are 10 orderings, so P(X = 2) = 0.3087.
QST 101 Slide 9 / 12

## slide 10

LECTURE 03 / DISCRETE RANDOM VARIABLES
At Most and At Least
For an integer-valued count, “at most k” includes k and all smaller possible values.
“At least k” includes k and all larger possible values.
When fewer terms lie below k, use the complement to compute P(X ≥ k).
Worked example for at least two
P(X ≥ 2) = 1 − [P(X = 0) + P(X = 1)]
QST 101 Slide 10 / 12

## slide 11

LECTURE 03 / DISCRETE RANDOM VARIABLES
Discrete Probabilities in Python
Use math.comb(n, k) for the binomial coefficient.
range(stop) starts at 0 and excludes stop. zip pairs each value with its mass.
Python 3
from math import comb
def binom(n, p, k):
return comb(n, k) * p**k * (1 - p)**(n - k)
below_three = sum(binom(5, 0.30, k) for k in range(3))
values, masses = [0, 1, 2], [0.20, 0.50, 0.30]
at_least_one = sum(p for x, p in zip(values, masses) if x >= 1)
QST 101 Slide 11 / 12

## slide 12

LECTURE 03 / DISCRETE RANDOM VARIABLES
Summary
A PMF assigns mass to each possible value.
Compute E[X] and E[X²] by weighting values or their squares by their probabilities.
A binomial variable counts successes in a fixed number of independent trials with
common p.
Next lecture: consider what happens when we repeatedly compute a sample mean.
QST 101 Slide 12 / 12
