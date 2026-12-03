# QST101_Final_2025

- Source: `raw/exams/QST101_Final_2025.pdf`
- SHA-256: `C479E008341EAFABB162E1D1DEB60727267E0CCD58371979BB90CD12B6D9CDA0`
- Pages: 5

## page 1

QST 101 QUESTION PAPER
2025 Final Exam
Introduction to Probability and
Statistical Inference
Total: 60 points
4 QUESTIONS / 16 SCORED PARTS
Answer every part on separate paper. Show your reasoning for calculations.
A calculator is permitted. You may use Python 3 standard-library syntax for code questions.
Keep intermediate precision. Give exact results or round final decimals to at least three
decimal places where practical.
QST 101 / 2025 Final Exam Page 1 / 5

## page 2

QST 101 / 2025 FINAL EXAM QUESTION PAPER
1. Bookstore checkout
A campus bookstore records payment method, waiting time in minutes, and basket size as
a count of items. Counter A recorded 8 waits with mean 5 minutes. Counter B recorded 12
waits with mean 9 minutes.
(a) (2 points) Classify each of payment method and waiting time as categorical or
quantitative.
(b) (4 points) The Python list waits holds all the original waiting times. Correct the
following expression so it calculates their arithmetic mean.
sum(waits) / (len(waits) - 1)
(c) (6 points) A new waiting time of 14 minutes is recorded at counter A. Calculate the
new mean across all waiting times from the two counters.
(d) (3 points) What does a positive sample covariance between waiting time and basket
size indicate about how the variables vary together?
QST 101 / 2025 Final Exam Page 2 / 5

## page 3

QST 101 / 2025 FINAL EXAM QUESTION PAPER
2. Equipment inspection flags
In an equipment pool, 18% of units have low batteries (event A), 30% need cleaning (event
B), and 8% have both flags. A draw selects one unit from the pool uniformly at random.
(a) (3 points) Find the probability that one unit has at least one of the two flags.
(b) (3 points) Find the probability that one unit has neither flag.
(c) (5 points) Find the probability that one unit has exactly one of the two flags. Show
both disjoint contributions.
(d) (4 points) Three units are drawn independently with replacement. Find the probability
that at least one selected unit has both flags.
QST 101 / 2025 Final Exam Page 3 / 5

## page 4

QST 101 / 2025 FINAL EXAM QUESTION PAPER
3. Valves needing rework
Let X be the number of valves needing rework in a randomly selected small batch. The
table gives its probability mass function, but one entry is missing.
x 0 1 2 3
P(X = x) 0.20 0.35 0.30 ?
(a) (3 points) Find the missing probability mass.
(b) (2 points) Explain what E[X] represents if many batches are selected independently
from this distribution.
(c) (6 points) Compute Var(X), showing both weighted moments used in your calculation.
(d) (4 points) Let p3 be the mass found in (a). What probability does this Python code
compute, and what is its value?
values = [0, 1, 2, 3]
masses = [0.20, 0.35, 0.30, p3]
result = sum(p for x, p in zip(values, masses) if x >= 2)
QST 101 / 2025 Final Exam Page 4 / 5

## page 5

QST 101 / 2025 FINAL EXAM QUESTION PAPER
4. Packaging calibration
An independent random sample of 100 packages has a mean fill of 101.8 g. Fill weights are
normally distributed with known population standard deviation 10 g. The target mean is
100 g, and deviations in either direction matter. You may use Φ(1.80) ≈ 0.9641.
(a) (3 points) State the null and alternative hypotheses for the population mean.
(b) (6 points) Calculate the z statistic and the two-sided p-value. State the test decision at
the 5% significance level in context.
(c) (4 points) Compute the 90% confidence interval for the population mean. Use that
interval to decide whether the two-sided test rejects the target mean at the 10%
significance level.
(d) (2 points) In a separate study, a sample of 14 from a normal population is used for a
one-sample t test of the mean with unknown population standard deviation. How many
degrees of freedom does its reference distribution have?
QST 101 / 2025 Final Exam Page 5 / 5
