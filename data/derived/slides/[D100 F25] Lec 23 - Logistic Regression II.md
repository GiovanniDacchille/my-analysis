# [D100 F25] Lec 23 - Logistic Regression II

- Source: `data/raw/data100/slides/[D100 F25] Lec 23 - Logistic Regression II.pdf`
- SHA-256: `3038987F9DC58A535A0AA55BD2F2A283FD5DD6195DB313856084BFEF39FA30C1`
- Pages: 65

## slide 1

4269615
Join at slido.com
#4269615
ⓘ Start presenting to display the joining instructions on this slide.

## slide 2

4269615
LECTURE 23
Logistic Regression II
Making decisions and assessing performance.
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
2

## slide 3

Announcements!
4269615
Official course evaluations opened yesterday BUT… we recommend waiting.
Project B2 (released Monday 12/1) includes a more comprehensive Data 100 evaluation survey
with overlapping questions.
● Don't do the same work twice!
Remember: Course evaluations are fickle; we can be easily swayed!
● Be aware of effects of gender and race biases on evaluations. See last lecture.
● Think big picture. Don't fixate on the most recent lecture or little annoyances.
● It's good to complain! Just be constructive. "I didn't like X; I would have preferred Y."
3

## slide 4

Recall: Logistic regression with one input
Logistic regression fits a sigmoid to data with binary outcomes and numeric inputs.
4269615
4

## slide 5

4269615
• Linear Separability
• Performance Metrics
Linear Separability
Lecture 23, Data 100 Fall 2025
5

## slide 6

Recall: Applying a Decision Rule
Logistic regression estimates the probability that a datapoint belongs to Class 1.
4269615
The model itself does not classify (i.e, choose whether a prediction is Class 0 or Class 1).
A decision rule tells us how to convert model outputs into classifications. It's our decision.
6

## slide 7

Recall: Thresholds
We commonly make decision rules by specifying a threshold , . If the predicted probability is
4269615
greater than or equal to , predict Class 1. Otherwise, predict Class 0.
The threshold is often 0.5, but not always. We’ll discuss using later today!
7

## slide 8

Decision Boundaries
A decision boundary splits the data into predicted classes based on features.
4269615
● For logistic regression, the decision boundary is a hyperplane: a linear combination of the
features in p-dimensions.
This side of boundary:
Predict 1
This side of
boundary: Predict 1
1 feature: Decision boundary is a 1D point 2 features: Decision boundary is a 2D line
8

## slide 9

Decision Boundaries
We can recover the decision boundary from the fitted logistic regression model:
4269615
The same
equation, just
rearranged!
If T = 0.5, then the log odds threshold is
log(0.5/(1-0.5)) = log(1) = 0.
This line is the decision boundary! The color represents the true class, not the
model’s predictions. 9

## slide 10

4269615
Decision Boundary Demo
10

## slide 11

Decision Boundaries
Our decision boundary in the previous example did not perfectly separate the two classes.
4269615
Above line: Predict 1
There’s a “muddled” region near the
decision boundary where our classifier
predicts the wrong class.
What would the data have to look like for the
classifier to make perfect predictions?
Below line: Predict 0
11

## slide 12

Linear Separability
A classification dataset is said to be linearly separable if there exists a hyperplane
4269615
among input features x that separates the two classes y.
If there is one feature, look for a point that separates the classes.
separable not separable
12

## slide 13

Linear Separability
A classification dataset is said to be linearly separable if there exists a hyperplane
4269615
among input features x that separates the two classes y.
If there is one feature, look for a point that separates the classes.
separable not separable
If there are two features,
look for a line that
separates the classes.
separable not separable
13

## slide 14

Linear Separability and Loss
When the dataset is linearly separable, the logistic regression classifier can perfectly assign
4269615
data into classes.
Can it achieve 0 cross-entropy loss?
Loss is 0 if:
● p = 1 when y = 1
● p = 0 when y = 0
Consider a simple model with one feature and no intercept.
What will achieve 0 loss if we train on
p =
the datapoint x = 1, y = 1?
14

## slide 15

Linear Separability and Loss
4269615
Loss is 0 if:
● p = 1 when y = 1
● p = 0 when y = 0
Consider a simple model with one feature and no intercept.
What will achieve 0 loss if we train on
the datapoint x = 1, y = 1?
p =
0 loss implies p = 1.
Occurs as → ∞
15

## slide 16

Linear Separability Causes Diverging Model Parameters
When data is linearly separable, the optimal model parameters diverge to ± ∞. 4269615
● The sigmoid can never output exactly 0 or 1, so no finite optimal theta exists.
This can be a problem when using gradient descent to fit the model. Consider a simple, linearly
separable “toy” dataset with two datapoints:
Impossible to see,
but plateau is
direction of slightly tilted
gradient downwards.
Loss approaches 0
as θ increases.
Because gradient descent follows the tilted loss surface downwards, it never converges.
16

## slide 17

Linear Separability Causes Diverging Model Parameters
4269615
A model with infinite parameters is overconfident .
● Consider a new point where x=-0.5 and y=1.
Optimal model from previous slide
● The model incorrectly says p = 0 , so it predicts 0 .
Loss is infinite.
Recall that 𝜃 controls the steepness of the
sigmoid. If 𝜃 is infinite, we go vertical!
( Desmos )
How to avoid model parameters getting too large? Regularize!
17

## slide 18

Regularized Logistic Regression
To avoid large weights (particularly on linearly separable data), use regularization .
4269615
● As with linear regression, standardize features first.
✅
⚠
finite
infinite
argmin
argmin
# sklearn defaults
Regularization hyperparameter C is the inverse of λ. C = 1 / λ.
model = LogisticRegression(
penalty = 'l2' , C = 1.0 , …)
Set C big for minimal regularization, e.g., C = 300.0 .
model.fit()
18

## slide 19

Recall that λ = 1/C .
4269615
Logistic
regression
with C=10
Logistic
Demo regression
with C=1000
19

## slide 20

4269615
• Cross-Entropy Loss
• Linear Separability
• Performance Metrics
Performance
Metrics
Lecture 23, Data 100 Fall 2025
20

## slide 21

Modeling Process
Regression ( ) Classification ( )
4269615
✅
Linear Regression Logistic Regression
1. Choose a model
✅
Average Cross-Entropy Loss
2. Choose a loss
Squared Loss or
function
Absolute Loss
✅
Regularization sklearn with regularization
3. Fit the model
Sklearn/Gradient descent
4. Evaluate model Let’s do it!
R2, Residuals, etc.
performance
21

## slide 22

Why More Performance Metrics?
Suppose you're an analyst at a real estate startup. 4269615
You tell the CEO "Our linear regression model is really great! The difference between predicted
and actual home prices is typically around $10,000."
✅ You (effectively) trained the model on RMSE, and RMSE is interpretable.
The next day, you tell the CEO "Our logistic regression model is really great! When we predict
whether a user clicks on a housing ad, the model has an average cross-entropy loss of 103."
❌ You trained the model on CE loss, but CE loss is not interpretable.
We need different evaluation metrics for interpretable classification.
22

## slide 23

Classifier Accuracy
The most basic evaluation metric for a classifier is accuracy .
4269615
If I predict the correct class for 75 out of 100 data points, my accuracy is 75%.
23

## slide 24

Pitfalls of Accuracy: A Case Study
Suppose we’re trying to build a classifier to filter spam emails (Project B!).
4269615
● Each email is spam (1) or ham (0).
We have 100 emails: 5 of them are spam , and the remaining 95 are real (i.e., ham).
Your friend (“Friend 1”):
Classify every email as ham (0).
What is the accuracy of your friend’s classifier?
24

## slide 25

4269615
We have 100 emails, of which only 5 are
truly spam, and the remaining 95 are ham.
Assume that we have a model that
classifies all emails as ham. What is the
accuracy of the classifier?
Click Present with Slido or install our Chrome extension to activate this poll
ⓘ
while presenting.

## slide 26

Pitfalls of Accuracy: A Case Study
Suppose we’re trying to build a classifier to filter spam emails.
4269615
● Each email is spam (1) or ham (0).
We have 100 emails: 5 of them are spam , and the remaining 95 are real (i.e., ham).
Your friend (“Friend 1”): Your other friend (“Friend 2”):
Classify every email as ham (0). Classify every email as spam (1).
High accuracy… Low ⚠ accuracy…
…but we detected none ⚠ of the …but we detected all of the spam!!!
spam!!!
While widely used, the accuracy metric is is problematic if there is class imbalance .
26

## slide 27

Types of Classifications
4269615
“ positive ” means a prediction of 1 . “True” means correct prediction.
“ negative ” means a prediction of 0 . “False” means incorrect prediction.
Prediction
0 1
True negative False positive
lautcA 0
(TN) (FP)
False negative True positive
1
(FN) (TP)
27

## slide 28

Types of Classifications
A confusion matrix plots TP, TN, FP, FN for a particular classifier, dataset, and threshold (!).
4269615
Our 0/1 predictions depend on our choice of probability threshold, so the confusion
matrix can also change with a new threshold!
28

## slide 29

H
o
w
Suppose I increase the probability to D
o
c n
h o
a
n t
threshold for converting my estimated e 4269615
g
e d
it
th
e
probabilities from logistic regression into d
e
s
ig
n
0/1 predictions.
I do not change my fitted model or test
data.
What can happen to the number of true
positives TP) in the test data? Select all
that apply.
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 30

Effect of changing the probability threshold on TP
I increase the probability threshold. What happens to the count of true positives (TP)?
4269615
Threshold=0.6 Threshold=0.8
Threshold=0.3
Estimated probabilities 0.21 0.63 0.85
Actual class 0 1 1
Prediction (T=0.3) 0 (TN) 1 (TP) 1 (TP) TP = 2
Prediction (T=0.6) 0 (TN) 1 (TP) 1 (TP) No change!
Prediction (T=0.8) 0 (TN) 0 (FN) 1 (TP) TP = 1
If we increase the threshold, it becomes harder to make a positive prediction.
The number of positives (P) will stay the same or decrease.
So, TP and FP will either go down or stay the same, too. 30

## slide 31

Effect of changing the probability threshold on FN
I reduce the probability threshold. What happens to the count of false negatives (FN)?
4269615
Threshold=0.3 Threshold=0.7 Threshold=0.8
Estimated probabilities 0.21 0.63 0.85
Actual class 0 1 1
Prediction (T=0.8) 0 (TN) 0 (FN) 1 (TP) FN = 1
Prediction (T=0.7) 0 (TN) 0 (FN) 1 (TP) No change!
Prediction (T=0.3) 0 (TN) 1 (TP) 1 (TP) FN = 0
If we reduce the threshold, it becomes harder to make a negative prediction.
The number of negatives (N) will stay the same or decrease.
So, TN and FN will either go down or stay the same, too. 31

## slide 32

Changing the Threshold
4269615
As we increase the threshold T, we “raise the standard” of how confident our classifier needs
to be to predict 1 (i.e., “positive”).
T = 0.25 T = 0.50 T = 0.75
These x will all predict 1 Fewer positives 32

## slide 33

Changing the Threshold
4269615
As we increase the threshold T, we “raise the standard” of how confident our classifier needs
to be to predict 1 (i.e., “positive”).
T = 0.25 T = 0.50 T = 0.75
33

## slide 34

Changing the Threshold
T = 0.25 T = 0.50 T = 0.75 4269615
How to interpret a higher classification threshold: the model needs to predict a higher
probability of a point belonging to Class 1 before it can confidently classify it as Class 1
● As T increases, we predict fewer positives!
Changing the threshold allows us to fine tune how “confident” we want our model to be
before making a positive prediction
34

## slide 35

4269615
2-minute stretch break!
Lecture 23, Data 100 Fall 2025
35

## slide 36

Accuracy, Precision, and Recall
Prediction 4269615
Prediction Prediction
0 1 0 1 0 1
lautcA lautcA lautcA
0 TN FP 0 TN FP 0 TN FP
1 FN TP 1 FN TP 1 FN TP
What proportion of all points Of all positives (P), what Of all actual 1s, what proportion
were correctly classified? proportion were correct (TP)? did our model detect?
"What % of emails did I classify correctly?" "What % of spam predictions were correct?" What % of spam emails were detected?"
TP, TN, FP, FN can change with a new threshold, so all of these
metrics can change too! These are threshold-dependent metrics.
36
Recall is also known as sensitivity.

## slide 37

4269615
37

## slide 38

Back to the Spam
Suppose we’re trying to build a classifier to filter spam emails.
4269615
● Each email is spam (1) or ham (0).
Let’s say we have 100 emails, of which only 5 are truly spam , and the remaining 95 are ham.
Your friend: 0 1
Classify every email as ham (0).
0 TN: 95 FP: 0
1 FN: 5 TP: 0
38

## slide 39

Back to the Spam
Suppose we’re trying to build a classifier to filter spam emails.
4269615
● Each email is spam (1) or ham (0).
Let’s say we have 100 emails, of which only 5 are truly spam , and the remaining 95 are ham.
Your friend: Your other friend (“Friend 2”): 0 1
Classify every email as ham (0). Classify every email as spam (1).
0 TN: 0 FP: 95
1 FN: 0 TP: 5
Many false
positives!
No false
negatives!
39

## slide 40

Precision vs. Recall
4269615
Precision penalizes FPs. Recall penalizes FNs.
There is a tradeoff between precision and recall; they are often inversely related.
In many settings, FPs and FNs have different costs.
● You should adjust your threshold to optimize for overall costs of FPs and FNs.
For example, consider credit card fraud:
● FNs (undetected fraud) are a lot more costly than FPs (false fraud alert text)
● So, it's OK to send a lot false fraud alerts (low precision) as long as we detect most of the
actual fraud (high recall).
40

## slide 41

"Sweeping through" thresholds
In the following slides, we talk about computing metrics over different thresholds (T).
4269615
Here's a diagram of this process for a general train-validate split over 99 thresholds:
Convert probabilities to 0/1 Compute metric
predictions with T = 0.01 (e.g., accuracy)
Plot
Convert probabilities to 0/1 Compute metric
Fit model to Estimate probabilities metrics
predictions with T = 0.02 (e.g., accuracy)
training data for validation data
as a
function
. . . . . .
of T !
Convert probabilities to 0/1 Compute metric
predictions with T = 0.99 (e.g., accuracy)
41

## slide 42

Choosing an Accuracy Threshold
The choice of threshold T impacts classification performance.
4269615
● High T: Most predictions are 0. Lots of FNs.
● Low T: Most predictions are 1. Lots of FPs.
Do we get max accuracy when T = 0.5? Not always the case…
T ≈ 0.48
Demo
See notebook for code
snippets.
42

## slide 43

Precision-Recall Curves
To construct a precision-recall curve, we:
4269615
1) Generate predictions for many different thresholds.
2) For each threshold, compute precision and recall.
Demo
We often choose a threshold that keeps both precision and recall
high. But, if the cost of FPs and TPs differs a lot, we may not.
43

## slide 44

Precision-Recall Curves
Earlier, we noticed that there is a tradeoff between precision
4269615
(penalizes FPs) and recall (penalizes FNs).
Often, good to choose a threshold that keeps both precision and
recall high.
But, if FPs and FNs have very different costs, we will value high
precision differently than high recall.
For a precision-recall curve, we:
Demo 1) Generate predictions for many different possible thresholds.
2) For each threshold, compute the precision and recall.
3) (Often) choose the threshold at the “corner” of the curve.
44

## slide 45

Computing an F1 Score
One way to balance precision and recall is to maximize the F Score:
4269615
1
● The harmonic mean of precision and recall
● Often used when there is a large class imbalance
How do you use it?
● Pick the threshold that maximizes the F score
1
Note: If FPs and FNs have different costs, we may not want to balance precision+recall. Think
back to credit card fraud!
45

## slide 46

H
o
w
to D
o
c n
h o
a
n t
g e 4269615
e d
it
th
e
d
e
s
ig
n
Is F1 score a
threshold-dependent
metric?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 47

Slido: F1 Score
F1 score depends on recall and precision.
4269615
Recall and precision are both threshold-dependent metrics. In other words, they can change
when the threshold changes.
So, F1 score is also threshold-dependent.
47

## slide 48

Maximizing F1 Score
We can maximize the F1 score by evaluating the F1 score
4269615
for many threshold values.
Demo
48

## slide 49

True and False Positive Rates
Two more performance metrics worth knowing!
4269615
False Positive Rate (FPR): Out of all actual 0s, Prediction
how many did we classify incorrectly?
0 1
lautcA
0 TN FP
True Positive Rate (TPR): Out of all actual 1s, how
many did we classify correctly? Same as recall. 1 FN TP
Lots of classification metrics out there! All based on TP, TN, FP, FN.
We also have FNR and TNR. Memory tip: The numerator is always the same as the name (FPR → FP), and the denominator looks like the
numerator plus the two opposite letters (FPR → FP + TN).
49

## slide 50

ROC Curves
We can perform a similar process with FPR and TPR
4269615
1) Try many thresholds
2) Compute the FPR and TPR for each threshold
3) Choose a threshold that keeps FPR low and TPR high
ROC = “receiver operating characteristic” (comes from radar in WWII)
Demo
50

## slide 51

H
o
w
to D
o
c n
h o
a
n t
g e 4269615
e d
it
th
e
d
e
s
ig
n
Which part of the ROC
curve corresponds to a
threshold close to 1?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 52

ROC Curves
We can perform a similar process with FPR and TPR
4269615
1) Try many thresholds
2) Compute the FPR and TPR for each threshold
3) Choose a threshold that keeps FPR low and TPR high
ROC = “receiver operating characteristic” (comes from radar in WWII)
Threshold is low:
FPR high, TPR high
(many positive
predictions)
Demo
Threshold is high:
FPR low, TPR low
(few positive
predictions) 52

## slide 53

ROC Curves
A perfect predictor has TPR = 1 and FPR = 0
4269615
Demo
The best Area Under the ROC Curve (AUC-ROC) is 1.
Because we want our classifier to be as close as possible to the
perfect predictor, we aim to maximize the AUC.
53

## slide 54

ROC Curves
A predictor that predicts randomly has an AUC-ROC of 0.5
4269615
Demo
See bonus slides for intuition.
Real-world classifiers have an AUC between 0.5 and 1.
54

## slide 55

Summary: How do I pick my threshold?
It comes down to the cost of FPs and FNs. Choose threshold that minimizes total cost.
4269615
General guidelines when FP and FN costs are similar:
When classes are balanced and you care equally about good negative+positive predictions:
● Pick threshold to maximize accuracy (often close to 0.5)
● Accuracy and AUC-ROC are appropriate metrics to report.
When classes are imbalanced OR you care more about good positive predictions:
● Pick threshold to maximize F score
1
● F score and Area Under Precision-Recall Curve (PR-AUC) are appropriate.
1
Note: Accuracy and F -score are threshold-dependent while AUC metrics are not.
1
55
See skipped slide for AUC-ROC and PR-AUC justifications.

## slide 56

Differences between AUC-ROC and PR-AUC
AUC-ROC comes from TPR and FPR.
4269615
Precision-recall AUC (PR-AUC) comes from recall and precision.
TPR=recall, so the only difference is FPR and precision.
FPR = FP/Real 0s. If your dataset has a lot of real 0s (i.e., imbalanced!), FPR may be
misleadingly low for a bad classifier.
● So, AUC-ROC is not appropriate for imbalanced datasets. Use PR-AUC instead.
Precision = TP/Positives. Use PR-AUC if you want to focus on quality of positive predictions.
● But, PR-AUC de-emphasizes negative predictions. AUC-ROC is better for balanced
datasets and when you care equally about making good predictions for both classes.
56

## slide 57

4269615
LECTURE 23
Logistic Regression II
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
57

## slide 58

4269615
[Extra]
Gradient Descent
for Logistic
Regression
Lecture 23, Data 100 Fall 2025
58

## slide 59

[Extra] Gradient Descent for Logistic Regression
Regression ( ) Classification ( )
4269615
✅
Linear Regression Logistic Regression
1. Choose a model
✅
Average Cross-Entropy Loss
2. Choose a loss
Squared Loss or
function
Absolute Loss
Regularization Regularization
3. Fit the model
Sklearn/Gradient descent Sklearn/ Gradient descent
✅
4. Evaluate model Accuracy, Precision,
R2, Residuals, etc.
performance Recall, ROC Curves
59

## slide 60

Simplifying Average Cross-Entropy Loss Slides from Spring 2020.
4269615
60

## slide 61

Gradient of Average Cross-Entropy Loss Slides from Spring 2020.
4269615
61

## slide 62

Gradient Descent Algorithms Slides from Spring 2020.
4269615
62

## slide 63

4269615
[Extra]
AUC of the
Random Predictor
Lecture 23, Data 100 Fall 2025
63

## slide 64

[Extra] What is the “worst” AUC and why is it 0.5?
Best possible AUC = 1. Terrible AUC = 0.5.
4269615
● Random predictors have an AUC of around 0.5. Why?
A random predictor randomly predicts P(Y = 1 | x) to be uniformly between 0 and 1.
On average, if your dataset is size n +n (with n true class 1’s and n true class 0’s):
1 0 1 0
If T = 0.5: If T = 0.8: If T = 0.3:
0 1 0 1 0 1
0 TN = 0.5 n FP = 0.5 n 0 TN = 0.8 n FP = 0.2 n 0 TN = 0.3 n FP = 0.7 n
0 0 0 0 0 0
1 FN = 0.5 n TP = 0.5 n 1 FN = 0.8 n TP = 0.2 n 1 FN = 0.3 n TP = 0.7 n
1 1 1 1 1 1
FPR = 0.5 n /((0.5 + 0.5)n ) = 0.5 FPR = 0.2 n /((0.2 + 0.8)n ) = 0.2 FPR = 0.7 n /((0.7 + 0.3)n ) = 0.7
0 0 0 0 0 0
TPR = 0.5 n /((0.5 + 0.5)n ) = 0.5 TPR = 0.2 n /((0.2 + 0.8)n ) = 0.2 TPR = 0.7 n /((0.7 + 0.3)n ) = 0.7
1 1 1 1 1 1
Point on ROC curve is (0.5, 0.5). Point on ROC curve is (0.2, 0.2). Point on ROC curve is (0.7, 0.7).
64

## slide 65

[Extra] What is the “worst” AUC and why is it 0.5?
Best possible AUC = 1. Terrible AUC = 0.5.
4269615
● Random predictors have an AUC of around 0.5. Why?
A random predictor randomly predicts P(Y = 1 | x) to be uniformly between 0 and 1.
Perfect Predictor. AUC = 1.0
Random Predictor.
AUC = 0.5.
Area Under Curve
(AUC) of random
predictor is the area of
this triangle.
65
