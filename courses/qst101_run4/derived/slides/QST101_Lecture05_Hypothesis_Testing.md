# QST101_Lecture05_Hypothesis_Testing

- Source: `raw/slides/QST101_Lecture05_Hypothesis_Testing.pdf`
- SHA-256: `42D721536AB7AC89ED0788CEE4477B64D75C814D3DBE9E7A8AC9C1BE6CE50A65`
- Pages: 12

## slide 1

QST 101 / LECTURE 05
Hypothesis Testing
Use a sample mean to evaluate a population benchmark.
Formulate a hypothesis and compute a p-value.
Make and interpret a test decision for a population mean.
Introduction to Probability and Statistical Inference Slide 1 / 12

## slide 2

LECTURE 05 / HYPOTHESIS TESTING
Announcements
The review session will include one-sided and two-sided setups.
On the final, state the direction before calculating the p-value.
Explicitly link your test decision to the context of the question.
QST 101 Slide 2 / 12

## slide 3

LECTURE 05 / HYPOTHESIS TESTING
Null and Alternative Hypotheses
State the hypotheses about the population mean μ.
For a mean benchmark μ₀, use the null hypothesis H₀: μ = μ₀.
Use H₁: μ < μ₀ or μ > μ₀ for a directional question, or H₁: μ ≠ μ₀ when deviations in
either direction matter.
QST 101 Slide 3 / 12

## slide 4

LECTURE 05 / HYPOTHESIS TESTING
The One-Sample z Statistic
With known σ, use an independent random sample and a normal or approximately
normal sample mean.
Measure the observed distance from μ₀ in standard-error units.
Under H₀, the test statistic follows a standard normal distribution, exactly or
approximately under these conditions.
Test statistic
z = (x̄ − μ₀) / (σ / √n)
QST 101 Slide 4 / 12

## slide 5

LECTURE 05 / HYPOTHESIS TESTING
What Is a p-Value?
Assume the null hypothesis is true.
The p-value is the probability of a statistic at least as extreme as the observed one, in
the direction or directions specified by H₁.
A smaller p-value indicates stronger evidence against H₀.
QST 101 Slide 5 / 12

## slide 6

LECTURE 05 / HYPOTHESIS TESTING
Choosing the Tail
Use a left tail when H₁ says the mean is lower than the benchmark.
Use a right tail when H₁ says the mean is higher.
Use both tails for a difference in either direction.
p-values from the standard normal CDF
Lower tail: p = Φ(z)
Upper tail: p = 1 − Φ(z)
Two-sided: p = 2[1 − Φ(|z|)]
QST 101 Slide 6 / 12

## slide 7

LECTURE 05 / HYPOTHESIS TESTING
Decision at Significance Level α
Choose α before examining the results.
Use the course rule: reject H₀ when p < α. Otherwise, fail to reject H₀.
When you reject, report evidence for the alternative in context.
When you fail to reject, report insufficient evidence for the alternative.
QST 101 Slide 7 / 12

## slide 8

LECTURE 05 / HYPOTHESIS TESTING
Worked Two-Sided Test
Test H₀: μ = 100 against H₁: μ ≠ 100 at α = 0.05.
For x̄ = 104, σ = 10, and n = 25, SE = 2 and z = (104 − 100) / 2 = 2.
With Φ(2) ≈ 0.9772, p = 2(1 − 0.9772) ≈ 0.0456.
Reject H₀. The sample gives evidence that the mean differs from 100.
QST 101 Slide 8 / 12

## slide 9

LECTURE 05 / HYPOTHESIS TESTING
Type I Error
A Type I error occurs if a test rejects a true null hypothesis.
The significance level α controls the long-run rate of Type I errors when the null holds.
Context example
For H₀: μ = 100, a Type I error is concluding the mean differs from 100 when μ
really equals 100.
QST 101 Slide 9 / 12

## slide 10

LECTURE 05 / HYPOTHESIS TESTING
Statistical and Practical Significance
A small p-value gives evidence that the population mean differs from the benchmark.
Compare the estimated difference with a difference that matters in the application.
Large samples can make even small differences statistically significant.
QST 101 Slide 10 / 12

## slide 11

LECTURE 05 / HYPOTHESIS TESTING
Intervals and Two-Sided Tests
Use the two-sided (1 − α) confidence interval built with the same standard error as
the test.
Reject H₀: μ = μ₀ at level α if μ₀ falls outside that interval.
If μ₀ falls inside or at an endpoint, fail to reject under the course rule.
Example
If the 95% interval is (100.08, 107.92), it excludes 100. Reject μ = 100 in a
two-sided test at 5%.
QST 101 Slide 11 / 12

## slide 12

LECTURE 05 / HYPOTHESIS TESTING
Summary
Write the null and alternative about the population mean.
Compute the z statistic and use the tail or tails specified by H₁.
Compare the p-value with the chosen level and state the conclusion in context.
A matching confidence interval gives the same two-sided decision.
QST 101 Slide 12 / 12
