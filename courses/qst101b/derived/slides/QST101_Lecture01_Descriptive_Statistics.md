# QST101_Lecture01_Descriptive_Statistics

- Source: `raw/slides/QST101_Lecture01_Descriptive_Statistics.pdf`
- SHA-256: `EAAAA054ECB8C6C2CE9773F482234B0D21EF630D9457615C0CA671AA726718F6`
- Pages: 12

## slide 1

QST 101 / LECTURE 01
Descriptive Statistics
Describe a sample using its center and spread.
Identify the population, sample, and variables.
Summarize numerical observations and compare distributions.
Introduction to Probability and Statistical Inference Slide 1 / 12

## slide 2

LECTURE 01 / DESCRIPTIVE STATISTICS
Announcements
Bring a calculator or a Python notebook to the first tutorial.
The first practice set uses the center and spread of small samples.
Show intermediate values and keep units in your answers.
QST 101 Slide 2 / 12

## slide 3

LECTURE 01 / DESCRIPTIVE STATISTICS
Populations, Samples, and Statistics
A population is the full collection of units of interest.
A sample is the subset of units observed.
A parameter is a numerical summary of the population.
A statistic is a numerical summary computed from sample data.
Example
For a survey of 30 commuters at a college, the population can be all commuters
at the college.
The mean travel time of the 30 surveyed commuters is a statistic.
QST 101 Slide 3 / 12

## slide 4

LECTURE 01 / DESCRIPTIVE STATISTICS
Variables and Frequency Tables
A categorical variable records group membership, such as a transport mode.
A quantitative variable measures a numeric amount, such as travel time in minutes.
A frequency table counts the observations in each category.
Travel to campus
Mode Walk Bus Train Total
Frequency 8 12 5 25
QST 101 Slide 4 / 12

## slide 5

LECTURE 01 / DESCRIPTIVE STATISTICS
The Arithmetic Mean
Add the observed values and divide by the number of observations.
The mean has the same units as the observations.
To combine groups, recover each group’s sum as its size times its mean. Add the
sums and divide by the combined size.
Sample mean
x̄ = (x₁ + ⋯ + xₙ) / n
For 3, 5, and 10 minutes, x̄ = 18 / 3 = 6 minutes.
QST 101 Slide 5 / 12

## slide 6

LECTURE 01 / DESCRIPTIVE STATISTICS
The Median
Sort the observations from smallest to largest, keeping repeated values.
With odd n, take the middle observation.
With even n, average the two middle observations.
Worked example
For 2, 4, 7, 9, the two middle values are 4 and 7.
The median is (4 + 7) / 2 = 5.5.
QST 101 Slide 6 / 12

## slide 7

LECTURE 01 / DESCRIPTIVE STATISTICS
Range and Sample Variance
Range is the largest observation minus the smallest.
For sample variance, subtract the mean from each value and square each deviation.
Add the squared deviations and divide by n − 1. Sample variance is measured in
squared units.
Sample variance for n > 1
s² = Σ(xᵢ − x̄)² / (n − 1)
QST 101 Slide 7 / 12

## slide 8

LECTURE 01 / DESCRIPTIVE STATISTICS
Sample Standard Deviation
Take the square root of the sample variance.
The standard deviation uses the original units of the observations.
Worked example for the sample 2, 4, 6 (mean 4)
Observation 2 4 6
Squared deviation 4 0 4
Sample variance 8 / (3 − 1) = 4
Sample SD √4 = 2
QST 101 Slide 8 / 12

## slide 9

LECTURE 01 / DESCRIPTIVE STATISTICS
Sensitivity to an Extreme Value
The mean uses the magnitudes of all the observations.
The median depends on rank and is less sensitive to an extreme observation.
Worked comparison
Sample Mean Median
2, 4, 6, 8, 10 6 6
2, 4, 6, 8, 30 10 6
QST 101 Slide 9 / 12

## slide 10

LECTURE 01 / DESCRIPTIVE STATISTICS
Descriptive Statistics in Python
Use the standard library for mean, median, and sample standard deviation.
For the mean, sum(values) / len(values) gives the same result as mean(values).
Python 3
from statistics import mean, median, stdev
values = [2, 4, 6]
print(mean(values), median(values)) # 4 4
print(stdev(values)) # 2.0
QST 101 Slide 10 / 12

## slide 11

LECTURE 01 / DESCRIPTIVE STATISTICS
Comparing and Shifting Distributions
Compare center using a mean or median, and spread using a variance or standard
deviation.
Adding the same constant to every observation shifts the mean and median by that
constant.
Every deviation from the mean stays the same, so the sample variance and standard
deviation stay the same.
Worked example
Shift 2, 4, 6 to 7, 9, 11. The mean shifts from 4 to 9 and the sample variance is 4
in both samples.
QST 101 Slide 11 / 12

## slide 12

LECTURE 01 / DESCRIPTIVE STATISTICS
Summary
A statistic describes a sample. A parameter describes a population.
Mean and median capture center, while variance and standard deviation capture
spread.
Check units and sensitivity to extreme observations.
Next lecture: use probabilities to describe uncertainty.
QST 101 Slide 12 / 12
