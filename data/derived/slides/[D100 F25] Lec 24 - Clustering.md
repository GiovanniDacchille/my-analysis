# [D100 F25] Lec 24 - Clustering

- Source: `data/raw/data100/slides/[D100 F25] Lec 24 - Clustering.pdf`
- SHA-256: `0E8DD5B65A0C3C3DC36788B45D4A1A2525813D243F8D84E194098586172C231A`
- Pages: 75

## slide 1

7062523
Join at slido.com
#7062523
Click Present with Slido or install our Chrome extension to display joining
ⓘ
instructions for participants while presenting.

## slide 2

7062523
Lecture 24
Clustering
Using clustering algorithms to identify patterns in our data.
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
2

## slide 3

Data 100 Course Evaluation
If you complete the official course evaluation for Data 100, you will get 0.5% extra credit 7062523
points added to your grade.
If 90% of the class submits, then everyone who submitted will receive an additional 0.5%
extra credit points on their final grade.
The Data 100 survey in Project B2 has similar questions. To save time, do both surveys at the
same time!
3

## slide 4

Announcements
Project B1 due tonight. 7062523
Project B2 due one week from today (Tuesday 12/9).
Midterm Retake signups released Wednesday.
● We’ll send out an announcement when they go live.
Guest Lecture on Tuesday 12/9 11am-12:30pm in Wheeler 150. Optional attendance.
● Featuring staff data scientist Ben Packer !
● Will talk about past projects and data science recruiting.
● No recording or livestream. Only in-person!
Final Exam Review on Thursday 12/11 11am-12:30pm in Wheeler 150. Optional attendance.
● Recorded and live-streamed
4

## slide 5

7062523
Introduction to Clustering
Taxonomy of Clustering Approaches
K-Means Clustering
Minimizing Inertia
Hierarchical Agglomerative Clustering
Picking K
Today’s Roadmap
Lecture 24, Data 100 Fall 2025
5

## slide 6

Taxonomy of Machine Learning
7062523
Data
Labeled
Supervised Learning
Quantitative Categorical
“Supervised Learning”: Create a function that maps
Response Response
inputs to outputs.
Regression Classification ● Model is trained on example input and output
pairs. Each pair consists of:
○ Input vector (features)
○ Output value (label).
● Regression: Output value is quantitative.
Data 8: Nearest Neighbors
● Classification: Output value is categorical.
Earlier: Logistic Regression
6

## slide 7

Review: Taxonomy of Machine Learning
7062523
Unlabeled
In “Unsupervised Learning”: Data
● Goal is to identify patterns in
Unsupervised Learning
unlabeled data.
○ We do not have
input/output pairs.
Dimensionality Reduction Clustering
Thursday: Principal Today: KMeans Clustering
Component Analysis Agglomerative Clustering
7

## slide 8

Image Compression with Clustering
Why image compression? 7062523
● Digital images consume significant storage.
● Reducing # of colors reduces storage size.
Example: Group similar colors (pixels) into clusters.
Six distinct colors in original image:
New avg. New avg.
color 1 color 2
Compute the centroid of each cluster (i.e., mean color
of the group).
● Replace each pixel with the color associated with
its cluster centroid. You pick # of colors!
8

## slide 9

Clustering in Social Networks
Social networks: Identify groups of individuals who interact more frequently. 7062523
Clusters help describe network behavior, predict relationships, and recommend connections.
Shown here is a synthetic graph representing interactions in a club.
● Nodes = Members of the club.
● Edges = Interactions between members.
9

## slide 10

Clustering in Climate Science
Clustering can reveal global and regional climate trends. 7062523
Examples:
● Climate zone identification
● Weather pattern analysis
● Environmental monitoring
10

## slide 11

7062523
Introduction to Clustering
Taxonomy of Clustering Approaches
K-Means Clustering
Taxonomy of
Minimizing Inertia
Clustering Hierarchical Agglomerative Clustering
Picking K
Approaches
Lecture 24, Data 100 Fall 2025
11

## slide 12

Taxonomy of Clustering Approaches
7062523
Clustering
Approaches
Hierarchical Partitional
Approaches Approaches
Single Average Complete Graph Expectation Mode
K-Means
Link Link Link Theoretic Maximization Seeking
Group data into nested clusters Identify a set of distinct clusters.
12

## slide 13

Taxonomy of Clustering Approaches
7062523
Clustering
Approaches
Hierarchical Partitional
Approaches Approaches
Single Average Complete Graph Expectation Mode
K-Means
Link Link Link Theoretic Maximization Seeking
Group data into nested clusters Identify a set of distinct clusters.
13

## slide 14

7062523
Introduction to Clustering
Taxonomy of Clustering Approaches
K-Means Clustering
Minimizing Inertia
K-Means Hierarchical Agglomerative Clustering
Picking K
Clustering
Lecture 24, Data 100 Fall 2025
14

## slide 15

K-Means Clustering
Most popular clustering approach. The algorithm: 7062523
● Pick an arbitrary k , and randomly place k "centers" , each a different color.
● Repeat until convergence:
○ Color points according to the closest center.
○ Move center for each color to center of points with that color.
Raw data →
15

## slide 16

K-Means Clustering
Most popular clustering approach. The algorithm: 7062523
● Pick an arbitrary k , and randomly place k "centers" , each a different color.
● Repeat until convergence:
○ Color points according to the closest center.
○ Move center for each color to center of points with that color.
Iteration: 0
Cluster centers are often
Initial random called centroids.
placement of k=2
centers
16

## slide 17

K-Means Clustering
Most popular clustering approach. The algorithm: 7062523
● Pick an arbitrary k , and randomly place k "centers" , each a different color.
● Repeat until convergence:
○ Color points according to the closest center.
○ Move center for each color to center of points with that color.
Iteration: 0
Data colored by
closest center
17

## slide 18

K-Means Clustering
Most popular clustering approach. The algorithm: 7062523
● Pick an arbitrary k , and randomly place k "centers" , each a different color.
● Repeat until convergence:
○ Color points according to the closest center.
○ Move center for each color to center of points with that color.
Iteration: 0
Where should the
centers go next?
18

## slide 19

K-Means Clustering
Most popular clustering approach. The algorithm: 7062523
● Pick an arbitrary k , and randomly place k "centers" , each a different color.
● Repeat until convergence:
○ Color points according to the closest center.
○ Move center for each color to center of points with that color.
Iteration: 1
Centers moved to
their new homes
19

## slide 20

K-Means Clustering
Most popular clustering approach. The algorithm: 7062523
● Pick an arbitrary k , and randomly place k "centers" , each a different color.
● Repeat until convergence:
○ Color points according to the closest center.
○ Move center for each color to center of points with that color.
Iteration: 1
Data colored by
closest center (in
new position)
20

## slide 21

K-Means Clustering
Most popular clustering approach. The algorithm: 7062523
● Pick an arbitrary k , and randomly place k "centers" , each a different color.
● Repeat until convergence:
○ Color points according to the closest center.
○ Move center for each color to center of points with that color.
Iteration: 2
Centers moved to
new position
21

## slide 22

K-Means Clustering
Most popular clustering approach. The algorithm: 7062523
● Pick an arbitrary k , and randomly place k "centers" , each a different color.
● Repeat until convergence:
○ Color points according to the closest center.
○ Move center for each color to center of points with that color.
Iteration: 3
Data colored by
closest center (in
new position)
22

## slide 23

K-Means Clustering
Most popular clustering approach. The algorithm: 7062523
● Pick an arbitrary k , and randomly place k "centers" , each a different color.
● Repeat until convergence:
○ Color points according to the closest center.
○ Move center for each color to center of points with that color.
Iteration: 4
Centers moved to
new position
23

## slide 24

K-Means Clustering
Most popular clustering approach. The algorithm: 7062523
● Pick an arbitrary k , and randomly place k "centers" , each a different color.
● Repeat until convergence:
○ Color points according to the closest center.
○ Move center for each color to center of points with that color.
Iteration: 4
Data colored by
closest center (in
new position)
24

## slide 25

K-Means Clustering
Most popular clustering approach. The algorithm: 7062523
● Pick an arbitrary k , and randomly place k "centers" , each a different color.
● Repeat until convergence:
○ Color points according to the closest center.
○ Move center for each color to center of points with that color.
Iteration: 5
Centers moved to
new position
25

## slide 26

K-Means Clustering
Most popular clustering approach. The algorithm: 7062523
● Pick an arbitrary k , and randomly place k "centers" , each a different color.
● Repeat until convergence:
○ Color points according to the closest center.
○ Move center for each color to center of points with that color.
Iteration: 5
Data colored by
closest center (in
new position)
26

## slide 27

K-Means Clustering
7062523
Iteration: 4 Iteration: 5
Above, we see the results after iteration 4 and 5:
● Centers moved slightly between iteration 4 and 5.
● But no points changed color. If we tried iteration 6, the centers won’t move at all.
● Once cluster assignments stop changing, k-means has converged. Convergence is
guaranteed, except in very odd edge cases.
27

## slide 28

K-Means vs. K-Nearest Neighbors
Quick note: K-Means is a totally different algorithm than “ K-Nearest Neighbors ”. 7062523
● K-Means : Clustering!
○ Assigns each point to one of K clusters.
● K-Nearest Neighbors : Classification (or less often, Regression)!
○ Predict the most common class among the k-nearest data points in the training set.
○ Covered in Data 8.
The names may be similar, but there isn’t really anything in common.
28

## slide 29

7062523
Introduction to Clustering
Taxonomy of Clustering Approaches
K-Means Clustering
Minimizing Inertia
Hierarchical Agglomerative Clustering
Picking K
Minimizing Inertia
Lecture 24, Data 100 Fall 2025
29

## slide 30

K-Means Clustering for K = 4
Below is an example of an output for K=4: 7062523
30

## slide 31

K-Means Clustering for K = 4
Depending on random initialization of cluster centers, you may get different clusters! 7062523
random.seed(25) random.seed(29) random.seed(40)
(A) (B) (C)
Which is best?
31

## slide 32

7062523
With K = 4, which of the
following options shows a
better clustering output?
ⓘ Start presenting to display the poll results on this slide.

## slide 33

K-Means Clustering for K = 4
Each time you run K-Means, you get a different output, depending on where centers started. 7062523
random.seed(25) random.seed(29) random.seed(40)
(A) (B) (C)
Which is best?
● One approach: Define some sort of loss function.
Goal: Come up with a loss function for clustering.
● What is “good” about the leftmost clustering, but “bad” about the right clustering?
33

## slide 34

K-Means Clustering for K = 4
To evaluate different clustering results, we need a loss function. 7062523
Two common loss functions:
● Inertia : Sum of squared distances from each data point to its center.
● Distortion : Weighted sum of squared distances from each data point to its center, where
each point is weighted inversely to the total # of points in its cluster.
Inertia : 0.472 + 0.192 + 0.342 +
0.25 0.44 0.252 + 0.582 + 0.362 + 0.442
0.36
0.58
Distortion : (0.472 + 0.192 + 0.342) / 3 +
(0.252 + 0.582 + 0.362 + 0.442) / 4
0.19
0.47
0.34
34

## slide 35

K-Means Clustering for K = 4
Each time you run K-Means, you will likely see a different output: 7062523
random.seed(25) random.seed(29) random.seed(40)
Inertia: 44.88 Inertia: 45.87 Inertia: 54.27
Leftmost clustering is best (inertia: 44.88) and rightmost clustering (inertia: 54.27) is worst.
35

## slide 36

K-Means and Inertia
Can think of K-means as a pair of optimizers that take turns: 7062523
1. First optimizer:
○ Hold cluster centers constant, optimize colors.
○ Assign points to closest cluster center.
2. Second optimizer:
○ Hold colors constant, optimize centers.
○ Move center to average of assigned points.
Why does the average of the assigned points minimize
inertia? Same reason the mean minimizes the sum of
squared errors in the constant model!
36

## slide 37

H
o
w
to D
o
c n
h o
a
n t
g e 7062523
e d
it
th
e
d
e
s
ig
n
What is the inertia when K = # of data
points? Recall that inertia is the sum of
squared distances from each point to its
cluster center.
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 38

Overfitting in K-means
If K = # of data points, then every data point will be in its own cluster. 7062523
The distance from each point to its cluster center is 0. So, inertia = 0.
This just like fitting a high degree polynomial that touches every point. Overfitting!
Later, we will discuss how to pick an optimal K. For now, consider a different problem: For a
fixed value of K, how do we find globally optimal clusters?
38

## slide 39

Optimizing Inertia
Hard problem: Give an algorithm that optimizes inertia for a particular value of K. 7062523
● Your algorithm should return the EXACT best centers and colors.
● Don’t worry about runtime.
A “coloring” is just a choice of color for every point, e.g., point
1 = red, point 2 = green, point 3 = orange, point 4 = blue
Algorithm:
● For all possible kn colorings :
○ Compute the k centers for that coloring.
○ Compute the inertia for the k centers.
■ If current inertia is better than best known, write down the current centers and coloring
and call that the new best known.
No better algorithm has been found for solving the problem of minimizing exactly.
For those who know what this means:
K-Means is known to be an NP-hard problem
39

## slide 40

K-Means
Which clustering result do you like better? 7062523
(A) (B)
40

## slide 41

7062523
Which clustering result do
you like better?
ⓘ Start presenting to display the poll results on this slide.

## slide 42

K-Means
Which clustering result do you like better? 7062523
Longer!
Shorter!
(A) (B)
Inertia: 94.41
Inertia: 87.28
K-means prefers the cluster on the right side of this slide.
● Why is the inertia (i.e., sum of squared distances) on the right side lower?
● Do you agree that the rightmost clustering is better?
42

## slide 43

7062523
Interlude
Lecture 24, Data 100 Fall 2025
43

## slide 44

7062523
Introduction to Clustering
Taxonomy of Clustering Approaches
K-Means Clustering
Hierarchical
Minimizing Inertia
Agglomerative Hierarchical Agglomerative Clustering
Picking K
Clustering
Lecture 24, Data 100 Fall 2025
44

## slide 45

Hierarchical Agglomerative Clustering
Scary name, but very intuitive process! 7062523
1. Start with every data point as its own cluster.
2. Sequentially merge the most similar clusters until we have just one giant cluster.
This is called a bottom-up or agglomerative method.
● The linkage criterion determines the order of combining clusters.
Source: drive5.com/usearch/manual/agg.html
45

## slide 46

Approaches for Merging Clusters: Linkage Criteria
Single linkage: Min distance between two points in different clusters determines next merge. 7062523
Single-Link Example
46

## slide 47

Approaches for Merging Clusters: Linkage Criteria
Single linkage: Min distance between two points in different clusters determines next merge. 7062523
Average linkage: Average of all pairwise distance between clusters determines next merge.
Complete linkage: For every pair of clusters, compute max distance between any two points.
Merge the cluster pair with the smallest max distance.
Single-Link Example Complete-Link Example
47

## slide 48

Agglomerative Clustering - Complete Linkage
When the algorithm starts, every data point is in its own cluster. 7062523
● Below, there are 12 data points, so 12 clusters.
48

## slide 49

Agglomerative Clustering - Complete Linkage
Closest clusters are 10 and 11, so merge them. 7062523
These two points
become a cluster!
49

## slide 50

Agglomerative Clustering - Complete Linkage
Next two closest are 0 and 4, so merge them. 7062523
50

## slide 51

Agglomerative Clustering - Complete Linkage
Next two closest are 1 and 5, so merge them. 7062523
● Then, we can merge 7 and 9. But, now it's not trivial to determine closeness!
51

## slide 52

Agglomerative Clustering - Complete Linkage
What is the distance between clusters 0 and 3? 7062523
● Complete-Link approach: Use max distance of any two points in the pair.
52

## slide 53

Agglomerative Clustering - Complete Linkage
What is the distance between clusters 0 and 3? 7062523
● Complete-Link approach: Use max distance of any two points in the pair.
and 5!
53

## slide 54

Agglomerative Clustering - Complete Linkage
Next two closest are 0 and 3, so merge them. 7062523
● But, now that 0 and 3 are merged, the max distance from cluster 6 changes!
54

## slide 55

Agglomerative Clustering - Complete Linkage
Next two closest are 1 and 10, so merge them. 7062523
55

## slide 56

Agglomerative Clustering - Complete Linkage
Next two closest are 0 and 7, so merge them. 7062523
56

## slide 57

Agglomerative Clustering - Complete Linkage
Next two closest are 0 and 6, so merge them. 7062523
57

## slide 58

Agglomerative Clustering - Complete Linkage
Next two closest are 0 and 2, so merge them. 7062523
58

## slide 59

Agglomerative Clustering - Complete Linkage
Which finally leads to having two clusters. Final merge is easy! 7062523
59

## slide 60

Agglomerative Clustering - Complete Linkage
On the full dataset, our agglomerative clustering algorithm gets the “correct” output. 7062523
60

## slide 61

Clustering and Dendrograms
Agglomerative clustering is one form of “hierarchical clustering.” Bioinformatics
7062523
● Each cluster is a tree. History of merging!
Can visualize merging hierarchy, resulting in a “dendrogram.”
● Won’t discuss in detail, but you might see these in the wild.
degrem
nehw
ecnatsiD
61

## slide 62

7062523
Introduction to Clustering
Taxonomy of Clustering Approaches
K-Means Clustering
Minimizing Inertia
Hierarchical Agglomerative Clustering
Picking K
Picking K
Lecture 24, Data 100 Fall 2025
62

## slide 63

Picking K
The algorithms from today require us to pick a value of K before we start. 7062523
● But how do we pick K?
Often, the best K is subjective:
● How many clusters are there in this plot of U.S.
states?
We will learn about PCs in the next lecture! 63

## slide 64

Picking K: Elbow Method
For K-Means, one approach is to plot inertia versus many different K values. 7062523
● Pick the K at the “elbow”, where we get diminishing returns to increasing K.
● But, data often lacks an elbow!
64

## slide 65

How to Use A Dendrogram to Pick K
The algorithm starts with the individual data points at the bottom. 7062523
● When two points are merged, they are bridged in the dendrogram.
● The y-axis reports the distance between points/clusters when they are merged.
Cut the dendrogram just before the first "big" gap between the horizontal lines.
● The number of cut lines represents the optimal K.
degrem
With less than four
clusters, we are forced
nehw
to merge dissimilar
clusters.
ecnatsiD
65

## slide 66

Silhouette Scores
To evaluate how “well-clustered” a specific data point is, we use the “silhouette score”. 7062523
● High score : Close to points in its own cluster. Far from points in other clusters.
● Low score : Far from points in its own cluster. Close to points in other clusters.
For a single data point, compute:
A = Mean distance to points in same cluster.
B = Mean distance to points in nearest cluster.
We want small A and big B.
High score point
Silhouette score S is:
Low score point
● S = (B - A) / max(A, B)
66

## slide 67

7062523
What is the highest possible value of the
silhouette score? Think about edge
cases for A and B.
ⓘ Start presenting to display the poll results on this slide.

## slide 68

Silhouette Scores
For a single data point X, compute: 7062523
● A = Mean distance to points in same cluster.
● B = Mean distance to points in nearest cluster.
● S = (B - A) / max(A, B).
Big S → Big B and small A.
Big B → Nearest cluster should be far away.
Small A → Make own cluster really tight.
If every point in point X’s cluster was at the
exact same location as point X, then A=0.
B
S = (B - 0) / B = 1
68

## slide 69

7062523
Can the value of S be
negative?
ⓘ Start presenting to display the poll results on this slide.

## slide 70

Silhouette Scores
For a single data point X, compute: 7062523
● A = Mean distance to points in same cluster.
● B = Mean distance to points in nearest cluster.
● S = (B - A) / max(A, B).
Can S be negative?
● Yes. If average distance to X’s clustermates
> average distance to points in nearest
cluster (i.e., A > B).
● Example: The “low score” point on the left
has S = -0.13
High score point
Low score point
70

## slide 71

Evaluating Clustering
To evaluate different clustering results, we need a loss function. 7062523
We discussed:
● Inertia : Sum of squared distances from each data point to its center.
○ Lower inertia indicates tighter clusters.
○ Inertia always decreases as k increases, so it doesn’t penalize overfitting.
○ Inertia doesn’t consider whether clusters are well-separated or non-spherical.
○ Use the elbow method to find optimal number of clusters.
● Silhouette Score : Silhouette score evaluates how well a point fits within its cluster versus
how poorly it fits into neighboring clusters.
○ A higher silhouette score indicates better-defined and separated clusters.
○ Useful when comparing clustering results for different values of k.
○ Negative silhouette scores can highlight misclassified points or overlapping clusters.
○ Assumes convex clusters and computationally expensive.
71

## slide 72

Silhouette Plot
We can plot the Silhouette Scores for all of our data points. 7062523
● Points with large silhouette scores are deeply embedded in their cluster. We want this!
● Red dotted line shows the average.
Orange Cluster
Blue Cluster
High score point
Low score point High score point
Low score point
72

## slide 73

Silhouette Scores, K = 2 vs. K = 3
7062523
Orange Cluster
Average silhouette score
is higher → Better
clusters.
Blue Cluster
Green Cluster
Average silhouette score
Orange Cluster →
is lower Worse
clusters.
Blue Cluster
73

## slide 74

Picking K: Real World Metrics (Example via Andrew Ng)
Real world metrics can guide the choice of K. Assume that you have a T-shirt production line 7062523
and need to decide which T-shirt sizes to produce.
Perform 2 clusterings:
● Cluster customer heights+weights with K = 3 to design Small, Medium, and Large shirts.
● Cluster heights+weights with K = 5 to design XS, S, M, L, and XL shirts.
To pick K:
● Consider projected costs and sales for the 2 different K's.
● Pick the one that maximizes profit.
74

## slide 75

7062523
Lecture 24
Clustering
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
75
