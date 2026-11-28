# [D100 F25] Lec 19 - Parameter Inference and the Bootstrap

- Source: `data/raw/data100/slides/[D100 F25] Lec 19 - Parameter Inference and the Bootstrap.pdf`
- SHA-256: `47BACC9131DF6490FDEE148A87ECE28E0F55C2F453DBB802787816EDD4F3BF91`
- Pages: 52

## slide 1

1897027
Join at slido.com
#1897027
Click Present with Slido or install our Chrome extension to display joining
ⓘ
instructions for participants while presenting.

## slide 2

1897027
LECTURE 19
Parameter Inference and the
Bootstrap
Bias-Variance Tradeoff, regression coefficients
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
2

## slide 3

Announcements
Midterm 2 Session Assignments have been sent out via email 1897027
Midterm 2 Logistics post will be out tomorrow
Lab 9 due tomorrow
Homework 6 due Friday
● Two part assignment (Coding + Math)
3

## slide 4

Mid-semester feedback
Thanks to all who completed the mid-semester feedback form. 1897027
Lectures: 15% say too fast, 8% say too slow. We embrace the diversity of backgrounds!
Midterm 1: 77% say fair or easy. 26% say unexpected. New format → Growing pains
AI-assisted grading: 85% are in support. This was higher than I expected.
Big reveal: We ran a randomized experiment with the survey. Relevant to today's lecture.
10% strongly support AI-assisted grading → When we mention tutoring, it goes up to 20% !
4

## slide 5

1897027
• Creating parallel universes
• Prediction versus Inference
• Regression inference
• Collinearity (Time permitting!) We didn't
make it ☹ moved to appendix and won't
be tested!
Today’s Roadmap
Lecture 19, Data 100 Fall 2025
5

## slide 6

1897027
• Creating parallel universes
• Prediction versus Inference
• Regression inference
Creating parallel
• Collinearity (Appendix)
universes
Lecture 19, Data 100 Fall 2025
6

## slide 7

A familiar approach: Estimate the true mean with a sample mean
Warehouse with all 32,000 heights of Berkeley
1897027
undergrads on slips of paper (a population):
i.i.d. random sample of 100 heights:
X , X , . . . X
1 2 100
Sample mean is 68.1 inches.
= 68.1 inches
Our "best guess" for the population
mean is 68.1 inches.
Harder Q: How do we know if 68.1
inches is a "good" estimate?
Possible distributions of the raw data 7

## slide 8

Thinking about a sample we could have observed
Warehouse with all 32,000 heights of Berkeley
Our universe (Observed sample): 1897027
undergrads on slips of paper (a population):
i.i.d. random sample of 100 heights:
X , X , . . . X
1 2 100
Sample mean is 68.1 inches.
= 68.1 inches
A parallel universe (An unobserved sample):
i.i.d. random sample of 100 heights:
X , X , . . . X
1 2 100
Sample mean is 69.2 inches.
= 69.2 inches
Possible distributions of the raw data 8 8

## slide 9

There are many possible samples we could have observed!
Warehouse with all 32,000 heights of Berkeley
There are (effectively) infinite possible 1897027
undergrads on slips of paper (a population):
samples of size 100 we could have drawn!
But, we observe just one sample.
= 68.1 inches
🐘 Elephant in the room: If we can't
observe paralle l u niverses, how can we
say anything about the variability of our
sample mean estimator?
Possible distributions of the raw data 9

## slide 10

Bootstrapping ( Data 8 ) from a bag of M&Ms
Observed bag of M&Ms: Proportion primary-colored is 9/18 1897027
🔴 🔵 🟡 🟠 🟢 🟤 🔴 🔵 🟡 🟠 🟢 🟤 🔴 🔵 🟡 🟠 🟢 🟤
Randomly sample
with replacement
Synthetic bag 1: Proportion primary-colored is 7/18
10,000
🟠 🟡 🟢 🟡 🔵 🟤 🟡 🟤 🟠 🔵 🔴 🔴 🟢 🟢 🟢 🟢 🟢 🟤
synthetic
parallel
Synthetic bag 2: Proportion primary-colored is 11/18
universes!
🟤 🟤 🟢 🔵 🟠 🔴 🟡 🟠 🔵 🔵 🔴 🔴 🔴 🔵 🟠 🟡 🟠 🔴
. . .
Synthetic bag 10,000: Proportion primary-colored is 11/18
🔵 🟡 🟤 🔵 🔵 🟤 🔵 🟡 🟤 🟤 🔵 🟢 🟡 🔵 🟢 🟡 🔴 🟤
10

## slide 11

The Bootstrap ( Data 8 ): Constructing synthetic parallel universes
1897027
Big assumption: The distribution of our
sample data resembles the unknown
Real "best guess"
population distribution. Randomly resample
with replacement
= 68.1 inches
(i.e., allow duplicates)
Our i.i.d. random sample of 100
heights: X , X , . . . X
1 2 100
Synthetic
"best guess"
Synthetic
"best guess"
Synthetic
"best guess"
11
We can't sample again from the population!

## slide 12

The Bootstrap ( Data 8 ): We're not limited to the sample mean!
1897027
Big assumption: The distribution of our
sample data resembles the unknown
Real "best guess"
population distribution. Randomly resample
with replacement
(i.e., allow duplicates)
An i.i.d. random sample of size n:
X , X , . . . X
1 2 n
Synthetic
"best guess"
𝜽 is a property of the population
distribution. For example, the true Synthetic
mean 𝜇, the median, 75th percentile, … "best guess"
is an estimator of 𝜽 calculated with a
sample of size n.
Synthetic
For example, is an estimator of 𝜇.
"best guess"
12

## slide 13

Data 8 Review: Bootstrapping
1897027
How do we communicate the uncertainty of our best guess
of the average height of UC Berkeley undergraduates?
Demo
lec19.ipynb Note: Lots of today's content is presented and explained
thoroughly in the demos, so be sure to work through the
demos in addition to the slides!
13

## slide 14

H
o
w
to D
o
c n
h o
a
n t 1897027
g e
e d
it
th
e
d
e
s
ig
n
In what situations might the bootstrap do
a bad job of simulating the uncertainty
around our best guess?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 15

Bootstrap Limitations
1897027
The quality of our bootstrapped distribution depends on the quality of our original sample.
󰍹 Works better for large random samples
● A larger sample is more likely to resemble the population. At least 30, 50, 100… it depends.
󰍽 Works poorly when the population distribution is heavily skewed
● Imagine Bill Gates lived in Berkeley (i.e., heavily skewed income distribution)
● The true average income in Berkeley is really high because of Bill.
● But, if we take a random sample, we're unlikely to select Bill, so our bootstrapping
procedure won't produce an accurate confidence interval for the mean.
󰍼 Works poorly when estimator is extreme (i.e., the maximum or minimum)
● For example, the true population max is guaranteed to be the same as your sample
maximum or higher. No reason to resample.
15

## slide 16

1897027
• Creating parallel universes
• Prediction versus Inference
• Regression inference
Prediction versus
• Collinearity (Appendix)
Inference
Lecture 19, Data 100 Fall 2025
16

## slide 17

Prediction has been our focus in Data 100
So far in Data 100, we have mostly thought about prediction problems. 1897027
In other words, we have focused on getting our predictions (Ŷ 's) as close as possible to the true
i
outcomes (Y 's).
i
We have spent less time on the interpretation of the relationships between X and Y, and why we
decide to include or exclude certain features.
This difference illustrates the difference between prediction and inference.
17

## slide 18

Prediction and inference
1897027
Prediction Problems 🎯 Inference Problems 🔬
Goal: Get Ŷ close to Y Goal: How+why does X relate to Y?
How much will the stock market go What is the effect of getting a college
up tomorrow? degree on life outcomes?
Is this credit card charge fraudulent? What is the effect of a drug?
Can my phone accurately detect my How does raising the minimum wage
face? affect the unemployment rate?
An unsuccessful
prediction attempt!
18

## slide 19

Overlap of prediction and inference
There can be overlap between prediction and inference problems. 1897027
For example, a credit card agency builds a model to accurately predict credit scores. A
customer might want to know why their credit score is lower than expected.
19

## slide 20

H
o
w
to D
o
c n
h o
a
n t 1897027
g e
e d
it
th
e
d
e
s
ig
n
Is identifying the most likely next word in
a sequence, akin to ChatGPT, primarily a
prediction problem or an inference
problem?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 21

Large-language models, inference, and prediction
1897027
There is indeed research exploring why large-language models (LLMs) decide to choose one
word or answer over another.
But, companies that produce LLMs are primarily interested in predicting the word that will
satisfy you the most. Understanding why that word is selected is a secondary concern.
Keep in mind that understanding why a particular word is selected could allow you to make
better predictions in the future. Prediction and inference complement each other!
21

## slide 22

Inference is closely associated with both correlation and causality
1897027
Correlational inference Causal inference (harder!)
Are homes with granite countertops worth How much do granite countertops raise
more money? the value of a house?
Do people with college degrees have higher Does getting a college degree increase
lifetime earning? lifetime earnings?
Are people who smoke more likely to get Does smoking cause cancer?
cancer?
Causal questions are about
the effects of interventions,
not just passive observation.
22

## slide 23

Causal inference can be difficult or impossible!
1897027
Correlation: Do people with college degrees have higher lifetime earnings?
Causation: Does receiving a college degree increase lifetime earnings?
In Data 8 , you learned that randomization is required in order to infer causality.
It would be unethical to randomly assign students to college degrees, and hard to keep
track of them over a lifetime. So, we're limited to the tools of correlational analysis.
Take Stat 156 to learn more about how we can infer causality without (!) randomized
experiments.
Degree Earnings w/ degree
No degree Earnings w/o degree
23

## slide 24

1897027
• Creating parallel universes
• Prediction versus Inference
• Regression inference
Regression
• Collinearity (Appendix)
Inference
Lecture 19, Data 100 Fall 2025
24

## slide 25

Correlational inference as regression
1897027
Suppose we have a dataset of lifetime earnings and college degree status.
The correlational relationship between earnings and degrees can be written as a regression:
: What are the predicted lifetime earnings for someone without a college degree?
: How much higher are predicted earnings for someone with a degree, relative to
someone without a degree?
25

## slide 26

H
o
w
to D
o
c n
h o
a
n t 1897027
g e
e d
it
th
e
d
e
s
ig
n
Is this strong evidence that
getting a college degree
increases lifetime earnings?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 27

A regression does not guarantee your analysis is causal
1897027
Suppose we fit this OLS model to a randomly sampled dataset of degree holders and
non-degree holders. As it turns out >> 0.
Is this strong evidence that getting a college degree increases lifetime earnings?
No. People with college degrees may just be more likely to have other traits that increase
lifetime earnings.
Family wealth is a
Family wealth
confounder
Having a college degree Lifetime earnings
Effect of
interest
27

## slide 28

Correlational inference as regression
1897027
It looks like wealth is a potential confounder. So, let's adjust for it in our OLS model:
: What are the predicted lifetime earnings for someone without a college degree and
with zero family wealth?
: How much higher are predicted earnings for a degree-holder, relative to someone
without a degree, holding family wealth constant?
: Slido!
28

## slide 29

H
o
w
to D
o
c n
h o
a
n t 1897027
g e
e d
it
th
e
d
e
s
ig
n
What is the interpretation
of θ2_hat here?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 30

Interpreting a new coefficient
1897027
: How much higher are predicted lifetime earnings for each additional dollar of family
wealth, assuming we're comparing two people with the same degree status?
30

## slide 31

Interpreting a new coefficient
1897027
: How much higher are predicted lifetime earnings for each additional dollar of family
wealth, assuming we're comparing two people with the same degree status?
Difference is
Difference is also
31

## slide 32

H
o
w
to D
o
c n
h o
a
n t 1897027
g e
e d
it
th
e
d
e
s
ig
n
Do we now have strong evidence
that getting a college degree
increases lifetime earnings?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 33

Confounders are lurking everywhere
1897027
We fit this OLS model. As it turns out >> 0. Do we now have strong evidence that getting a
college degree increases lifetime earnings? No.
There could be other confounders, like health, demographics, geography, intrinsic motivation,
… we do not observe all possible confounders, so we can never be certain of causality.
This assumption implies a causal
Common assumption: All relationship, but the assumption
cannot be verified!
confounders are observed and
adjusted for ( ignorability ).
Important to be transparent about
how to interpret your model.
33

## slide 34

1897027
2-minute stretch break!
Lecture 19, Data 100 Fall 2025
34

## slide 35

Causal inference as regression
1897027
We have a dataset of support for AI-assisted grading and an indicator for seeing a message
about AI-assisted grading + tutoring.
The correlational relationship between the support indicator and the message indicator:
: Slido!
: Slido!
35

## slide 36

H
o
w
to D
o
c n
h o
a
n t 1897027
g e
e d
it
th
e
d
e
s
ig
n
What is the interpretation
of θ_0_hat and θ_1_hat?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 37

Causal inference as regression
1897027
We have a dataset of support for AI-assisted grading and an indicator for seeing a message
about AI-assisted grading + tutoring.
The correlational relationship between the support indicator and the message indicator:
: What proportion of students strongly support AI-assisted grading when they did not see
the tutoring message?
: What is the percentage point (not percent!) change in the proportion who strongly
support AI-assisted grading if they saw the tutoring message v. if they did not?
37

## slide 38

H
o
w
to D
o
c n
h o
a
n t 1897027
g e
e d
it
th
e
d
e
s
ig
n
Suppose θ_1_hat >> 0. Is this strong
evidence that seeing the tutoring
message increases reported support for
AI-assisted grading?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 39

Causal inference as regression
1897027
We have a dataset of support for AI-assisted grading and an indicator for seeing a message
about AI-assisted grading + tutoring.
The correlational relationship between the support indicator and the message indicator:
If >> 0, we do have evidence that seeing the tutoring message increases reported strong
support because we randomized who saw the tutoring message.
Note: We should also make sure is statistically significantly different than zero. Next couple slides! 39

## slide 40

Correlational inference as regression
Let's return to our original regression: 1897027
is our "best guess" of the association
between earnings and degrees, without
adjusting for any other variable.
How could we measure uncertainty in ?
Once again, the bootstrap!
40

## slide 41

Correlational inference as regression
Let's return to our original regression: 1897027
is our "best guess" of the association
between earnings and degrees, without
adjusting for any other variable.
How could we measure uncertainty in ?
Once again, the bootstrap!
The image above is a GIF. Be sure to view in slideshow mode! 41

## slide 42

Bootstrapping Regression Coefficients
1897027
How do we create confidence intervals (CIs) for regression
coefficients? How do we conduct hypothesis tests with
regression coefficients?
Demo
lec19.ipynb Note: Lots of today's content is presented and explained
thoroughly in the demos, so be sure to work through the
demos in addition to the slides!
42

## slide 43

1897027
LECTURE 19
Parameter Inference and
the Bootstrap
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
43

## slide 44

1897027
• Creating parallel universes
Collinearity
• Prediction versus Inference
• Regression inference
(not in scope, but
• Collinearity
useful to know!)
Lecture 19, Data 100 Fall 2025
44

## slide 45

OLS inference requires careful thought about feature selection
1897027
Adding new terms to a regularized model often improves predictive performance.
So, as long as we're at it, let's add another variable to our lifetime earnings regression:
Is adding this term appropriate if we want to make inferences about ?
Probably not.
45

## slide 46

Beware of strong multicollinearity when conducting inference
1897027
Having a college degree and living in a college town are very highly correlated features. To the
regression model, these features look very similar!
The regression model does not know that a college degree is more likely to change earnings
than living in a college town. This is causal domain knowledge.
High Wealth Low Wealth
College Town No College Town
Degree
Degree
No Degree
No Degree
Estimated parameters dependent on who is in the small
Plenty of individuals in each group for comparison.
46
groups. Model is "sensitive to the training data".

## slide 47

Beware of strong multicollinearity when conducting inference
1897027
The fitting process of OLS minimizes RMSE (i.e., it maximizes predictive performance).
Because degree-status and living in a college town tend to have the same value, we could
increase by $X and decrease by $X without changing the RMSE all that much.
In other words, many and values will approximately minimize the RMSE.
So, and are sensitive to arbitrary patterns in the training data (i.e., high variance).
This high variance does not harm predictive performance, but it does harm the validity of
as a measure of the association between college degrees and lifetime earnings.
47

## slide 48

1897027
Bonus demos
48

## slide 49

How accurate are air quality measurements?
Two common sources of air quality information: 1897027
Air Quality System (AQS):
● (+) High-quality, well-calibrated, publicly available,
government-run. Gold standard for accuracy
● (–) Expensive (~$15k-40k) and far apart.
● (–) Hourly/delayed reports because of extensive
calibration
PurpleAir sensors ( link )
● (+) Cheap (~$250), can be installed at home for
personal use
● (+) Measurements every two minutes, denser
SF Bay Bridge, 09/2020
coverage
Demo
● (–) Less accurate than AQS (see Josh Hug’s post )
Data 100 textbook
How do we use nearby AQS sensor measurements to
( Ch12 , Ch 17 )
improve PurpleAir measurements?
Focus on PM2.5 particles (particles < 2.5µm)
49

## slide 50

Calibration Model
Goal: Create a model that predicts PM2.5 readings 1897027
as accurately as possible.
● Build a model that adjusts PurpleAir (PA) measurements
based on nearby AQS measurements (AQS, true air quality).
● Then, invert model to predict true air quality from PA
measurements.
Demo
Side note: Why perform this “inverse regression”?
● Intuitively, AQS measurements are “true” and have no error.
Data 100 textbook
● A linear model takes a “true” x value input and minimizes
( Ch12 , Ch 17 )
the error in the y direction.
● Algebraically identical, but statistically different .
50

## slide 51

Calibration Model
Focus on original linear model (instead of algebraic step 2): 1897027
1. Build a model that adjusts PurpleAir (PA) measurements based
on nearby AQS measurements (AQS, true air quality).
2. Karoline Barkjohn, Brett Gannt, and Andrea Clements from the
US Environmental Protection Agency developed a model to
improve the PuprleAir measurements from the AQS sensor
measurements by incorporating Relative Humidity:
Demo
Barkjohn and group’s work is now used in the official US government maps,
like the AirNow Fire and Smoke map, includes both AQS and PurpleAir
sensors, and applies Barkjohn’s correction to the PurpleAir data.
51

## slide 52

The Snowy Plover
Data on the tiny Snowy Plover bird was collected by a former 1897027
Berkeley student at the Point Reyes National Seashore.
The bigger a newly hatched chick, the more likely it is to survive.
Demo
Highly collinear!
52
