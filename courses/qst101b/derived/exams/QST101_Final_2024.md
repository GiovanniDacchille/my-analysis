# QST101_Final_2024

- Source: `raw/exams/QST101_Final_2024.pdf`
- SHA-256: `A3B3FCE2F74AA0646DCEF2DBA5E701994DCBF2776002A03210253D3AD8FBF5CA`
- Pages: 5

## page 1

QST 101 QUESTION PAPER
2024 Final Exam
Introduction to Probability and
Statistical Inference
Total: 60 points
4 QUESTIONS / 16 SCORED PARTS
Answer every part on separate paper. Show your reasoning for calculations.
A calculator is permitted. You may use Python 3 standard-library syntax for code questions.
Keep intermediate precision. Give exact results or round final decimals to at least three
decimal places where practical.
QST 101 / 2024 Final Exam Page 1 / 5

## page 2

QST 101 / 2024 FINAL EXAM QUESTION PAPER
1. Greenhouse seedling heights
A gardener wants to describe the heights of all 120 seedlings in one greenhouse tray. Five
randomly selected seedlings have heights of 7, 9, 10, 10, and 15 cm. In the questions
below, heights is a Python list of those five values.
(a) (3 points) Identify the population and the sample in this study.
(b) (5 points) Calculate the sample variance and sample standard deviation of the five
heights. Show how you obtain the sum of squared deviations.
(c) (3 points) Which two statistics does this Python code print, and what are their values?
from statistics import mean, median
print(median(heights), mean(heights))
(d) (4 points) A calibration correction adds 2 cm to each of the five heights. By how much
do the sample mean and sample variance change?
QST 101 / 2024 Final Exam Page 2 / 5

## page 3

QST 101 / 2024 FINAL EXAM QUESTION PAPER
2. Extra kits at a workshop
Sixty percent of workshop sessions use a supervised station. Of the supervised sessions,
25% request an extra kit. Of the other sessions, 10% request an extra kit.
(a) (2 points) In this setting, state the complement of the event that a session requests an
extra kit.
(b) (3 points) Find the probability that a randomly selected session is supervised and
requests an extra kit.
(c) (6 points) Three sessions are selected independently from sessions with these same
rates. Find the probability that at least one of the three requests an extra kit.
(d) (4 points) Using the overall request probability from (c), determine whether
supervision and requesting an extra kit are independent.
QST 101 / 2024 Final Exam Page 3 / 5

## page 4

QST 101 / 2024 FINAL EXAM QUESTION PAPER
3. Theater entry
Each of six ticket holders independently has probability 0.20 of arriving in the last five
minutes before a performance. Let X be the number of these ticket holders who arrive in
that window.
(a) (3 points) Find the expected value of X.
(b) (5 points) Write Python code using math.comb and a loop or comprehension to
calculate the probability that at most one holder arrives in the window.
(c) (4 points) Find the probability that exactly two of the six ticket holders arrive in the
window.
(d) (3 points) The number of calls to the ticket office in one minute has a Poisson
distribution with mean 0.8. Find the probability of zero calls in a minute.
QST 101 / 2024 Final Exam Page 4 / 5

## page 5

QST 101 / 2024 FINAL EXAM QUESTION PAPER
4. Solar lamp runtime
An independent random sample of 36 solar lamps has a mean runtime of 47.8 hours. Their
runtimes are normally distributed with known population standard deviation 6 hours. The
advertised mean is 50 hours. You may use Φ(2.20) ≈ 0.9861.
(a) (2 points) Find the standard error of the sample mean.
(b) (6 points) At the 5% significance level, test the claim that the population mean
runtime is lower than 50 hours. State the hypotheses, calculate the z statistic and p-value,
and give your conclusion.
(c) (5 points) For a follow-up study with the same population standard deviation, find the
smallest sample size that gives a 95% confidence interval with a margin of error at most
1.5 hours. Verify that one fewer observation fails.
(d) (2 points) Define a Type II error in hypothesis testing.
QST 101 / 2024 Final Exam Page 5 / 5
