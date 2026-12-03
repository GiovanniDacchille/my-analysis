# QST101_Lecture04_Sampling_and_Confidence_Intervals

- Source: `raw/slides/QST101_Lecture04_Sampling_and_Confidence_Intervals.pdf`
- SHA-256: `9E78B0E5F8FE28057A57CE669E7A4727D7D946F7E1F9F9F673E1F8EEC17388E2`
- Pages: 12

## slide 1

QST 101 / LECTURE 04
Sampling Distributions and
Confidence Intervals
Quantify how much a sample mean varies across samples.
Describe the distribution of a mean across repeated random samples.
Build and interpret confidence intervals for a population mean.
Introduction to Probability and Statistical Inference Slide 1 / 12

## slide 2

LECTURE 04 / SAMPLING DISTRIBUTIONS AND CONFIDENCE INTERVALS
Announcements
A normal probability table will be provided in tutorial.
Keep standard errors and margins of error in the original measurement units.
The interval exercises in this lecture give the population standard deviation.
QST 101 Slide 2 / 12

## slide 3

LECTURE 04 / SAMPLING DISTRIBUTIONS AND CONFIDENCE INTERVALS
A Sampling Distribution
The sampling distribution describes the values a statistic would take over repeated
samples of the same size.
The sample mean varies from sample to sample.
For independent observations from a population with mean μ, the sample mean has
expected value μ.
QST 101 Slide 3 / 12

## slide 4

LECTURE 04 / SAMPLING DISTRIBUTIONS AND CONFIDENCE INTERVALS
Standard Error of the Mean
The standard error is the standard deviation of the statistic’s sampling distribution.
For n independent observations from the same population, divide the population SD
by √n.
If you quadruple n, the standard error is cut in half.
Known population standard deviation σ
SE(x̄) = σ / √n
For σ = 8 and n = 16, SE(x̄) = 8 / 4 = 2.
QST 101 Slide 4 / 12

## slide 5

LECTURE 04 / SAMPLING DISTRIBUTIONS AND CONFIDENCE INTERVALS
Normal Sampling Distributions
If the population is normal, the sample mean is normal for any sample size under
independent sampling.
The central limit theorem also gives an approximately normal sampling distribution
for a large independent sample with finite population variance.
Highly skewed populations can require larger samples for a good normal
approximation.
QST 101 Slide 5 / 12

## slide 6

LECTURE 04 / SAMPLING DISTRIBUTIONS AND CONFIDENCE INTERVALS
Standardizing a Sample Mean
Subtract the population mean and divide by the standard error.
Φ(z) is the standard normal probability at or below z. Symmetry gives Φ(−z) = 1 −
Φ(z).
Selected values of Φ(z), where z = (x̄ − μ) / SE
z 1.645 1.800 1.960 2.200 2.400
Φ(z) 0.9500 0.9641 0.9750 0.9861 0.9918
QST 101 Slide 6 / 12

## slide 7

LECTURE 04 / SAMPLING DISTRIBUTIONS AND CONFIDENCE INTERVALS
Confidence Intervals with Known σ
Use an independent random sample with a normal or approximately normal sample
mean.
Center the interval at the observed mean and extend it by one margin of error on
each side.
Use z* = 1.645 for 90%, 1.96 for 95%, or 2.576 for 99% confidence.
Two-sided confidence interval
x̄ ± z* · σ / √n
Margin of error = z* · SE(x̄)
QST 101 Slide 7 / 12

## slide 8

LECTURE 04 / SAMPLING DISTRIBUTIONS AND CONFIDENCE INTERVALS
Building a 95% Confidence Interval
Suppose x̄ = 20, σ = 6, and n = 36.
The standard error is 6 / √36 = 1.
The margin of error is 1.96 × 1 = 1.96.
The interval is (18.04, 21.96).
QST 101 Slide 8 / 12

## slide 9

LECTURE 04 / SAMPLING DISTRIBUTIONS AND CONFIDENCE INTERVALS
What Changes the Width?
The interval width is twice the margin of error.
At fixed n and σ, a higher confidence level uses a larger critical value and a wider
interval.
At fixed confidence and σ, increasing n makes the interval narrower.
Worked comparison
With σ = 6 and 95% confidence, moving from n = 36 to n = 144 reduces the
margin from 1.96 to 0.98.
QST 101 Slide 9 / 12

## slide 10

LECTURE 04 / SAMPLING DISTRIBUTIONS AND CONFIDENCE INTERVALS
Interpreting Confidence
In repeated random samples under the same conditions, about 95% of intervals built
by a 95% procedure contain μ.
The population mean μ is fixed. The endpoints change with the sample.
Once an interval is computed, it either contains μ or it does not.
QST 101 Slide 10 / 12

## slide 11

LECTURE 04 / SAMPLING DISTRIBUTIONS AND CONFIDENCE INTERVALS
Planning for a Target Margin
Choose a confidence level and a maximum margin of error m.
Solve z* · σ / √n ≤ m for n. Round the lower bound up to the next integer if needed.
Check the proposed n meets the target and that n − 1 falls short when n > 1.
Required sample size
n ≥ (z* · σ / m)²
For z* = 1.96, σ = 3, and m = 1, round 34.5744 up to 35.
QST 101 Slide 11 / 12

## slide 12

LECTURE 04 / SAMPLING DISTRIBUTIONS AND CONFIDENCE INTERVALS
Summary
A sampling distribution describes a statistic over repeated samples.
The standard error for a sample mean scales as 1 / √n.
Intervals use a critical value, a standard error, and an observed mean.
Next lecture: test whether a population mean matches a specified benchmark.
QST 101 Slide 12 / 12
