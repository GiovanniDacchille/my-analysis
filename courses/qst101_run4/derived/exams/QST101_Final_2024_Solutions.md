# QST101_Final_2024_Solutions

- Source: `raw/exams/QST101_Final_2024_Solutions.pdf`
- SHA-256: `F297F64CCF399B8C7FEA1B9D1CB77E194D3240DFCDA87DD5552ED10140A10F80`
- Pages: 5

## page 1

QST 101 SOLUTIONS
2024 Final Exam
Introduction to Probability and
Statistical Inference
Total: 60 points
4 QUESTIONS / 16 SCORED PARTS
A worked answer follows each scored part.
QST 101 / 2024 Final Exam Page 1 / 5

## page 2

QST 101 / 2024 FINAL EXAM SOLUTIONS
1. Greenhouse seedling heights
A gardener wants to describe the heights of all 120 seedlings in one greenhouse tray. Five
randomly selected seedlings have heights of 7, 9, 10, 10, and 15 cm. In the questions
below, heights is a Python list of those five values.
(a) (3 points) Identify the population and the sample in this study.
Answer: The population is all 120 seedlings in the tray. The sample is the five seedlings
selected and measured.
(b) (5 points) Calculate the sample variance and sample standard deviation of the five
heights. Show how you obtain the sum of squared deviations.
Answer: The mean is 51/5 = 10.2 cm. The squared deviations sum to 10.24 + 1.44 + 0.04
+ 0.04 + 23.04 = 34.8. The sample variance is 34.8/4 = 8.7 cm² and the sample standard
deviation is √8.7 ≈ 2.950 cm.
(c) (3 points) Which two statistics does this Python code print, and what are their values?
from statistics import mean, median
print(median(heights), mean(heights))
Answer: It prints the median (10) followed by the mean (10.2).
(d) (4 points) A calibration correction adds 2 cm to each of the five heights. By how much
do the sample mean and sample variance change?
Answer: The sample mean increases by 2 cm. The sample variance changes by 0 cm²
because the deviations from the mean stay the same.
QST 101 / 2024 Final Exam Page 2 / 5

## page 3

QST 101 / 2024 FINAL EXAM SOLUTIONS
2. Extra kits at a workshop
Sixty percent of workshop sessions use a supervised station. Of the supervised sessions,
25% request an extra kit. Of the other sessions, 10% request an extra kit.
(a) (2 points) In this setting, state the complement of the event that a session requests an
extra kit.
Answer: The session does not request an extra kit.
(b) (3 points) Find the probability that a randomly selected session is supervised and
requests an extra kit.
Answer: Multiply the supervised fraction by the conditional request rate: 0.60 × 0.25 =
0.15.
(c) (6 points) Three sessions are selected independently from sessions with these same
rates. Find the probability that at least one of the three requests an extra kit.
Answer: A session requests an extra kit with probability 0.60(0.25) + 0.40(0.10) = 0.19. All
three have no request with probability 0.81³, so the requested probability is 1 − 0.81³ =
0.468559.
(d) (4 points) Using the overall request probability from (c), determine whether
supervision and requesting an extra kit are independent.
Answer: P(request | supervised) = 0.25 and P(request) = 0.19. The probabilities differ, so
the events are dependent.
QST 101 / 2024 Final Exam Page 3 / 5

## page 4

QST 101 / 2024 FINAL EXAM SOLUTIONS
3. Theater entry
Each of six ticket holders independently has probability 0.20 of arriving in the last five
minutes before a performance. Let X be the number of these ticket holders who arrive in
that window.
(a) (3 points) Find the expected value of X.
Answer: E[X] = n p = 6 × 0.20 = 1.2 ticket holders.
(b) (5 points) Write Python code using math.comb and a loop or comprehension to
calculate the probability that at most one holder arrives in the window.
Answer: Sum the terms for k = 0 and k = 1 to get 0.65536.
from math import comb
probability = sum(comb(6, k) * 0.20**k * 0.80**(6 - k)
for k in range(2))
(c) (4 points) Find the probability that exactly two of the six ticket holders arrive in the
window.
Answer: P(X = 2) = C(6, 2)(0.20)²(0.80)⁴ = 15(0.20)²(0.80)⁴ = 0.24576.
(d) (3 points) The number of calls to the ticket office in one minute has a Poisson
distribution with mean 0.8. Find the probability of zero calls in a minute.
Answer: For a Poisson count with mean λ = 0.8, P(X = 0) = e^(−0.8) ≈ 0.4493.
QST 101 / 2024 Final Exam Page 4 / 5

## page 5

QST 101 / 2024 FINAL EXAM SOLUTIONS
4. Solar lamp runtime
An independent random sample of 36 solar lamps has a mean runtime of 47.8 hours. Their
runtimes are normally distributed with known population standard deviation 6 hours. The
advertised mean is 50 hours. You may use Φ(2.20) ≈ 0.9861.
(a) (2 points) Find the standard error of the sample mean.
Answer: SE = 6/√36 = 1 hour.
(b) (6 points) At the 5% significance level, test the claim that the population mean
runtime is lower than 50 hours. State the hypotheses, calculate the z statistic and p-value,
and give your conclusion.
Answer: H₀: μ = 50 hours. H₁: μ < 50 hours. The statistic is z = (47.8 − 50)/1 = −2.20. The
lower-tail p-value is Φ(−2.20) ≈ 1 − 0.9861 = 0.0139. Reject H₀. The data support a mean
runtime below 50 hours.
(c) (5 points) For a follow-up study with the same population standard deviation, find the
smallest sample size that gives a 95% confidence interval with a margin of error at most
1.5 hours. Verify that one fewer observation fails.
Answer: The bound is n ≥ (1.96 × 6/1.5)² = 61.4656, so use 62 lamps. The margin is
11.76/√62 ≈ 1.4935 hours, while at n = 61 it is about 1.5057 hours.
(d) (2 points) Define a Type II error in hypothesis testing.
Answer: A Type II error occurs when a test fails to reject the null hypothesis even though
the null hypothesis is false.
QST 101 / 2024 Final Exam Page 5 / 5
