# QST101_Final_2025_Solutions

- Source: `raw/exams/QST101_Final_2025_Solutions.pdf`
- SHA-256: `787625E41BF46485F89ED963012C11C9735AB430013DC068B68A31C1930C97D2`
- Pages: 5

## page 1

QST 101 SOLUTIONS
2025 Final Exam
Introduction to Probability and
Statistical Inference
Total: 60 points
4 QUESTIONS / 16 SCORED PARTS
A worked answer follows each scored part.
QST 101 / 2025 Final Exam Page 1 / 5

## page 2

QST 101 / 2025 FINAL EXAM SOLUTIONS
1. Bookstore checkout
A campus bookstore records payment method, waiting time in minutes, and basket size as
a count of items. Counter A recorded 8 waits with mean 5 minutes. Counter B recorded 12
waits with mean 9 minutes.
(a) (2 points) Classify each of payment method and waiting time as categorical or
quantitative.
Answer: Payment method is categorical. Waiting time in minutes is quantitative.
(b) (4 points) The Python list waits holds all the original waiting times. Correct the
following expression so it calculates their arithmetic mean.
sum(waits) / (len(waits) - 1)
Answer: Divide by the full number of observations.
sum(waits) / len(waits)
(c) (6 points) A new waiting time of 14 minutes is recorded at counter A. Calculate the
new mean across all waiting times from the two counters.
Answer: The original sums are 8 × 5 = 40 and 12 × 9 = 108 minutes. Including the new
wait gives 162 minutes across 8 + 12 + 1 = 21 observations. The new combined mean is
162/21 ≈ 7.714 minutes.
(d) (3 points) What does a positive sample covariance between waiting time and basket
size indicate about how the variables vary together?
Answer: Larger baskets tend to be associated with longer waits, and smaller baskets with
shorter waits. The products of paired deviations from their means average to a positive
value.
QST 101 / 2025 Final Exam Page 2 / 5

## page 3

QST 101 / 2025 FINAL EXAM SOLUTIONS
2. Equipment inspection flags
In an equipment pool, 18% of units have low batteries (event A), 30% need cleaning (event
B), and 8% have both flags. A draw selects one unit from the pool uniformly at random.
(a) (3 points) Find the probability that one unit has at least one of the two flags.
Answer: P(A ∪ B) = 0.18 + 0.30 − 0.08 = 0.40.
(b) (3 points) Find the probability that one unit has neither flag.
Answer: Take the complement of having at least one flag: 1 − 0.40 = 0.60.
(c) (5 points) Find the probability that one unit has exactly one of the two flags. Show
both disjoint contributions.
Answer: Low battery only contributes 0.18 − 0.08 = 0.10. Cleaning only contributes 0.30 −
0.08 = 0.22. Add the disjoint probabilities to get 0.32.
(d) (4 points) Three units are drawn independently with replacement. Find the probability
that at least one selected unit has both flags.
Answer: The chance of both flags on one draw is 0.08. The probability of at least one such
draw is 1 − (1 − 0.08)³ = 0.221312.
QST 101 / 2025 Final Exam Page 3 / 5

## page 4

QST 101 / 2025 FINAL EXAM SOLUTIONS
3. Valves needing rework
Let X be the number of valves needing rework in a randomly selected small batch. The
table gives its probability mass function, but one entry is missing.
x 0 1 2 3
P(X = x) 0.20 0.35 0.30 ?
(a) (3 points) Find the missing probability mass.
Answer: P(X = 3) = 1 − (0.20 + 0.35 + 0.30) = 0.15.
(b) (2 points) Explain what E[X] represents if many batches are selected independently
from this distribution.
Answer: E[X] is the long-run average number of valves needing rework per batch.
(c) (6 points) Compute Var(X), showing both weighted moments used in your calculation.
Answer: E[X] = 1(0.35) + 2(0.30) + 3(0.15) = 1.40. E[X²] = 1²(0.35) + 2²(0.30) + 3²(0.15)
= 2.90. The variance is 2.90 − 1.40² = 0.94.
(d) (4 points) Let p3 be the mass found in (a). What probability does this Python code
compute, and what is its value?
values = [0, 1, 2, 3]
masses = [0.20, 0.35, 0.30, p3]
result = sum(p for x, p in zip(values, masses) if x >= 2)
Answer: The code adds the masses for values 2 and 3. It computes P(X ≥ 2) = 0.30 + 0.15
= 0.45, up to usual floating-point rounding.
QST 101 / 2025 Final Exam Page 4 / 5

## page 5

QST 101 / 2025 FINAL EXAM SOLUTIONS
4. Packaging calibration
An independent random sample of 100 packages has a mean fill of 101.8 g. Fill weights are
normally distributed with known population standard deviation 10 g. The target mean is
100 g, and deviations in either direction matter. You may use Φ(1.80) ≈ 0.9641.
(a) (3 points) State the null and alternative hypotheses for the population mean.
Answer: H₀: μ = 100 g. H₁: μ ≠ 100 g.
(b) (6 points) Calculate the z statistic and the two-sided p-value. State the test decision at
the 5% significance level in context.
Answer: SE = 10/√100 = 1 g and z = (101.8 − 100)/1 = 1.80. The p-value is 2(1 − 0.9641)
= 0.0718. Fail to reject H₀. At the 5% level the sample does not give enough evidence that
the mean differs from 100 g.
(c) (4 points) Compute the 90% confidence interval for the population mean. Use that
interval to decide whether the two-sided test rejects the target mean at the 10%
significance level.
Answer: The margin is 1.645 × 1 = 1.645 g. The interval is (100.155, 103.445) g. It
excludes 100 g, so the matching two-sided test rejects H₀ at the 10% level.
(d) (2 points) In a separate study, a sample of 14 from a normal population is used for a
one-sample t test of the mean with unknown population standard deviation. How many
degrees of freedom does its reference distribution have?
Answer: The one-sample t test uses n − 1 = 14 − 1 = 13 degrees of freedom.
QST 101 / 2025 Final Exam Page 5 / 5
