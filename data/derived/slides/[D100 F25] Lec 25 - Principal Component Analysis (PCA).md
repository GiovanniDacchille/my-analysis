# [D100 F25] Lec 25 - Principal Component Analysis (PCA)

- Source: `data/raw/data100/slides/[D100 F25] Lec 25 - Principal Component Analysis (PCA).pdf`
- SHA-256: `10A3E32BDF9C04849DC64A8AF4272E1EA24D9ECB4BD281EAEC4634B4A29DD689`
- Pages: 134

## slide 1

4077388
Join at slido.com
#4077388
Click Present with Slido or install our Chrome extension to display joining
ⓘ
instructions for participants while presenting.

## slide 2

4077388
Lecture 25
Principal Component Analysis (PCA)
A Dimensionality Reduction Technique for EDA
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
2

## slide 3

Data 100 Course Evaluation
If you complete the official course evaluation for Data 100, you will get 0.5% extra credit
4077388
points added to your grade.
If 90% of the class submits, then everyone who submitted will receive an additional 0.5%
extra credit points on their final grade.
The Data 100 survey in Project B2 has similar questions. To save time, do both surveys at the
same time!
Reminder for all your evaluations: There is strong evidence of gender and racial biases in
student evaluations of instructors. Good to keep this mind as you assess your experiences.
3

## slide 4

Announcements
Project B2 due Tuesday 12/9.
4077388
Midterm Retake signups are live.
Guest Lecture on Tuesday 12/9 11am-12:30pm in Wheeler 150. Optional attendance.
● Featuring staff data scientist Ben Packer !
● Will talk about past projects and data science recruiting.
● No recording or livestream. Only in-person!
Final Exam Review on Thursday 12/11 11am-12:30pm in Wheeler 150. Optional attendance.
● Recorded and live-streamed
All office hours next week will be exam-focused. Questions answered in big groups!
4

## slide 5

Taxonomy of Machine Learning
4077388
Data
Labeled
Supervised Learning
Quantitative Categorical
Response “Supervised Learning”: Create a function that maps
Response
features to outcomes (i.e., labels).
Regression Classification
Data 8: k-Nearest Neighbors
Earlier: Logistic Regression
5

## slide 6

Taxonomy of Machine Learning
4077388
Data Unlabeled
Labeled
Data
Supervised Learning Unsupervised Learning
Quantitative Categorical
Response “Unsupervised Learning”: Identify patterns in
Response
unlabeled data.
Regression Classification
● We have features but no labels
○ Sometimes we may have labels,
but we choose to ignore them.
Data 8: k-Nearest Neighbors
Earlier: Logistic Regression
6

## slide 7

Taxonomy of Machine Learning
4077388
Data Unlabeled
Labeled
Data
Supervised Learning Unsupervised Learning
Quantitative Categorical
Response Response
Regression Classification Dimensionality Reduction Clustering
Data 8: k-Nearest Neighbors
Today with Principal
Earlier: Logistic Regression
Component Analysis (PCA)
7

## slide 8

Incoming Tsunami of Conceptual Challenges!
4077388
Learning PCA
Be kind to yourself 💙
8

## slide 9

4077388
Visualization Revisited
Dimensionality
PCA: Visual intuition
PCA: Linear algebra
Today’s Roadmap
Lecture 25, Data 100 Fall 2025
9

## slide 10

4077388
Visualization Revisited
Dimensionality
PCA: Visual intuition
Visualization PCA: Linear algebra
Revisited
Lecture 25, Data 100 Fall 2025
10

## slide 11

4077388
How many dimensions can
you visualize on a
2-dimensional screen?
Click Present with Slido or install our Chrome extension to activate this poll
ⓘ
while presenting.

## slide 12

Visualizing Gene Data
Visualization can help us identify clusters in our dataset.
4077388
12

## slide 13

Visualizing Gene Data
Visualization can help us identify clusters in our dataset.
4077388
13

## slide 14

Visualizing Gene Data
Visualization can help us identify clusters in our dataset.
4077388
14

## slide 15

Visualizing Gene Data
Since we are 3D beings, we can’t see 4D or higher. However, many datasets come with more
4077388
than three features. What can we do?
15

## slide 16

4077388
Demo
16

## slide 17

4077388
Visualization Revisited
Dimensionality
PCA: Visual intuition
PCA: Linear algebra
Dimensionality
Lecture 25, Data 100 Fall 2025
17

## slide 18

Intrinsic Dimension of Data
Suppose we have a dataset of: In Linear Algebra:
4077388
● N observations (datapoints) N points / row vectors in a d-dimension space, OR
● d attributes (features).
d column vectors in an N-dimension space
Intrinsic dimension of a dataset is the minimal set of dimensions needed to approximately
represent the data.
3D Data
Example:
● 3D dataset →
● Mostly described by
position on the 2D-plane.
Intrinsic Dimension ≈ 2
18

## slide 19

Dimensionality of the Column Space
Suppose we have a dataset of: In Linear Algebra:
4077388
● N observations (datapoints) N points / row vectors in a d-dimension space, OR
● d attributes (features).
d column vectors in an N-dimension space.
Intrinsic dimension of a dataset is the minimal set of dimensions needed to approximately
represent the data.
Example:
Height (in) Weight (lbs)
● “Somewhat” described by
position on the 1D-plane 65.8 113.0
(line)
71.5 136.5
69.4 153.0
19

## slide 20

Dimensionality of the Column Space
Suppose we have a dataset of: In Linear Algebra:
4077388
● N observations (datapoints) N points / row vectors in a d-dimension space, OR
● d attributes (features).
d column vectors in an N-dimension space.
Dimension of the column space of A is the rank of matrix A.
Height (in) Weight (lbs) Height (in) Weight (lbs) Age
65.8 113.0 65.8 113.0 17
71.5 136.5 71.5 136.5 21
69.4 153.0 69.4 153.0 18
2 dimensions 3 dimensions
20

## slide 21

Dimensionality of the Column Space of Data?
Consider the datasets shown. The column space of each of these datasets is:
4077388
A. 1-dimensional, C. 3-dimensional
B. 2-dimensional, D. >3 dimensional
Weight (lbs) Weight (kg) Height (in) Weight (kg) Weight (lbs) Age
113.0 51.3 65.8 51.3 113.0 17
136.5 61.9 71.5 61.9 136.5 21
153.0 69.4 69.4 69.4 153.0 18
Dataset 3 Dataset 4
21

## slide 22

4077388
What would you call these
datasets?
Click Present with Slido or install our Chrome extension to activate this poll
ⓘ
while presenting.

## slide 23

Dimensionality of Data?
Consider the datasets shown. The column space of each of these datasets is:
4077388
A. 1-dimensional, C. 3-dimensional
B. 2-dimensional, D. >3 dimensional
Weight (lbs) Weight (kg) Height (in) Weight (kg) Weight (lbs) Age
113.0 51.3 65.8 51.3 113.0 17
136.5 61.9 71.5 61.9 136.5 21
153.0 69.4 69.4 69.4 153.0 18
Dataset 3 Dataset 4
1-dimensional
23

## slide 24

Dimensionality of Data?
Consider the datasets shown. The column space of each of these datasets is:
4077388
A. 1-dimensional, C. 3-dimensional
B. 2-dimensional, D. >3 dimensional
Weight (lbs) Weight (kg) Height (in) Weight (kg) Weight (lbs) Age
113.0 51.3 65.8 51.3 113.0 17
136.5 61.9 71.5 61.9 136.5 21
153.0 69.4 69.4 69.4 153.0 18
Dataset 3 Dataset 4
1-dimensional
3-dimensional , because two weight columns are redundant.
Matrix representation of this dataset has (column) rank 3.
24

## slide 25

Dimensionality - what does it mean…?
Note that in the dataset below, we’ve added one outlier point to Dataset 3
4077388
● Just this one outlier is enough to change the rank of the matrix to 2.
● But, the data is still approximately 1-dimensional !
Intrinsic dimension of a dataset is the
minimal set of dimensions needed to
approximately represent the data.
Dimensionality reduction is generally
an approximation of the original data.
This is often achieved through
matrix factorization (appendix).
25

## slide 26

4077388
Unsupervised Learning
Dimensionality: The Intuition
Principal
PCA: Visual intuition
Component PCA: Linear algebra
Analysis (PCA)
Lecture 25, Data 100 Fall 2025
26

## slide 27

Maximizing variance: A common point of confusion
In supervised learning, we often say that minimizing variance is a goal.
4077388
This is shorthand for minimizing the variance of our predictions (Ŷ). We want similar
predictions across models trained on different random samples of the same population.
In this section, we talk about maximizing variance captured from the original data.
We want to retain variance of the features (X). Variance in the features is information. For
example, if the features have no variance, we cannot use them to make predictions.
Y Var(X) > 0 Y
Var(X) = 0
X X
27

## slide 28

Two Equivalent Framings of PCA
There are two equivalent ways to frame PCA:
4077388
1. Finding the directions of maximum variability in the data
2. Finding the low dimensional (rank) matrix factorization that best approximates the data.
We will focus on the variance maximization framing (more common). The appendix covers
the best approximation framing (more general).
As you explore more advanced dimensionality reduction techniques, they will often seek to find “simplified
representations” of data from which we can still approximately recover the original data, following framing 2. 28

## slide 29

Suppose a bunch of
movie critics rate a
4077388
movie on two scales:
entertainment value and
originality.
Base case: Can we
construct a "new" single
rating (i.e., Latent
Feature 1) that captures
much of the variability of
Ratings 1 and 2?
29

## slide 30

Point of 4077388
averages
30

## slide 31

4077388
31

## slide 32

4077388
32

## slide 33

4077388
33

## slide 34

4077388
Points projected onto the line
34

## slide 35

4077388
Points projected onto the line
Variance(Distances from ✕ ) = Variance(Rating 1)
35

## slide 36

4077388
36

## slide 37

4077388
37

## slide 38

4077388
38

## slide 39

4077388
39

## slide 40

4077388
Var(Distances from ✕ ) = Var(Rating 2)
40

## slide 41

What is the direction 4077388
of maximal variance
of the data?
41

## slide 42

4077388
Maximizing variance = Spreading out red dots Equivalent: Minimize sum of squared perpendicular distances from blue points to the line.
[ StackExchange ] 42

## slide 43

This line minimizes the
sum of squared
4077388
perpendicular distances
from the points to their
projection.
OLS minimizes vertical distances
to outcomes (Y). No Y's here.
Equivalently, the line
maximizes the variance
of the projected points.
43

## slide 44

This length 1 vector shows the direction of the first principal component (PC1).
4077388
1-unit increase in the PC1 direction
44

## slide 45

This length 1 vector shows the direction of the first principal component (PC1).
4077388
Recipe: Latent feature 1 is 0.70 parts
Rating 1, and 0.71 parts Rating 2.
0.71
0.70
45

## slide 46

We project the data onto PC1 to get the values of Latent Feature 1. 4077388
(Values measured along PC1 direction from ✕ )
46

## slide 47

We project the data onto PC1 to get the values of Latent Feature 1. 4077388
(Values measured along PC1 direction from ✕ )
47

## slide 48

4077388
Var(Distances from ✕ ) = Var(Latent Feature 1)
48

## slide 49

4077388
Var(Rating 2)
Var(Rating 1)
49

## slide 50

4077388
Var(Rating 1)
Var(Rating 2)
50

## slide 51

The PC1 dimension has greater variance than either of the original dimensions.
Coarsely, it contains more information than either dimension alone.
4077388
Var(Rating 2)
Var(Latent Feature 1)
Var(Rating 1)
51

## slide 52

PC2 is the direction of
PC2 direction
4077388
maximal variance that is PC1 direction
orthogonal to PC1 (i.e.,
uncorrelated)
52

## slide 53

PC2 is the direction of
PC2 direction
4077388
maximal variance that is PC1 direction
orthogonal to PC1 (i.e.,
uncorrelated)
53

## slide 54

PC2 is the direction of
PC2 direction
4077388
maximal variance that is PC1 direction
orthogonal to PC1 (i.e.,
uncorrelated)
Latent Feature 2 values
54

## slide 55

For a data of rank d, we
can fully reconstruct the PC2 direction
4077388
PC1 direction
data with d principal
components.
At this point, we've
essentially just changed
our frame of reference.
Original observations
PC1 and PC2 are a new
(uncorrelated) set of axes.
Turn your head 45o!
55

## slide 56

4077388
Genes mirror geography within
Europe (Novembre et al., 2009)
56

## slide 57

Image Classification
Fashion-MNIST: a Novel Image Dataset for Benchmarking
4077388
Machine Learning Algorithms. Han Xiao, Kashif Rasul, Roland
Vollgraf. arXiv:1708.07747
github.com/zalandoresearch/fashion-mnist
Demo
57

## slide 58

4077388
2-minute stretch break!
Lecture 25, Data 100 Fall 2025
58

## slide 59

4077388
Unsupervised Learning
Dimensionality: The Intuition
Principal
PCA: Visual intuition
Component PCA: Linear algebra
Analysis (PCA)
Lecture 25, Data 100 Fall 2025
59

## slide 60

Why perform PCA?
Goal: Transform observations from high-dimensional data down
4077388
to low dimensions (often 2) through linear transformations.
Related Goal: Low-dimension representation should capture the
variability of the original data.
1. Visually identify clusters of similar high-dimensional observations.
● Most visualizations are 2-D, so often construct 2 dimensions.
2. You believe the data are inherently low rank, e.g., just a few features could
approximately determine the rest through linear associations.
3. Some models benefit from decorrelated features (e.g., Naive Bayes).
● PCA eliminates correlations between features.
60

## slide 61

noelmppeAL//$$
1
2
lwoB
lwoB
noleM/$
Interpreting Matrix multiplication
Consider the matrix multiplication example below.
4077388
● Each row of the fruits matrix represents one bowl of fruit.
○ First bowl: 2 apples, 2 lemons, 2 melons.
● Each column of the dollars matrix represents the cost of fruit at a store.
○ First store: $2 for an apple, $1 for a lemon, $4 for a melon.
● Output is the cost of each bowl at each store.
Number of Fruits Fruit Costs
matmul
=
x
Bowl 1 2 2 2 2 1 14 6
Bowl 2 5 8 0 1 1 18 13
s
s n s
e o n 4 1
o 1 2
pl m
el e e
p e M r r
A L o o
1 t St
# # # 2 S
e e
r r
o o
t St
S
Two ways to interpret matrix multiplication:
1. Linear operations per datapoint.
2. Column transformation. (Useful today!) 61

## slide 62

Multiplication View 1/2: Right matrix is Linear Operations [LinAlg Review]
4077388
=
x
2 2 2 2 1 14 6
5 8 0 1 1 18 13
data 4 1
operations
View 1: Perform multiple linear
O O
operations on data. p p
Datapoint
e e
● This is how we learn matrix
D
a r r Output1
t
multiplication. a
p a a
o
in
● We use this view when building ti ti Output2
t
1 1
linear models. o o
n n
Datapoint 1
Datapoint 2 62
dot product (i.e., linear combo)

## slide 63

Multiplication View 2/2: Right Matrix Transforms Features [LinAlg Review]
4077388
=
x
2 2 2 2 1 14 6
5 8 0 1 1 18 13
Original columns 4 1 New column 1
Transformation
View 1: Perform multiple linear
operations on data. "Recipe" to make our new column 1:
● We use this view when building
linear models.
= =
View 2: Multiplication is a column
transformation. Don't think about rows. " 2 parts col 1 " " 1 part col 2 " " 4 parts col 3 "
OLS: To get Ŷ vector, 𝜃 parts feature 1 + 𝜃 parts feature 2 + … 63
3blue1brown’s Essence of Linear Algebra
1 2

## slide 64

Principal Component Analysis (PCA)
Goal: Transform observations from high-dimensional data down
4077388
to low dimensions (often 2, so we can viz!) through linear transformations.
Related Goal: Low-dimension representation should capture the
variability of the original data.
X: Original features V: Principal Components (PCs) Z: Latent Factors/Features
100 x 4
4x2 100 x 2
width length area perimeter
20 20 400 80 )2CP(
)1CP( 1 2
erutaeF erutaeF
16 12 192 56
* CP
CP
10 10 100 40 dnoceS
tsriF
tnetaL tnetaL
… … … …
24 12 288 72
… …
Directions of maximal
variance of the data
64
Latent: Hidden or underlying

## slide 65

Wait a second: How do we find the V matrix with the principal components?
Check out the appendix!
4077388
For now, take it for granted that we can find the principal components of a data matrix.
65

## slide 66

Principal Component Analysis (PCA)
The PCs are recipes for constructing the latent features.
4077388
"To make our new+improved Latent Feature 1, combine PC1[0] parts width, PC1[1] parts
length, PC1[2] parts area, and PC1[3] parts perimeter."
V: Principal Components (PCs) Z: Latent Factors/Features
100 x 4
4x2 100 x 2
width length area perimeter
0.44
20 20 400 80 )2CP(
1 2
erutaeF erutaeF
0.38
16 12 192 56
* CP
10 10 100 40 0.57 dnoceS
tnetaL tnetaL
… … … … 0.58
24 12 288 72
… …
6666
First PC (PC1) Latent: Hidden or underlying

## slide 67

PCA Plot
We often construct a scatter plot of the first two latent features. This is called a PCA plot.
4077388
● PCA plots allow us to visually assess similarities between our data points and if there are
any clusters in our dataset.
3D Data
If PC1+PC2 explain a large % of the total variance, then the PCA plot is a good representation.
If not, then a PCA plot is omitting lots of information.
67

## slide 68

Capturing Total Variance
We define the total variance of a data matrix width length area perimeter
4077388
as the sum of variances of attributes.
20 20 400 80
16 12 192 56
… … … …
24 12 288 72
Total Variance: 402.56 = 7.69 5.35 50.79 338.73
Goal of PCA, restated:
Find a linear transformation that creates a low-dimension representation which captures as
much of the original data’s total variance as possible.
68

## slide 69

Capturing Total Variance, Approach 1
We define the total variance of a data matrix width length area perimeter
4077388
as the sum of variances of attributes.
20 20 400 80
16 12 192 56
Total Variance: 402.56
… … … …
24 12 288 72
Reasonable Approach 1:
1. Find variances of each attribute 2. Keep the two attributes with highest variance.
0 0
x
0 0
W L A P 1 0 A P
0 1
Low-D Total Variance:
389.52. Can we do better?
69

## slide 70

Capturing Total Variance: PCA’s approach
Reasonable Approach 1:
4077388
1. Find variances of each attribute 2. Keep the two attributes with highest variance.
0 0
x
0 0
W L A P 1 0 A P
0 1
Total Variance:
389.52.
-26.4 0.163
Approach 2: PCA
It turns out that the 2-D 17.0 -2.18
These latent factors (feature columns)
approximation that captures the most
… … were constructed by a
variance is the following:
linear combinations of features
11.8 -1.61 (using PCA).
Total Variance of Original Data: 402.56
389.62 7.53 Total Variance: 397.15.
70

## slide 71

Scree Plot
If PC1+PC2 explain a large % of the total variance, then the PCA plot
4077388
is a good representation. If not, then a PCA plot is omitting lots of
information.
A scree plot shows the variance ratio captured by each principal
component, largest first.
"Elbow" of the scree plot: At what
point do more PCs give diminishing
returns?
Scree [ wikipedia ]
71
We fully re-construct the rectangle data with 3 PCs, since the rank of the rectangle matrix is 3. But, 1 PC captures most of the variance!

## slide 72

Congressional Vote Data
Let's examine how the House of Representatives (of the 116th
4077388
Congress, 1st session) voted in the month of September 2019.
House of representatives Specifically, we’ll look at the records of Roll call votes. From the
U.S. Senate ( link ):
Roll call votes occur when a representative or senator votes "yea"
or "nay," so that the names of members voting on each side are
recorded.
Senate
Do legislators’ roll call votes show a relationship with their
political party?
Demo
72

## slide 73

Biplots
Biplot
d k k
4077388
i V
The -th row of indicates how much
=
* d
V feature i contributes to each PC. Cols
n n of V are the PCs ("recipes").
X Z
"First row of V = [0.9,-0.44] → PC1 linear combo is 0.9
parts feature 1, and PC2 has -0.44 parts feature 1."
Biplots superimpose feature influence on plot of PC1 vs. PC2.
Biplots help us interpret how features influence the PCs:
positively, negatively, or not much at all.
Simplest biplot: Plot the rows of V with no scaling.
● For other scalings, which can lead to more interpretable
directions/loadings, see [ SAS biplots ].
73
Each arrow represents 1 feature.

## slide 74

Summary: Plots Based on PCA
PCA Plot Scree Plot Biplot
4077388
Variance ratio captured by each
Scatter plot of PC1 against PC2 PCA plot + influence of features on
PC, with largest first.
● Similarities of data points; PC1 and PC2.
● If first two ratios large, PCA
identifying clusters.
plot is good representation
● “Elbow” method to assess
how many PCs to use
Each vector represents one feature.
74

## slide 75

4077388
From all of us: You have been an absolute
delight to work with this Fall. We’re so
proud of how far you’ve come in these
past few months, and are so excited to see
where this class takes you.
Thank you!
75

## slide 76

4077388
Lecture 25
PCA
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
76

## slide 77

4077388
Unsupervised Learning
Dimensionality: The Intuition
Matrix
PCA: Visual intuition
Matrix Decomposition (Factorization)
Decomposition
PCA: Linear algebra
(Factorization)
Lecture 25, Data 100 Fall 2025
77

## slide 78

Dimensionality Reduction as Matrix Factorization
Reduced Dimension 4077388
Original Dataset
Dataset
2 x 3
Age Height Height Age Height
(days) (in) (ft) (days) (in)
* ?
182 28 2.33 182 28
≈
399 30 2.5 399 30
725 33 2.75 725 33
One linear technique for
630 31 2.58 630 31
dimensionality reduction is via
matrix decomposition,
124 24 2 124 24
which is closely tied to
matrix multiplication.
5 x 3 5 x 2
78

## slide 79

Dimensionality Reduction as Matrix Factorization
Reduced Dimension 4077388
Original Dataset Dataset
d k d
* W
k
≈
n n
X Z
Today we will unpack a method to
(a) decompose our data matrix X into a
(b) lower dimension matrix Z that,
(c) when multiplied by W, approximately
recovers the original data.
79

## slide 80

Matrix Decomposition as a Means of Dimensionality Reduction
4077388
matmul
Age Height Height
(days) (in) (ft)
Data with reduced ??
*
dimensions transformation
182 28 2.33
=
399 30 2.5
725 33 2.75
Goal Transformation
80

## slide 81

Matrix Decomposition (Matrix Factorization)
Matrix decomposition (a.k.a. Matrix ● Just like with real numbers,
4077388
Factorization ) is the opposite of matrix there are infinitely many such decompositions.
multiplication, i.e., taking a matrix and ○ 9.9 = 1.1 * 9 = 3.3 * 3.3 = 1 * 9.9 = …
decomposing it into two separate matrices. ● The matrix sizes aren’t even unique…
Some example factorizations:
Age Height Height
182 28 (days) (in) (ft)
1 0 0
399 30 *
2x3 182 28 2.33
3x2
0 1 1/12
725 33
399 30 2.5
Age Height New col 1: 1 part Age
(in) 725 33 2.75
New col 2: 1 part Height (in)
New col 3: 1/12 part Height (in)
81

## slide 82

Matrix Decomposition: Infinite Ways
Matrix decomposition (a.k.a. Matrix ● Just like with real numbers,
4077388
Factorization) is the opposite of matrix there are infinitely many such decompositions.
multiplication, i.e., taking a matrix and ○ 9.9 = 1.1 * 9 = 3.3 * 3.3 = 1 * 9.9 = …
decomposing it into two separate matrices. ● The matrix sizes aren’t even unique…
Age Height Height
182 28 (days) (in) (ft)
1 0 0
399 30 *
2x3 182 28 2.33
3x2
0 1 1/12
725 33
399 30 2.5
182 28 2.33 1 0 0
725 33 2.75
*
3x3 399 30 2.5 0 1 0 3x3
725 33 2.75 0 0 1
Dimensions of possible matrix factorizations? Select all that apply.
A. (3x2) * (2x3) C. (3x1) * (1x3) E. Inner dimensions higher than 4
B. (3x3) * (3x3) D. (3x4) * (4x3) 82

## slide 83

Matrix Decomposition: Infinite Ways
4077388
Age Height Height
182 28 (days) (in) (ft)
1 0 0
399 30 *
2x3 182 28 2.33
3x2
0 1 1/12
725 33
399 30 2.5
182 28 2.33 1 0 0
725 33 2.75
*
3x3 399 30 2.5 0 1 0 3x3
725 33 2.75 0 0 1
Dimensions of possible matrix factorizations? Select all that apply.
A. ✅ (3x2) * (2x3) C. (3x1) * (1x3) E. Inner dimensions higher than 4
✅ B. (3x3) * (3x3) D. (3x4) * (4x3) 83

## slide 84

Matrix Decomposition: Limited by Rank
1 0 0
4077388
182 28 2.33 0
0 1 0
399 30 2.5 0 *
3x4 4x3
0 0 1
725 33 2.75 0
99 31 17
Age Height Height
Fine, but defeats the point
of dimension reduction… (days) (in) (ft)
Infinite options for last row!
182 28 2.33
We could keep adding 0 columns, but not useful.
399 30 2.5
We need inner dimension ≥ column rank of original data (r=2).
725 33 2.75
(A x B) * (C x D)
Dimensions of possible matrix factorizations? Select all that apply.
A. ✅ (3x2) * (2x3) C. (3x1) * (1x3) ✅ E. Inner dimensions higher than 4
✅ B. (3x3) * (3x3) D. ✅(3x4) * (4x3) 84

## slide 85

Matrix Decomposition: Limited by Rank
1 0 0
4077388
In practice, 182 28 we usually 2.33 construct 0
decompositions < rank of the original 0 matrix. 1 0
x
3x4 They 399 provide 30 approximate 2.5 0 reconstructions of But, how do we find valid decompositions?
4x3
the original matrix. 0 0 1
725 33 2.75 0
99 31 17
Age Height Height
Fine, but defeats the point
of dimension reduction… (days) (in) (ft)
182 28 2.33
Impossible, because a
rank of original > 1! 399 30 2.5
* x y z 1x3
3x1 b
ax/bx = a/b = 182/399 725 33 2.75
ay/by = a/b = 28/30
c
Contradiction!
Dimensions of possible matrix factorizations? Select all that apply.
A. ✅ (3x2) * (2x3) ❌ C. (3x1) * (1x3) ✅ E. Inner dimensions higher than 4
✅ B. (3x3) * (3x3) D. ✅ (3x4) * (4x3) 85

## slide 86

Automatic factorization
Initial goal: Find a procedure to automatically factorize a rank R matrix into an R dimensional
4077388
representation multiplied by some transformation matrix.
● Lower dimensional representation removes redundant features.
● Imagine a 1000 dimensional dataset: If the rank is only 5, it’s much easier to do EDA after
this mystery procedure.
What is the rank of the matrix below?
100 x 4
width length area perimeter
20 20 400 80
*
100 x R R x 4
16 12 192 56
… … … …
24 12 288 72
86

## slide 87

Automatic factorization
Initial goal: Find a procedure to automatically factorize a rank R matrix into an R dimensional
4077388
representation multiplied by some transformation matrix.
● Lower dimensional representation removes redundant features.
● Imagine a 1000 dimensional dataset: If the rank is only 5, it’s much easier to do EDA after
this mystery procedure.
Perimeter is a linear combination of width and length.
Area is not! So, R=3.
What is the rank of the matrix below?
100 x 4
width length area perimeter
20 20 400 80
*
100 x R R x 4
16 12 192 56
… … … …
24 12 288 72
87

## slide 88

Automatic and Approximate factorization
What if we wanted a 2-D representation?
4077388
● Rank of the 100x4 matrix is 3, so we can no longer exactly reconstruct the 100x4 matrix.
Still, some 2D matrices yield better approximations than others. How well can we do?
100 x 4
width length area perimeter 100 x 2
2 x 4
20 20 400 80
≈
16 12 192 56
*
… … … … … …
24 12 288 72
88

## slide 89

Principal Component Analysis: A Procedural View
1. Center the data matrix by subtracting the
4077388
mean of each attribute column.
2. To find v , the i-th principal component :
i
● v is a unit vector that linearly combines
the attributes.
● v gives a one-dimensional projection of
the data.
● v is chosen to maximize the variance
along the projection onto v.
● Choose v such that it is orthogonal to
all previous principal components.
k principal components capture the most
variance of any k-dimensional reduction of
the data matrix.
89

## slide 90

Principal Component Analysis: If you’re curious (out of scope)
1. Center the data matrix by subtracting the
4077388
mean of each attribute column.
2. To find v , the i-th principal component :
i
● v is a unit vector that linearly combines
the attributes.
● v gives a one-dimensional projection of
the data.
● v is chosen to maximize the variance
along the projection onto v.
● Choose v such that it is orthogonal to
all previous principal components.
Maximizing variance = spreading out red dots
k principal components capture the most
Minimizing error (i.e., projection)
variance of any k-dimensional reduction of
= making red lines short
the data matrix.
[ StackExchange ] 90

## slide 91

Principal Component Analysis: A Procedural View
1. Center the data matrix by subtracting the
4077388
mean of each attribute column.
2. To find v , the i-th principal component:
i
● v is a unit vector that linearly combines
In practice, we don’t carry out this
the attributes. procedure.
● v gives a one-dimensional projection of
the data. Instead, we use singular value
● v is chosen to maximize the variance decomposition (SVD) to find all principal
along the projection onto v. components efficiently.
● Choose v such that it is orthogonal to
all previous principal components.
k principal components capture the most
variance of any k-dimensional reduction of
the data matrix.
91

## slide 92

4077388
You are not expected to be able to redo the
derivation in this section. However,
understanding the derivation will make
PCA more intuitive.
Deriving PCA as
Error Minimization
Lecture 25, Data 100 Fall 2025
92

## slide 93

Recall: Covariance
Recall the definition of covariance (remember, very similar to correlation):
4077388
Sample covariance is the estimated covariance of X and Y computed with a sample of size n:
The sample covariance if X and Y have mean=0:
If we center a vector (i.e., subtract the mean from each element), its new mean is 0.
93

## slide 94

Covariance Matrix
The covariance matrix (Σ) of a feature matrix X where the features are centered:
4077388
d x 1 1 x d
= d x d matrix!
Sample covariance of centered
feature 1 and centered feature d
Symmetric matrix! ΣT=Σ
Variance of centered feature 1
94

## slide 95

Visual guide to covariance matrix
4077388
Diagonal elements:
Variance of data along
each dimension.
Off-diagonal elements:
Covariance of different
dimensions. Think
"unscaled" correlation!
visiondummy.com/2014/04/geometric-interpretation-covariance-matrix 95

## slide 96

Derive PCA using Loss Minimization
Goal: Minimize the reconstruction loss of our matrix factorization model:
4077388
1 x k k x d
1 x d
Row Vector
Row Vector
d k d
W
* k
n - n
X Z
The rows of W are the
principal components.
Assume centered*.
(subtracted the mean)
Cols of Z are latent features.
Rows are "latent" observations.
96
*or standardized, if units of features differ a lot!

## slide 97

Derive PCA using Loss Minimization
Goal: Minimize the reconstruction loss for our matrix factorization model:
4077388
Row Vector
Column Vector
97

## slide 98

Derive PCA using Loss Minimization
Goal: Minimize the reconstruction loss for our matrix factorization model:
4077388
Recall there are many solutions so we constrain our model:
● W is a row-orthonormal matrix (i.e., WWT=I) where the rows of W are our Principal
Components (PCs). This ensures our PCs are uncorrelated (i.e., not redundant).
W 1 1
* =
W 1
1
1
T …
1
98
Row-orthonormal: Each row vector is length 1 and orthogonal to other rows

## slide 99

Simplified Derivation: consider (k=1)
Let consider the situation when k=1 (i.e., we construct only one latent feature):
4077388
d 1
d
W
* 1
n - n
X Z
Think of W as the recipe for
constructing Z from the d
feature cols in X.
99
Derivation based on Kevin Murphy’s derivation in the excellent PML Textbook .

## slide 100

d 1
Wd
Simplified Derivation: Simplify the Loss
* 1
X Z
n - n
Let consider the situation when k=1:
4077388
Expanding the loss:
=1 by
Constant (ignore)
orthonormality
100

## slide 101

d 1
Wd
Simplified Derivation: Optimizing for z
* 1
X Z
n - n
Let consider the situation when k=1:
4077388
Taking the derivative with respect to z :
i
Setting the derivative equal to 0 and solving for z :
i
We can compute z by
projecting onto w
101

## slide 102

d 1
Wd
Simplified Derivation: Substituting soln for z
* 1
X Z
n - n
Substituting the solution for z:
4077388
Algebra:
Definition of Cov (Σ):
102

## slide 103

d 1
Wd
Simplified Derivation: Substituting soln for z
* 1
X Z
n - n
Substituting the solution for z:
4077388
Algebra:
Definition of Cov (Σ):
103

## slide 104

d 1
Wd
Simplified Derivation: Optimizing for w
* 1
X Z
n - n
Minimize the loss with respect to w:
4077388
Make w really big (to infinity) … but we have the orthonormality constraint wwT=1
Use Lagrange multiplier 𝜆 to introduce the constraint wwT=1 to our optimization problem:
Intuition for Lagrange multiplier: When we take partial derivative with respect to λ and set equal
to 0 to minimize L, we will recover the constraint:
104

## slide 105

Simplified Derivation: Optimizing for w
4077388
Take derivative with respect to w (vector calculus – out of scope for Data 100):
Think of wwT like squaring → Derivative is 2wT
Setting equal to zero:
What is this?
Remember that λ is a scalar!
105

## slide 106

Simplified Derivation: Optimizing for w
4077388
Eigenvalue of 𝝨
Eigenvector of 𝝨
w is a unit (i.e., length 1) eigenvector of the covariance matrix. When we multiply a matrix by
one of its eigenvectors, it's equivalent to multiplying the eigenvector by its (scalar) eigenvalue.
L(w,𝜆) is minimized when wΣwT=w𝜆wT= 𝜆wwT=𝜆 is big. So, the optimal w is the eigenvector
with the largest eigenvalue 𝜆.
In other words, the optimal w points in the direction of the greatest variance of the data
(PC1!), and 𝜆 is the variance in that direction (so long as X is centered!).
106

## slide 107

Eigenvectors and eigenvalues of covariance matrix
4077388
Same data rotated four ways.
v /5 is PC1. Unit-length eigenvector
1
with largest eigenvalue points in
direction of maximum variance.
Eigenvalue (λ =5) is variance.
1
v /1 is PC2. Unit-length
2
eigenvector with second largest
eigenvalue points in direction of
maximum variance that is
orthogonal to first eigenvector.
visiondummy.com/2014/0
4/geometric-interpretation-
covariance-matrix
107

## slide 108

Extending the Derivation to the Second PC (Bonus)
We can extend the derivation inductively to the next principal component:
4077388
Orthogonality
Taking the derivative with respect to w :
2 Constraint
Set equal to 0 and left multiply by w :
1
1
0
0
108

## slide 109

Extending the Derivation to the Second PC (Bonus)
We can extend the derivation inductively to the next principal component:
4077388
Orthogonality
Taking the derivative with respect to w :
2 Constraint
Set equal to 0 and left multiply by w :
1
1
0
0
109

## slide 110

Discussing the Main Result
This implies that:
4077388
1. w is a unit eigenvector of the covariance matrix and
2. the error is minimized when w is the eigenvector with
the largest eigenvalue 𝜆
d k
d
Covariance
Eigenvalue
Matrix for X k W
*
n X - n Z
Eigenvalue Equation:
Eigenvector
Unitary constraint:
1
1
Recall: w is a row vector in our current derivation.
110

## slide 111

Take Away from the Optimization Framing
The principal components (PCs) are the unit eigenvectors of the covariance matrix with the
4077388
largest eigenvalues. These are the directions of maximum variance in the data.
PC1 WT
The dot product of each row in X and column in
represents a projection of a (X ,...,X ) data point onto the
1 d
x PC dimension given by the column.
2
d k k
d
=
x *
W
1
n n
T
X Z
Cols of Z are latent features.
Rows are "latent" observations.
principal
components
Assume centered.
(subtracted the mean)
111
*or standardized, if units of features differ a lot!

## slide 112

Geometry of projecting a point onto a PC dimension
X
2 4077388
Observation 1: x =0, x =1 → [0 1]
1 2
1/√2
PC1 direction: [1 1]T
1
As a unit vector:
[1/√2 1/√2]T
1/√2
X
1
Based on geometry, projected
This is confirmed by the dot product of the
observation 1 should have a distance of
feature vector and and PC1 unit vector.
1/√2 measured in the PC1 dimension
from 0. [0 1] [1/√2 1/√2]T = 1/√2
Intuition for why XWT projects the observations onto the PC vectors given by WT.
112

## slide 113

Geometry of projecting a point onto a PC dimension
X
2 4077388
Observation 2: [ 0.25 0.75 ]
1/√2
PC1 direction: [1 1]T
1
As a unit vector:
[1/√2 1/√2]T
1/√2
X
1
Based on geometry, projected
This is confirmed by the dot product of the
observation 2 should also have a
feature vector and and PC1 unit vector.
distance of 1/√2 measured in the PC1
dimension from 0. [0.25 0.75] [1/√2 1/√2]T = 1/√2
Intuition for why XWT projects the observations onto the PC vectors given by WT.
113

## slide 114

4077388
Singular Value Decomposition
PCA with SVD
Singular Value Centering Data and Computing Variance
Decomposition
Lecture 25, Data 100 Fall 2025
Useful reference for this lecture:
stats.stackexchange.com/questions/134282/relationshi
p-between-svd-and-pca-how-to-use-svd-to-perform-pca
114

## slide 115

SVD Pep Talk
Singular value decomposition ( SVD ) decomposes a matrix into a product of three matrices.
4077388
● We assume you have taken (or are taking) a linear algebra course.
● We will not explain SVD in its entirety—in particular, we will not prove:
○ How the SVD is computed
○ Why SVD is a valid decomposition of rectangular matrices
Today, we will only cover what is needed for PCA.
Checkout the EE16 notes for a deeper study of SVD:
eecs16b.org/notes/sp24/note15.pdf
115

## slide 116

Singular Value Decomposition
Singular value decomposition (SVD) describes a matrix decomposition into three matrices:
4077388
columns of U are diagonal matrix columns+rows of V
rank r ≤ d
orthonormal (i.e., unit of singular values , are orthonormal
Assume d < n.
length and orthogonal) ordered from
largest to smallest.
r positive singular
values. Remaining d-r
singular values are 0.
There are technically infinite possible factorizations, but if
singular values are distinct + in decreasing order then solution
space is constrained to shuffling columns of U and V.
116

## slide 117

NumPy SVD
U, S, Vt = np. linalg . svd (X, full_matrices = False ) [ documentation ] 4077388
"economy" or "compact" SVD
width height area Perim. -0.13 0.01 0.03 -0.21 -0.1 -0.07 -0.93 -0.34
197.39
2.97 1.35 24.78 8.64 0.09 -0.08 0.01 0.56 0.67 -0.37 -0.26 0.59
27.43
-3.03 -0.65 -15.22 -7.36 0.12 -0.13 0.09 -0.07 0.31 -0.64 0.26 -0.65
23.26
-4.03 -1.65 -20.22 -11.36 -0.03 0.18 0.01 -0.05 0.67 0.67 0 -0.33
0
3.97 -1.65 3.78 4.64 -0.26 -0.09 0.09 -0.06
d x d
3.97 3.35 48.78 14.64 0.12 -0.05 0.17 -0.05
d x d
-2.03 -3.65 -20.22 -11.36 0.09 0 0.1 -0.08
-1.03 -2.65 -15.22 -7.36 -0.04 0.01 0 -0.08
0.97 0.35 6.78 2.64 0.08 0.18 0.04 -0.05
(centered)
1.97 -3.65 -16.22 -3.36 0.03 0.19 0.02 -0.05 X is therefore rank 3 .
2.97 -2.65 -7.22 0.64 … … … …
… … … …
n x d
117
n x d

## slide 118

From SVD to PCA
1. Center the data matrix by subtracting the
4077388
mean of each attribute column.
2. To find v , the i-th principal component:
i
● v is a unit vector that linearly combines
the attributes.
Let’s now use SVD to compute the
● v gives a one-dimensional projection of
principal components .
the data.
● v is chosen to minimize the sum of
squared distances between each point
and its projection onto v.
● Choose v such that it is orthogonal to
all previous principal components.
118

## slide 119

4077388
Singular Value Decomposition
PCA with SVD
Centering Data and Computing Variance
PCA with SVD
Lecture 25, Data 100 Fall 2025
119

## slide 120

Computing Latent Vectors Using X * V
Constructing a 2 PC approximation (k=2). PCs as a "recipe" to make Z from features in X.
4077388
* =
PC1 PC2
width height area Perim. -0.1 0.67 0.31 0.67 -26.43 0.16
2.97 1.35 24.78 8.64 -0.07 -0.37 -0.64 0.67 17.05 -2.18
-3.03 -0.65 -15.22 -7.36 -0.93 -0.26 0.26 0 23.25 -3.54
-4.03 -1.65 -20.22 -11.36 -0.34 0.59 -0.65 -0.33 -5.38 5.03
3.97 -1.65 3.78 4.64 -51.09 -2.59
3.97 3.35 48.78 14.64 23.19 -1.45
-2.03 -3.65 -20.22 -11.36 … …
… … … …
120

## slide 121

From SVD to PCA
We have now shown that if we construct the singular value decomposition of X:
4077388
The first k columns of V (rows of VT) are the first k PCs. We construct the latent features (Z)
of X by projecting X onto the k PCs. We choose k! Often, k=2.
There is another way to
d k k
compute Z:
=
* d
PC "Recipe" of features
V[:,:k]
n n
X Z
U contains normalized columns
of Z. Scale up by S.
121
Dot products can be interpreted as projections → See end of Lecture 24.

## slide 122

Computing Latent Vectors Using U * S
Equivalent construction of Z! U cols are normalized Z cols. S "scales up" U cols to Z cols.
4077388
* =
-0.13 0.01 0.03 -0.21 -26.43 0.16
197.39
0.09 -0.08 0.01 0.56 17.05 -2.18
27.43
0.12 -0.13 0.09 -0.07 23.25 -3.54
23.26
-0.03 0.18 0.01 -0.05 -5.38 5.03
0
-0.26 -0.09 0.09 -0.06 -51.09 -2.59
0.12 -0.05 0.17 -0.05 23.19 -1.45
… … … … … …
122

## slide 123

Recovering the Data
Given the entire Z matrix we can recover the centered X by multiplying by VT:
4077388
This is like inverting our PC recipe → How do we combine our latent features (Z) to get back
our original features (X)?
If you choose k < r, where r is rank(X), you will only recover X approximately.
To recover the original (uncentered) X we would also need to add back the mean. 123

## slide 124

A Great Resource on This Topic: Steve Brunton's SVD Video Series (UW Prof)
Singular Value Decomposition Playlist
4077388
S. Brunton’s video on PCA
S. Brunton's video on SVD
● Extraordinarily clear.
● Videos cover the foundations,
applications, linear algebra, stats
and code.
● A masterpiece of teaching.
● Note: our d is his m (# of features). Unfortunately, his definition of
the Principal Components is
wrong (~8:30).
124

## slide 125

4077388
Demo
Computing
PCA using SVD
125

## slide 126

4077388
Singular Value Decomposition
Centering Data and
PCA with SVD
Computing Centering Data and Computing Variance
Variance
Lecture 25, Data 100 Fall 2025
126

## slide 127

Capturing Total Variance (from before)
We define the total variance of a data matrix width length area perimeter
4077388
as the sum of variances of attributes.
20 20 400 80
16 12 192 56
… … … …
24 12 288 72
Total Variance: 402.56 = 7.69 5.35 50.79 338.73
127

## slide 128

Variance and Singular Values
We define the total variance of a data matrix width length area perimeter
4077388
as the sum of variances of attributes.
20 20 400 80
16 12 192 56
… … … …
24 12 288 72
Total Variance: 402.56 = 7.69 5.35 50.79 338.73
Variance captured by PC1
The component score tells us the
variance captured by the ith principal 197.392/100=
197.4 0 0 0 → 389.63
component. The component scores are
0 27.43 0 0 → 27.432/100 = 7.52
the eigenvalues of the covariance matrix.
N is # of datapoints. 0 0 23.26 0 → 23.262/100 = 5.41
(ith singular value)2 0 0 0 0
ith component
=
Sum = 402.56. ✅
score
N 128

## slide 129

Variance Ratios
4077388
How do we compute an array of
variance ratios, where each
A. s / n # n is len(X), num features
element is the fraction that each
B. s ** 2 / n
PC contributes to total data
C. s / sum(s)
variance?
D. s**2 / sum(s**2)
E. Something else
Variance (i-th singular value)2
i-th component
= =
captured
score
n
by i-th PC
129

## slide 130

4077388
How do we compute an
array of variance ratios?
Click Present with Slido or install our Chrome extension to activate this poll
ⓘ
while presenting.

## slide 131

Variance Ratios
Variance (i-th singular value)2 4077388
i-th component
= =
captured
score
n
by i-th PC
= s**2 / sum(s**2)
How do we compute an array of
variance ratios, where each element A. s / n # n is len(X), num features
is the fraction that each principal B. s ** 2 / n
component contributes to total data C. s / sum(s)
variance? ✅ s**2 / sum(s**2)
E. Something else
131

## slide 132

How PCA Transforms Data, Visually
PCA first centers the data matrix, then rotates it so that the direction with the greatest
4077388
variance is aligned with the x-axis. [ We saw this "changing frame of reference" earlier. ]
center V
Rotate by
132

## slide 133

Principal Components
● Principal components are all orthogonal to each other
4077388
○ Why? Recall that the columns of V are orthonormal!
● Principal Components are axis-aligned
○ If we plot two PCs on a 2D plane, one will lie on the x-axis, the other on the y-axis
X
● The latent factors are obtained by projecting onto the principal components
133133

## slide 134

Centering and Standardizing the Data
When running PCA it is important to center the data (ensure data is centered at 0):
4077388
X = X - np.mean(X, axis = 0)
● The sklearn PCA code does this automatically!
You should also consider standardizing your data:
X = (X - np.mean(X, axis = 0)) / np.std(X, axis = 0)
● The sklearn PCA code does not do this automatically
● Standardizing puts all cols on same scale (e.g., X=0.5 has same meaning across cols)
● You should not standardize your data if the units are all the same (e.g., all 0/1 cols)
134
