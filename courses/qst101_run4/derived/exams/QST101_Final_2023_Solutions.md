# QST101_Final_2023_Solutions

- Source: `raw/exams/QST101_Final_2023_Solutions.pdf`
- SHA-256: `CA9629C49FC3C2DFF0EC70AC1D1E4A24B4A364ABEB70DFBB09FD0FEA6D46393D`
- Pages: 5

## page 1

QST 101 SOLUTIONS
2023 Final Exam
Introduction to Probability and
Statistical Inference
Total: 60 points
4 QUESTIONS / 16 SCORED PARTS
A worked answer follows each scored part.
QST 101 / 2023 Final Exam Page 1 / 5

## page 2

QST 101 / 2023 FINAL EXAM SOLUTIONS
1. Library callback times
A campus library records the following callback times, in minutes, for six sampled requests:
2, 4, 4, 6, 9, 11.
(a) (2 points) Define a sample statistic.
Answer: A sample statistic is a numerical summary computed from the observed sample.
(b) (3 points) Write Python code that takes the six times as a list and prints the mean and
median using the statistics module.
Answer: This prints 6 and 5.0, in that order.
from statistics import mean, median
times = [2, 4, 4, 6, 9, 11]
print(mean(times), median(times))
(c) (7 points) The last time was entered incorrectly. Replace 11 with 23, calculate the
change in the mean and median, and explain why the changes differ.
Answer: The mean rises by 12/6 = 2 minutes, from 6 to 8. The middle values are still 4 and
6, so the median stays at 5. The mean uses all magnitudes, while the median depends on
rank.
(d) (3 points) Find the mode of the original six callback times.
Answer: The mode is 4 minutes, the most frequently observed time. It occurs twice.
QST 101 / 2023 Final Exam Page 2 / 5

## page 3

QST 101 / 2023 FINAL EXAM SOLUTIONS
2. Campus travel survey
A survey classifies 80 volunteers by their usual travel mode and whether they have a
transit pass. A single volunteer is chosen uniformly at random unless stated otherwise.
Usual travel mode Pass No pass
Cycles 18 12
Does not cycle 22 28
(a) (3 points) Find the probability that the chosen volunteer usually cycles and has a
transit pass.
Answer: The joint count is 18 and the grand total is 80, so the probability is 18/80 = 0.225.
(b) (3 points) Find the probability that the chosen volunteer usually cycles, given that
they have a transit pass.
Answer: There are 18 + 22 = 40 pass holders and 18 of them cycle, so the conditional
probability is 18/40 = 0.45.
(c) (5 points) Use the product rule to determine whether usually cycling and having a
transit pass are independent. Compare the joint probability with the product of the two
marginal probabilities.
Answer: P(cycles) = (18 + 12)/80 = 0.375 and P(pass) = (18 + 22)/80 = 0.50. Their
product is 0.1875, while the joint probability is 18/80 = 0.225. The events are dependent.
(d) (4 points) Two volunteers are chosen uniformly at random without replacement. Find
the probability that both usually cycle.
Answer: There are 30 cyclists among 80 volunteers. After drawing one cyclist there are 29
among the remaining 79. Multiply to get (30/80) × (29/79) ≈ 0.13766.
QST 101 / 2023 Final Exam Page 3 / 5

## page 4

QST 101 / 2023 FINAL EXAM SOLUTIONS
3. Help desk chat requests
Each of four independent help desk chats has probability 0.25 of requesting a follow-up. Let
X count the chats that request a follow-up.
(a) (3 points) State the conditions for modeling a count of successes with a binomial
distribution.
Answer: Fix the number of trials in advance. Each trial has two outcomes, the trials are
independent, and they all have the same success probability.
(b) (3 points) Write Python code using math.comb that calculates P(X = 2).
Answer: The expression gives 0.2109375.
from math import comb
probability = comb(4, 2) * 0.25**2 * 0.75**2
(c) (6 points) Calculate P(X ≥ 2) using the complement. Show which binomial terms you
need.
Answer: P(X = 0) = 0.75⁴ = 0.31640625 and P(X = 1) = 4(0.25)(0.75³) = 0.421875.
Subtract their sum from 1 to get 0.26171875.
(d) (3 points) In a longer stream with the same independent chat model, let T be the
position of the first chat requesting a follow-up, counting the first chat as position 1. Under
a geometric model, find E[T].
Answer: For a geometric count including the successful trial, E[T] = 1/p = 1/0.25 = 4 chats.
QST 101 / 2023 Final Exam Page 4 / 5

## page 5

QST 101 / 2023 FINAL EXAM SOLUTIONS
4. Calibration of a liquid dispenser
An independent random sample of 64 fills has a mean volume of 51.2 mL. Fill volumes are
normally distributed with known population standard deviation 4 mL. The target mean is 50
mL. You may use Φ(2.40) ≈ 0.9918.
(a) (3 points) Find the standard error of the sample mean.
Answer: SE = 4/√64 = 0.5 mL.
(b) (4 points) Using the standard error from (a), compute a 95% confidence interval for
the population mean.
Answer: The margin is 1.96 × 0.5 = 0.98 mL. The interval is (50.22, 52.18) mL.
(c) (6 points) Test whether the population mean differs from 50 mL at the 5% significance
level. State the hypotheses, calculate the z statistic and p-value, and give your conclusion.
Answer: H₀: μ = 50 mL. H₁: μ ≠ 50 mL. The statistic is z = (51.2 − 50)/0.5 = 2.40. The
two-sided p-value is 2(1 − 0.9918) = 0.0164. Reject H₀. There is evidence that the mean fill
differs from 50 mL.
(d) (2 points) Explain what 95% confidence means in terms of repeated sampling.
Answer: If the same sampling procedure and interval method were repeated, about 95% of
the resulting intervals would contain the fixed population mean.
QST 101 / 2023 Final Exam Page 5 / 5
