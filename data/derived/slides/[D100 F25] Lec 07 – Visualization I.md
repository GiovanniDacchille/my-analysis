# [D100 F25] Lec 07 – Visualization I

- Source: `data/raw/data100/slides/[D100 F25] Lec 07 – Visualization I.pdf`
- SHA-256: `D25100D7987BFE8C65D00C9EC9B00CED2B17CBFD06D99E131F019CC6E260E9B3`
- Pages: 61

## slide 1

3738851
Join at slido.com
#3738851
Click Present with Slido or install our Chrome extension to display joining
ⓘ
instructions for participants while presenting.

## slide 2

Feedback about open-ended Q5 in HW 2B? Love it? Hate 3738851
it? Tell us! Your feedback may influence future Qs.
shorturl.at/bNHJw
LECTURE 7
Visualization I
Visualizing distributions and KDEs
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
2

## slide 3

📣 Announcements
Homework 2B due today! 3738851
Small-Group Tutoring Sign Ups will remain open until September 26th @ 11:59 PM
● There is still time to join a Thursday or Friday session → We're almost full!
Reminder: Josh has office hours in Evans 421 after every lecture. No prep required!!
● Good opportunity to talk about the open-ended Q in HW2B 🙂
● HW debugging question? Best to go to staff OH. Calendar here .
Feedback about open-ended Q5 in HW 2B? Love it? Hate
it? Tell us! Your feedback may influence future Qs.
shorturl.at/bNHJw 3

## slide 4

3738851
Understand the theories behind effective
visualizations and start to generate plots
of our own
• The necessary "pre-thinking" before
creating a plot
Goals for this
• Python libraries for visualizing data
Lecture
Lecture 7, Data 100 Fall 2025
4

## slide 5

Where Are We?
3738851
?
Question & Data
Problem Acquisition
Formulation
Prediction and Exploratory
Inference Data Analysis
Reports, Decisions,
and Solutions
(today)
Plots and variables
Data Wrangling Working with Text Data Viz principles
seaborn
Intro to EDA Regular Expressions Transformations
KDE
5
(Part I: Processing Data) (Part II: Visualizing and Reporting Data)

## slide 6

3738851
• Visualization
• Goals of visualization
• Visualizing distributions
• Kernel density estimation (KDE)
Agenda
Lecture 7, Data 100 Fall 2025
6

## slide 7

3738851
• Visualization
• Goals of visualization
• Visualizing distributions
• Kernel density estimation (KDE)
Goals of
Visualization
Lecture 7, Data 100 Fall 2025
7

## slide 8

Visualizations in Data 8 (and Data 100, so far)
You have worked with several types of visualizations so far. 3738851
Line plot Scatterplot Histogram from Homework #1
What did these plots achieve?
● High-level summary of a complex dataset.
● Communicate trends to viewers.
8

## slide 9

Goals of Data Visualization
Goal 1: To help your own understanding of your data/results. 3738851
● Essential part of EDA.
● Summarize trends visually.
● Lightweight, iterative, and flexible.
What do these goals imply?
Visualizations aren't a matter of
Goal 2: To communicate results/conclusions to others .
making "pretty" pictures.
● Highly editorial and selective.
We need to do a lot of thinking about
● Be thoughtful and careful!
what stylistic choices communicate
● Fine-tuned to achieve a communications goal.
ideas most effectively.
● Considerations: clarity, accessibility, and context.
9

## slide 10

Goals of Data Visualization ("Data Viz")
3738851
Visualizations aren't a matter of making "pretty" pictures.
We need to think hard about what stylistic choices communicate ideas most effectively.
1st half of Data 100 viz: Choosing the "right" plot 2nd half of Data 100 viz: Stylizing plots
● Different plots for different variable types ● Transformations of visual data
● Frameworks+code required to generate ● Context through labels and c o l o r
Big mindset change: Minimize your audience's cognitive burden by shouldering that burden yourself. You want to make your
plot so smooth+intuitive that the reader spends little to no time thinking about how hard you worked. Don't make lazy plots.
10

## slide 11

3738851
• Visualization
• Goals of visualization
• Visualizing distributions
• Kernel density estimation (KDE)
Visualizing
Distributions
Lecture 7, Data 100 Fall 2025
11

## slide 12

Distributions
A univariate distribution describes: 3123588
Cal Undergrad Major # of Degrees (2024)
● The set of possible values of one variable.
Computer Science 891
● The frequency of each value.
Data Science 846
Economics 678
Counts should sum to the total # of datapoints.
. . . . . . Source
Example distribution
Percentages should sum to 100%.
Technical note: This is the description of a discrete univariate distribution. We will not work much with continuous distributions in Data 100.
12

## slide 13

3123588
Does this chart show a
distribution?
Click Present with Slido or install our Chrome extension to activate this poll
ⓘ
while presenting.

## slide 14

33713283855818
Does this chart show a distribution?
No.
The chart shows percentages of
individuals in different categories.
But, this is not a distribution because
categories overlap. See fine print!
The percentages do not sum to 100%.
14

## slide 15

3738851
Does this chart show a
distribution?
Click Present with Slido or install our Chrome extension to activate this poll
ⓘ
while presenting.

## slide 16

33713283855818
Does this chart show a distribution?
Yes!
The values are the proportions of
individuals in each category.
Each individual is in exactly one category.
The total percentage is 100%.
16

## slide 17

Variable Types Should Inform Plot Choice
Some plots are better suited for particular types of variables. Our friends from Lecture 5! 3123588
Variable
Quantitative Qualitative
Ordinal Nominal
Step 1 of visualization: Pick the variables to visualize. Then, select an appropriate plot type.
17

## slide 18

Bar Plots: Distributions of Qualitative Variables
Bar plots are the most common way of displaying data summarizing a qualitative variable. 3738851
Variable
Quantitative Qualitative
Ordinal Nominal
Only bar length matters. Sometimes colors are just
Horizontal bars are often Width does not! pretty! But, avoid chart junk .
Color can be used for groups.
preferable to vertical bars !
18

## slide 19

World Bank Dataset
We will be using the wb dataset about world countries for most of our work today. 3738851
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
n t 3738851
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
What is the granularity of
the World Bank dataset?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 21

World Bank Dataset
We will be using the wb dataset about world countries for most of our work today. 3738851
● Granularity is one row per country.
21

## slide 22

Generating Bar Plots: matplotlib
In Data 100, we will use three libraries to make plots: matplotlib , seaborn , and plotly . 3738851
Most matplotlib plotting functions follow the same structure: Pass in a sequence (list,
array, or series) of x-axis values, and a sequence of y-axis values.
matplotlib alias is plt
import matplotlib.pyplot as plt
plt. example_plotting_function (x_values, y_values)
To add labels and a title:
plt. xlabel ( "x axis label" )
plt. ylabel ( "y axis label" )
plt. title ( "Title of the plot" );
22

## slide 23

Generating Bar Plots: matplotlib
3738851
To create a bar plot in matplotlib: plt.bar(___)
[ Documentation ]
continents = wb[ "Continent" ]. value_counts ()
plt.bar(continents. index , continents. values );
x values y values
23

## slide 24

Generating Bar Plots: pandas Native Plotting
3738851
To create a bar plot in native pandas: . plot (kind= 'bar' )
wb[ "Continent" ]. value_counts (). plot (kind= 'bar' )
In general, don't use pandas for anything but basic+default plots in EDA.
24

## slide 25

Generating Bar Plots: seaborn
3738851
seaborn has different syntax: Pass in a DataFrame and specify which column(s) to plot.
Seaborn alias is sns ( This is why )
import seaborn as sns
sns. example_plotting_function (data=df, x= "x_col" , y= "y_col" )
To add labels and a title, use the same syntax as before:
plt. xlabel ( "x axis label" )
plt. ylabel ( "y axis label" )
plt. title ( "Title of the plot" );
seaborn is actually just matplotlib under the hood, but with an easier-to-use interface for working with DataFrames
and creating certain types of plots.
25

## slide 26

Generating Bar Plots: seaborn
To create a bar plot in seaborn: sns.countplot(___) 3738851
[ Documentation ]
countplot operates at a
higher level of abstraction!
You give it the entire
DataFrame and it does the
counting for you.
import seaborn as sns
sns. countplot (data=wb, x= "Continent" );
26

## slide 27

Distributions of Quantitative Variables
Why are bar plots only appropriate for qualitative variables, and not quantitative? 3738851
Consider the distribution of gross national income per capita, as a bar chart:
A bar plot has a separate bar for
each unique x-axis value.
There are almost as many bars as
data points! Not helpful.
27

## slide 28

Distributions of Quantitative Variables
Appropriate plots for continuous quantitative variables: 3738851
Violin plot
Box plot Histogram
Variable
Quantitative Qualitative
Ordinal Nominal
28

## slide 29

Histograms
A histogram: 3738851
● Groups datapoints with similar values into shared bins.
● Each bin's area (not height!) is the percentage of all datapoints it contains (as in Data 8 ).
The first bin has a width of $16410
and a height (density) of 4.77 x 10-5
This means that it contains 16410 x (4.77 x 10-5) = 78.3%
of all datapoints in the dataset.
Why use density and not percentage? With density, y-axis does not change scale if bin widths change.
29
Density is not probability. Density is important for continuous distributions, which we don't work with much in Data 100. See Data 140!

## slide 30

Histograms in Code
In matplotlib [ Documentation ]: plt. hist (x_values, density= True ) 3738851
In seaborn [ Documentation ]: sns. histplot (data=df, x= "x_column" , stat= "density" )
matplotlib seaborn
30

## slide 31

Overlaid Histograms
Overlay histograms to compare quantitative distributions across qualitative categories. 3738851
The hue parameter of seaborn plotting functions sets
the column that should be used to determine color.
sns. histplot (data=wb, hue= "Hemisphere" ,
x= "Gross national income…" )
Always include a legend when color is used to
encode information!
31

## slide 32

Interpreting Histograms
The skew of a histogram describes the direction in which its "tail" extends. 3738851
Right/positive skew → Mean > Median Left/negative skew → Mean < Median
P
Looks like a P on its side
→ P for positive skew!
A long right tail A long left tail
32

## slide 33

Interpreting Histograms
The mode is the most frequent value of a distribution. 3738851
● A distribution with one clear peak is called unimodal.
● Two peaks: bimodal.
Bimodal?
● More peaks: multimodal.
Unimodal
33

## slide 34

Quartiles
For a quantitative variable: 3738851
● 1st quartile (Q1): 25th percentile.
● 2nd quartile: 50th percentile (median).
● 3rd quartile (Q3): 75th percentile.
The interval [Q1, Q3] contains "middle 50%" of data.
Outliers →
Interquartile range (IQR) measures spread. ← Outliers
● IQR = Q3 - Q1.
Q1 Q3
Definition of an outlier:
● Values > Q3 + 1.5 * IQR
● Values < Q1 - 1.5 * IQR The length of this
region is the IQR
Why 1.5? "I was present when Dr. John Tukey gave a talk, and he was asked... why 1.5 was chosen [for the IQR 34
multiplier].... what he [Tukey] said was [that] 2 was too big... and 1 was too small... and 1.5 was just right."

## slide 35

Box Plots
Outliers (> Q3 + 1.5*IQR) 3738851
Whisker: Largest actual value that is not an outlier.
3rd quartile (75th percentile)
2nd quartile (median)
1st quartile (25th percentile)
Whisker: Smallest actual value that is not an outlier.
Outliers (< Q1 - 1.5*IQR)
sns. boxplot (data=wb, y= "Gross domestic product: % growth : 2016" ) 35

## slide 36

H
o
w
to D
o
c n
h o
a
n t 3738851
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
What's the minimum
possible length of a boxplot
whisker?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 37

Hypothetical Slido boxplot
Outliers (> Q3 + 1.5*IQR) 3738851
No Upper Whisker! All values above Q3 are outliers.
Q3
Q1
No Lower Whisker! All values below Q1 are outliers.
Outliers (< Q1 - 1.5*IQR)
37

## slide 38

Side-by-side Box Plots
What if we wanted to incorporate a qualitative variable as well? For example, compare the 3738851
distribution of a quantitative variable across different qualitative categories.
sns. boxplot (data=wb, x= "Continent" , y= "Gross domestic product: % growth : 2016" );
Note: Color has no
GDP growth: meaning here!
quantitative seaborn defaults to
different colors.
38
Continent: qualitative nominal

## slide 39

Violin Plots
3738851
Violin plots are box plots with smoothed density
curves → We will learn to make these soon!
● The width indicates the density of points.
● Q1, median, Q3, and "whiskers" are still
present – look closely!
sns. violinplot (data=wb, y= "Gross domestic product: % growth : 2016" ) 39

## slide 40

H
o
w
to D
o
c n
h o
a
n t 3738851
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
Which of the following can
show the modality of a
distribution?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 41

Box plots cannot show modality
3738851
Boxplots cannot show all
regions with a locally higher
density of data points.
41

## slide 42

Comparing box plots and Violin Plots
3738851
Width → Width →
No meaning! Density of
data points!
sns. boxplot (data=df, y= "y_variable" ); sns. violinplot (data=df, y = "y_variable" );
[ Documentation ] [ Documentation ]
42

## slide 43

Choosing the appropriate plot
3738851
From Veridical Data Science → Brand new book on practical data science (free+online!)
43

## slide 44

data-to-viz.com → A beautiful
Feedback about
resource for exploring plots!
open-ended Q5 in HW 3738851
2B? Love it? Hate it? Tell
us! Your feedback may
influence future Qs.
shorturl.at/bNHJw
2-min stretch!
44

## slide 45

3738851
• Visualization
• Goals of visualization
• Visualizing distributions
• Kernel density estimation (KDE)
Kernel Density
Estimation (KDE)
Lecture 7, Data 100 Fall 2025
45

## slide 46

Kernel Density Estimation (KDE): Intuition
Sometimes, we want to identify general trends of a distribution, rather than focus on details. 3123588
Smoothing a distribution helps generalize the structure of the data and reduce noise.
A KDE curve and histogram for the same data
Idea: Approximate the data-generating distribution.
1. Assign an “error range” (kernel) to each data
point, to account for randomness in sampling.
2. Sum up the kernels across all data points.
3. Scale the resulting distribution to have area=1.
46

## slide 47

Kernel Density Estimation (KDE): Process
Idea: Approximate the data-generating distribution. 3123588
1. Place a kernel at each data point.
2. Normalize kernels so that total area = 1.
3. Sum all normalized kernels.
A kernel is a function that tries to capture the randomness of our sampled data.
The kernel models the
probability of us sampling that
datapoint (i.e., "on a different
day, what could have we
sampled instead?")
Area below integrates to 1.
A datapoint in our dataset
47

## slide 48

Step 󰍹 – Place a Kernel at Each Data Point
Consider a fake dataset with just five datapoints. 3123588
● Place a Gaussian (i.e., normal) kernel with bandwidth of 𝛼 = 1 ("alpha=1") .
● We will precisely define both the Gaussian kernel and bandwidth in a few slides.
Each line represents a datapoint in the dataset Place a kernel on top of each datapoint.
(e.g., one country’s HIV rate). This is a rug plot.
48

## slide 49

Step 󰍽 – Normalize Kernels
In Step 3, we will sum the kernels to produce a distribution. 3123588
● We want the result to be a valid probability distribution that has area=1.
● We have n=5 different kernels, each with an area 1.
● So, in Step 2 we normalize by multiplying each kernel by ⅕.
Each kernel has area 1. Each normalized kernel has density ⅕.
49
Note: It would be equivalent to first sum the kernels and then normalize the result.

## slide 50

Step 󰍼 – Sum the Normalized Kernels
At each point in the distribution, add up the values of all kernels. 3123588
This gives us a smooth curve with area=1 → an approximation of a probability distribution!
Sum the five normalized curves together. The final KDE curve.
50

## slide 51

Producing a KDE plot with seaborn
sns. kdeplot (points, bw_method= 0.65 ) 3123588
Rug plot of the original data.
sns. histplot (points,
stat= "density" ,
sns. rugplot (points) bins= 2 );
Each line represents a datapoint in the dataset The density at each x is the sum of the height of all 5
(e.g., one country’s HIV rate). normalized kernels at that x.
51

## slide 52

Producing a KDE plot with seaborn - Alternate Method
sns. histplot (points, bins= 2 , kde= True , 3123588
Rug plot of the original data.
stat= "density" ,
kde_kws=dict(cut= 3 ,
sns. rugplot (points) bw_method= 0.65 ))
Each line represents a datapoint in the dataset The density at each x is the sum of the height of all 5
(e.g., one country’s HIV rate). normalized kernels at that x.
52

## slide 53

displot
displot is a wrapper for histplot, kdeplot, and ecdfplot to plot distributions. 3123588
sns. displot (data=wb, sns. displot (data=wb, sns. displot (data=wb,
x= "gni" , x= "gni" , x= "gni" ,
kind= "hist" , kind= "kde" ) kind= "ecdf" )
stat= "density" )
ECDF: Empirical
Cumulative
Distribution Function
53

## slide 54

Mathematical Notation of KDE
3123588
󰍶 K (x, 2) K (x, 6)
󰍼 1 1
󰍹 󰍽
A general “KDE formula” function is given above.
f (x)
𝝰
● f (x) is the end result → Height of the final KDE curve at any x-value.
󰍹
𝝰
● K (x, x ) is the height of the chosen kernel function for observation i, at any
󰍽 𝝰 i
x-value. The center of the kernel is at the specific x-value of observation i.
󰍼 ● n is the # of data points.
○ We multiply by 1/n to normalize the kernels so that total area = 1.
󰍶 ● Each x (x , x , …, x ) represents an observed data point. We sum the n kernels
i 1 2 n
(one for each datapoint) to create the final KDE curve.
𝝰 is the bandwidth or smoothing parameter .
54

## slide 55

Kernels
A kernel is a valid density function, meaning: 3123588
● It must be non-negative for all inputs.
● It must integrate to 1 (area under curve = 1).
The most common is the Gaussian kernel .
● Gaussian = Normal distribution = bell curve.
● Here, x represents any input, and x represents the
i
ith observed datapoint.
● Each kernel is centered on an observed x value.
i
● 𝝰 is the bandwidth parameter . It controls the width
of the individual kernels.
𝝰 Don't memorize this formula!
● Here, is the standard deviation of the Gaussian.
Understand its shape and how the
bandwidth parameter 𝝰 smoothes
the KDE.
55

## slide 56

Effect of Bandwidth on KDEs
3123588
Bandwidth is analogous to the
width of each bin in a histogram.
𝝰 = 0.1 𝝰 = 1 ● As 𝝰 increases, the KDE
becomes smoother.
● 𝝰 too small → Noisy
● 𝝰 too big → Hides
important distributional info
(e.g., multimodality).
𝝰 = 5
𝝰 = 2
56

## slide 57

Other Kernels: Boxcar
Another example kernel: the boxcar kernel. 3123588
● Uniform (i.e., constant) density to points within a
“window” of the observation, and 0 elsewhere.
● Not of any practical use! Presented as a simple
theoretical alternative to test KDE knowledge.
A boxcar kernel
centered on x = 4
i
𝝰
with = 2.
Note: Area=1
𝝰
= 2
57

## slide 58

H
o
w
to D
o
c n
h o
a
n t 3123588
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
Which of the following are
valid kernel density plots?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 59

The area under a KDE curve must be 1!
3123588
59

## slide 60

Have a Normal Day!
3123588
60

## slide 61

3738851
LECTURE 7
Visualization I
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
61
