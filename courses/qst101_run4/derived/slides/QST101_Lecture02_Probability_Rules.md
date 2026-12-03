# QST101_Lecture02_Probability_Rules

- Source: `raw/slides/QST101_Lecture02_Probability_Rules.pdf`
- SHA-256: `63CD5DED2E37CE746EDA476AD64BCDBB81B299AC9AB7785B7B0C0217D3EA80A5`
- Pages: 12

## slide 1

QST 101 / LECTURE 02
Probability Rules
Combine events and update probabilities when new information arrives.
Represent events using complements, intersections, and unions.
Use conditional probabilities to handle information and sequential draws.
Introduction to Probability and Statistical Inference Slide 1 / 12

## slide 2

LECTURE 02 / PROBABILITY RULES
Announcements
Bring your descriptive-statistics exercise to the tutorial.
For this week’s problems, label the events before computing.
Keep fractions or full decimal precision until the final answer.
QST 101 Slide 2 / 12

## slide 3

LECTURE 02 / PROBABILITY RULES
Outcomes and Events
An outcome is one possible result of a random procedure.
The sample space is the set of all possible outcomes.
An event is a set of outcomes. Its probability is between 0 and 1.
For equally likely outcomes, divide favorable outcomes by all possible outcomes.
QST 101 Slide 3 / 12

## slide 4

LECTURE 02 / PROBABILITY RULES
Complements
The complement Aᶜ contains exactly the outcomes in which A does not occur.
The probabilities of an event and its complement sum to 1.
Complement rule
P(Aᶜ) = 1 − P(A)
If 30% of forms are incomplete, 70% are complete.
QST 101 Slide 4 / 12

## slide 5

LECTURE 02 / PROBABILITY RULES
Intersections and Unions
A ∩ B means both A and B occur. A ∪ B means at least one occurs.
The addition rule subtracts the overlap counted in both P(A) and P(B).
To get A only, subtract P(A ∩ B) from P(A). The A-only and B-only events are disjoint.
Addition rule
P(A ∪ B) = P(A) + P(B) − P(A ∩ B)
QST 101 Slide 5 / 12

## slide 6

LECTURE 02 / PROBABILITY RULES
Reading a Two-Way Table
A cell gives a joint count. Divide it by the grand total to get a joint probability.
A row total or column total gives a marginal count.
Sixty lockers classified by location and use
Location In use Empty Total
Indoor 18 12 30
Outdoor 10 20 30
Total 28 32 60
QST 101 Slide 6 / 12

## slide 7

LECTURE 02 / PROBABILITY RULES
Conditional Probability
Given B, restrict attention to outcomes in B.
In a two-way table, divide the joint count by the total for the group named after
“given.”
Conditioning and multiplication, for P(B) > 0
P(A | B) = P(A ∩ B) / P(B)
P(A ∩ B) = P(B) · P(A | B)
For the locker table, P(in use | indoor) = 18 / 30 = 0.60.
QST 101 Slide 7 / 12

## slide 8

LECTURE 02 / PROBABILITY RULES
Independence
Two events are independent if knowing one occurred leaves the probability of the
other unchanged.
For P(B) > 0, compare P(A | B) with P(A).
Equivalent product rule
P(A ∩ B) = P(A) · P(B) for independent events.
In the locker table, 18 / 30 differs from 28 / 60, so use and location are
dependent.
QST 101 Slide 8 / 12

## slide 9

LECTURE 02 / PROBABILITY RULES
Draws Without Replacement
Update the available counts after the first observation is removed.
Multiply the first-draw probability by the second-draw probability conditional on the
first result.
Worked example
A box contains 5 blue and 3 green tokens. Draw two in order without
replacement.
P(both blue) = (5 / 8) × (4 / 7) = 5 / 14.
QST 101 Slide 9 / 12

## slide 10

LECTURE 02 / PROBABILITY RULES
Adding Disjoint Branches
Split the population into two disjoint groups that together include every unit.
Multiply each group’s probability by the conditional event probability in that group.
Add the two joint probabilities to get the overall probability.
Worked example
Forty percent of users are new. Alerts occur for 50% of new users and 20% of
other users.
P(alert) = 0.40 × 0.50 + 0.60 × 0.20 = 0.32.
QST 101 Slide 10 / 12

## slide 11

LECTURE 02 / PROBABILITY RULES
At Least One in Independent Trials
The complement of at least one occurrence is zero occurrences.
For n independent trials with event probability p each, multiply the n probabilities of
no occurrence.
At least one
P(at least one) = 1 − (1 − p)ⁿ
For three independent trials with p = 0.20, this is 1 − 0.80³ = 0.488.
QST 101 Slide 11 / 12

## slide 12

LECTURE 02 / PROBABILITY RULES
Summary
Use the complement rule for none or at least one.
Use intersections for joint events and conditionals for restricted groups.
Check independence before multiplying marginal probabilities.
Next lecture: assign probabilities to numerical outcomes.
QST 101 Slide 12 / 12
