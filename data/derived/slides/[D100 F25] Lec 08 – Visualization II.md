# [D100 F25] Lec 08 – Visualization II

- Source: `data/raw/data100/slides/[D100 F25] Lec 08 – Visualization II.pdf`
- SHA-256: `D600D9E54A4176B281AEE582D3AFECDF72D195C8D40AAC9B8FB6846F8F1B3A75`
- Pages: 89

## slide 1

1265874
Join at slido.com
#1265874
Click Present with Slido or install our Chrome extension to display joining
ⓘ
instructions for participants while presenting.

## slide 2

1265874
LECTURE 8
Visualization II
Transformations, and Visualization Theory
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
2

## slide 3

📣 Announcements!
Lab 3 due tomorrow! 1265874
Homework 3 due Thursday!
Tutoring Section Sign Ups will be locked this Friday
● Will remain locked until after Midterm 1
Josh will not have office hours after lecture on Thursday. He needs to catch a flight. Sorry!
Make sure to read the skipped slides from lecture. These slides have additional examples,
explanations, and summaries. I tend not to present slides dense with text.
3

## slide 4

HW2B Q5: Common concerns
"The open-ended questions make me feel really challenged. I'm anxious that there is not a clear 1265874
end result I should reach. I feel like I don't know enough to be successful."
Steve Levitt (co-author of Freakonomics ) describing his first data analysis as a consultant
fresh out of college: Play from 31:00 to 34:22
● As an undergrad, I interviewed to work at TGG Group ("The Greatest Good"), which Steve
co-founded. I was asked "We're starting a brand new airline. How do you innovate?"
● tl;dr: I bombed the interview. I did not have enough practice being creative.
My reply to the quote at the top of the slide: Welcome to the life of a data scientist 🙂
● But, I want to acknowledge this is a hard transition!
● Our goal is to teach you to do data science, not to be excellent at answering problems
with known solutions.
● Of course, we need to make sure you know the fundamentals. So, we have exams, too.
4

## slide 5

HW2B Q5: Common concerns
"How do I know when I have done enough for full credit?" 1265874
● A straightforward+simple analysis should get you full credit.
● Ask us! Though, if you're asking us, you've probably done plenty 🙂
From Josh's Ed post: "Don't feel pressured to go 'above and beyond' out of fear for your grade. If
you want to go 'above and beyond', it should be because you find this problem personally
gratifying, not because you're worried about getting full credit."
"I don't have enough time to work on the open-ended question."
● See above. Full credit should not take more than 60-90 minutes. You don't have to go
"above and beyond" for every assignment. Invest time in questions you find interesting.
We're impressed by clarity of thought, not fancy methods. Keep it simple and clear!
5

## slide 6

HW2B Q5: Example full credit submission
1265874
Target neighborhood with the most businesses.
Questions to ponder:
● Does helping one restaurant indirectly improve the scores of its neighbors?
● If not, does it matter how many total restaurants there are in the neighborhood, if we can
only help X restaurants in total?
● Do the restaurants in 94110 serve more customers than other areas, or does 94110 just
have a lot of smaller restaurants?
6

## slide 7

HW2B Q5: Example full credit submission
1265874
Target neighborhood with the highest number of reinspections, since
they may be expensive for health department to conduct.
Questions to ponder:
● Are all reinspections equally expensive?
● Suppose all restaurants are re-inspected 10% of the time, regardless of health. If so, this
approach will prioritize the ZIP code with the most restaurants. Is this OK?
7

## slide 8

HW2B Q5: Example full credit submission
1265874
Target neighborhood with the highest exposure to restaurants with
scores below 90. (Merged in population data!)
Questions to ponder:
● Do people tend to go to restaurants more often where they live or where they work?
● There are a lot of families in 94112. Do they dine out as much as households without kids?
● Are there different health inspection score norms in different neighborhoods?
8

## slide 9

1265874
Important Note on upcoming HW 03:
• Due to finite computing resources on
DataHub, certain cells may take a
long time to run.
• Please be patient, wait, and avoid
restarting the kernel or rerunning
these cell more than necessary.
• Do NOT open this assignment in
HW Logistics
multiple tabs or windows. It can
cause your notebook to crash.
Lecture 8, Data 100 Fall 2025
9

## slide 10

Where Are We?
1265874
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
Seaborn
Intro to EDA Regular Expressions Transformations
KDE
10
(Part I: Processing Data) (Part II: Visualizing and Reporting Data)

## slide 11

1265874
• Learning more visualization functions
• Visualizing relationships
• Transforming data for conveying a
more coherent message in
visualization
Goals for this
• Visualization theory and information
channel
Lecture
Lecture 8, Data 100 Fall 2025
11

## slide 12

1265874
• Relationships between Quantitative
Variables
• Transformations
• Visualization Theory
• Information Channels
• Harnessing X/Y
• Harnessing Color
• Harnessing Markings
• Harnessing Conditioning
Agenda
• Harnessing Context
Lecture 8, Data 100 Fall 2025
12

## slide 13

1265874
• Relationships between Quantitative
Variables
Relationships • Transformations
• Visualization Theory
between • Information Channels
• Harnessing X/Y
• Harnessing Color
Quantitative
• Harnessing Markings
• Harnessing Conditioning
Variables
• Harnessing Context
Lecture 8, Data 100 Fall 2025
13

## slide 14

From Distributions to Relationships
Last time, we focused on visualizing distributions of one variable (i.e., univariate distributions). 3976952
Today: Relationships between variables (i.e., bivariate or multivariate distributions).
In other words, how do two (or more) variables vary or correlate with one another?
14

## slide 15

Scatter Plots
Scatter plots visualize relationships between 3976952
pairs of quantitative variables.
simple linear simple non-linear
Helpful for choosing an appropriate
statistical model.
Example: Linear model is only appropriate
for a linear relationships ( Data 8 )
linear, spreading v-shaped
relationship appears linear, but with increasing
spread as x gets larger ( heteroscedasticity ) 15

## slide 16

Scatter Plots
Scatter plots visualize relationships between two quantitative variables [ Documentation ]. 3976952
Line continuation
plt. scatter (x_values, y_values)
character!
sns. scatterplot (data=df, x= "x_column" , \
y= "y_column" , hue= "hue_column" )
16

## slide 17

H
o
w
to D
o
c n
h o
a
n t 3976952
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
A scatterplot has 10 visible points. How
many data points are in the dataset used
to make the scatter plot?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 18

Overplotting
If 10 data points have exactly the same x and y values, they will appear as a single point. 3976952
This "stacking" problem is called overplotting. Methods to address overplotting:
1. Reduce point size (size parameter in seaborn).
2. Increase transparency of points (alpha parameter in seaborn).
3. Jittering: Add a small amount of random noise to all x and y values.
Increased
Original Reduced size
transparency
18

## slide 19

Jittering with matplotlib
3976952
x_noise = np. random . uniform (-1, 1, len(wb))
y_noise = np. random . uniform (-5, 5, len(wb))
plt. scatter (wb[ '% growth' ] + x_noise, \
wb[ 'Literacy rate: Female' ] + y_noise, \
s=15);
s specifies the point size in Matplotlib.
To jitter in seaborn, you need to make new "jittered" columns.
19

## slide 20

Scatter Plot Alternatives
seaborn has built-in functions for making scatter plots with extra features. 3976952
lm → linear model (Next week!)
Shading
→ error bands
(Data 102)
sns. lmplot (data=df, \ sns. jointplot (data=df, \
x= "x_column" , y= "y_column" ) x= "x_column" , y= "y_column" )
20
[ Documentation ] [ Documentation ]

## slide 21

Hex Plots
3976952
Rather than plot individual datapoints, make
two-dimensional bins.
Looks like a 3D histogram from above!
● The xy plane is binned into hexagons.
● Darker shading → Greater density of datapoints
sns. jointplot (data=df, x= "x_column" , \
y= "y_column" , kind= "hex" )
Hexagonal basalt
columns in Scotland
21

## slide 22

Contour Plots
2-dimensional version of a KDE plot (i.e., a smoothed hex plot!). 3976952
Topographic map of
hill → Lines indicate
Contour lines indicate constant density of points.
constant elevation
Darker color
→ More points
sns. kdeplot (data=df, x= "x_column" , y= "y_column" , fill= True )
22

## slide 23

Summary
Data type Plot type matplotlib seaborn 3976952
Univariate, qualitative Bar plot plt.bar sns.countplot
Boxplot sns.boxplot
Violin plot sns.violinplot
Univariate, quantitative Histogram plt.hist sns.histplot or sns.displot
KDE plot sns.kdeplot or sns.displot
Rugplot sns.rugplot
Side-by-side boxplots sns.boxplot
Bivariate, one quantitative
Side-by-side violin plots sns.violinplot
+ one qualitative
Overlaid histograms sns.histplot or sns.displot
sns.scatterplot or
Scatterplot plt.scatter
sns.lmplot or sns.jointplot
Bivariate, two quantitative
Hexplot sns.jointplot
Contourplot sns.kdeplot 23

## slide 24

Final notes
Many other visualization libraries exist. 3976952
● plotly creates interactive plots.
● plotly will occasionally appear in lecture code, labs, and assignments!
Next, we’ll go deeper into the theory behind visualization.
R users: The plotnine Python library is the de facto Python version of ggplot2 from R.
24

## slide 25

3976952
2-min stretch!
25

## slide 26

3976952
• Relationships between Quantitative
Variables
• Transformations
• Visualization Theory
• Information Channels
• Harnessing X/Y
• Harnessing Color
• Harnessing Markings
• Harnessing Conditioning
Transformations
• Harnessing Context
Lecture 8, Data 100 Fall 2025
26

## slide 27

Visualization Theory
Remember our goals of visualization: 3976952
1. Understand our data/results.
2. Communicate results/conclusions to others.
We may have to transform or modify data before we can appropriately visualize.
Raw data is "smushed" → Difficult to
generalize a clear relationship!
27

## slide 28

Linearization
We often want to linearize: Rescale the data so x and y variables have a linear relationship. 3976952
Why?
● Linear relationships are simple to interpret. We have all worked with slopes+intercepts.
● Linear models require linearized data to be valid. Next week!
28

## slide 29

Applying Transformations
What makes this plot non-linear? Following the points from the left to right: 3976952
1. The large x values look like outliers ("unconstrained").
2. The large y values are compressed ("capped off")
Note: Thinking about the x and y values separately is a useful skill for today!
29

## slide 30

Transformation functions
ex 3976952
f(x) =
Identity function: f(x) = x
f(x) = x2
f(x) = x
Stretching functions:
● Powers: x2, x3, x4, …
● 10x, ex
Squishing functions:
● Roots: √x, ∛x, …→ Same as x1/2, x1/3, …
● log (x), ln(x) → log(x) means ln(x) f(x) = √x
10
f(x) = log(x)
30

## slide 31

Applying Transformations
What makes this plot non-linear? Following the points from left to right: 3976952
1. The x values are "unconstrained". Let's squish them down with a log transformation!
Taking the log of a large number decreases its value substantially.
● Smaller numbers are proportionally less affected by the log transform.
x → log(x)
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
n t 3976952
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
What kind of transformation can we
apply to this plot to remove the clumping
of the large y values?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 33

Applying Transformations
What makes this plot non-linear? Following the points from left to right: 3976952
2. The large y values are compressed ("capped off"). Stretch them out with a power function!
33

## slide 34

Applying Transformations
What makes this plot non-linear? Following the points from left to right: 3976952
2. The large y values are compressed ("capped off"). Stretch them with a power function!
Raising a large number to a power increases its value substantially.
● Smaller numbers are less affected by a power transform.
y → y4
34

## slide 35

Interpreting Transformed Data
3976952
Equivalent to a non-linear model of the
Now, we see a linear relationship between the
relationship between the original x and y!
transformed variables.
35

## slide 36

We fit a curved line with a linear model!
3976952
We just did something very cool:
1. We linearized a non-linear dataset.
2. We fit a linear model to the linearized data.
3. Then, we put the data back on its raw scale and ended up with a curved model.
Linear models are powerful → We can often use them to model non-linear relationships!
Mythbusters (2009)
Wanted (2008)
36

## slide 37

Tukey-Mosteller Bulge Diagram
If the data bulges like this… Applying to the data from before: 3976952
…transform y by this
Could have
transformed y by y2, y3
…or transform x
by this
Could have transformed x
by log(x), √(x)
37

## slide 38

3976952
• Relationships between Quantitative
Variables
• Transformations
• Visualization Theory
• Information Channels
• Harnessing X/Y
Visualization
• Harnessing Color
• Harnessing Markings
Theory • Harnessing Conditioning
• Harnessing Context
Lecture 8, Data 100 Fall 2025
38

## slide 39

Visualizations Are For Humans (Although LLMs are getting better at interpreting them!)
3976952
“Looks like older people spent
similar amounts of money on tickets
for the Titanic as younger people.”
(Note: An overlaid histogram or KDE would provide clearer evidence than a scatter plot here.) 39

## slide 40

Visualizations Are More Expressive than Summary Statistics
3976952
Anscombe's Quartet
Each of these 4 datasets has
the same mean, standard
deviation, and correlation
coefficient.
Summary statistics alone do
not replace visualization.
en.wikipedia.org/wiki/Anscombe%27s_quartet
40

## slide 41

Visualizations Are More Expressive than Summary Statistics
3976952
Each of these 13 datasets has
the same mean, standard
deviation, and correlation
coefficient.
Summary statistics alone do
not replace visualization.
autodesk.com/research/publications/same-stats-different-graphs 41

## slide 42

3976952
• Relationships between Quantitative
Variables
• Transformations
• Visualization Theory
• Information Channels
• Harnessing X/Y
Information
• Harnessing Color
• Harnessing Markings
Channels • Harnessing Conditioning
• Harnessing Context
Lecture 8, Data 100 Fall 2025
42

## slide 43

Take Advantage of the Human Visual Perception System
Data can be visualized in many ways! 3976952
● Let’s deconstruct the most basic plot types.
43

## slide 44

Rug Plot: Encoding 1 Variable
3976952
Tidy data →"One row per data point"
10px
16px
11px
...
...
NONE
11px
15px
Mark Encoding
Represents a datum Maps datum to visual
(A single data point) position (px=pixel location)
44

## slide 45

Rug Plot: Different Marks
3976952
Tidy data →"One row per data point"
10px
16px
11px
...
...
NONE
11px
15px
Encoding
Mark
45

## slide 46

Scatter Plot: Encoding 2 Variables
3976952
Tidy data →"One row per data point"
(10px, 7px)
(70px, 60px)
(45px, 9px)
... ...
(5px, 24px)
(45px, 37px)
(66px, 8px)
Mark Encoding
46

## slide 47

Going Beyond: Encoding 3+ Variables
How many variables are we encoding here? 3976952
● In other words, how many "channels" of information are there?
47

## slide 48

H
o
w
to D
o
c n
h o
a
n t 3976952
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
How many variables are we
encoding here?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 49

Going Beyond: Encoding 3+ Variables
How many variables are we encoding here? 3976952
● In other words, how many “channels” of information are there?
Answer: 4
• x
• y
• area
• color
Rule of thumb for easier plotting in seaborn:
# rows = # data points
# columns = # information channels
We could add even more: Shapes, line type, shading, etc. There are many possibilities!
49

## slide 50

Inappropriately Used Encodings: Length
Visualization can go wrong. For example, the viz below inappropriately uses length. 3976952
Link
50

## slide 51

3976952
• Relationships between Quantitative
Variables
• Transformations
• Visualization Theory
• Information Channels
• Harnessing X/Y
• Harnessing Color
• Harnessing Markings
• Harnessing Conditioning
Harnessing X/Y
• Harnessing Context
Lecture 8, Data 100 Fall 2025
51

## slide 52

Case Study: Planned Parenthood Hearing
3976952
In 2015, Planned Parenthood was accused of
selling aborted fetal tissue for profit.
Congressman Chaffetz (R-UT) showed this plot
from Americans United for Life .
● What is this graph plotting?
● What message is this plot trying to convey?
● Is anything suspicious?
52

## slide 53

Keep Axis Scales Consistent
3976952
Each line's vertical scale is different!
In 2013:
● 327,000 is smaller than 935,573…
● …but appears to be way bigger??
In general, do not use two different
scales for the same axis!
53

## slide 54

Tradeoffs - What does each plot obscure or highlight?
3976952
Highlights # procedures.
Highlights percent change.
Obscures abortion increase.
Obscures total # of
procedures.
Highlights change in relative
share of all procedures.
Obscures change in #
procedures.
54

## slide 55

Reveal the Data
3976952
Terrible White House COVID-19 visualization:
● Mysterious maximum value on y-axis.
55

## slide 56

Reveal the Data
Recommendations:
3976952
● Choose axis limits to fill the visualization.
● You don’t have to visualize all of the data at once:
○ Zoom in on the bulk of the data that matters. "If zero in neighborhood, invite it in."
○ Can also create multiple plots to show different regions of interest.
56

## slide 57

3976952
• Relationships between Quantitative
Variables
• Transformations
• Visualization Theory
• Information Channels
• Harnessing X/Y
• Harnessing Color
• Harnessing Markings
Harnessing Color • Harnessing Conditioning
• Harnessing Context
Lecture 8, Data 100 Fall 2025
57

## slide 58

33997766995522
Perception of Color
Avoid combinations of red and green,
due to red-green color blindness.
(8% of men, 0.5% of women)
Choosing a set of colors that work
together is a challenging task!
Download the Color Oracle App to simulate
common color vision impairments.
58

## slide 59

Use Color to Highlight Data Type
Qualitative : Choose a color scheme that makes it easy to 3976952
distinguish between categories.
Quantitative : Choose a color scheme that visualizes
magnitude of change.
The plot on the right has both distinctions!
● Color indicates category, shading indicates z-axis value.
59

## slide 60

Colormaps
3976952
Jet Viridis
60

## slide 61

The Jet/Rainbow Colormap Actively Misleads
3976952
61
"Rainbow Colormap (Still) Considered Harmful", Borland and Taylor, 2007.

## slide 62

Use a Perceptually Uniform Colormap!
Perceptually uniform colormaps: An increase of 0.1 to 0.2 has 3976952
the same perceptual change as 0.8 to 0.9.
● Jet, the old matplotlib default, was far from uniform.
● Viridis, the new default colormap, is uniform.
○ It was created by folks at the Berkeley Institute of
Bounces
Data Science ( BIDS )
all over
Avoid combinations of red and green, due to red-green color
blindness. (8% of men, 0.5% of women).
Slope is
constant
x-axis is color,
y-axis is “ lightness ”
62

## slide 63

Except When Not :) The Google Turbo Colormap
3976952
X-axis is color, y-axis is “ lightness ” 63
https://ai.googleblog.com/2019/08/turbo-improved-rainbow-colormap-for.html

## slide 64

Sequential vs. Diverging Colormaps for Quantitative Data
3976952
If the data progresses from low to high, If low and high values deserve equal
use a sequential scheme that goes emphasis, use a diverging scheme with
light → dark OR dark → light lighter colors for middle values.
64

## slide 65

Default matplotlib Colormaps
3976952
Taken from matplotlib documentation .
65

## slide 66

3976952
• Relationships between Quantitative
Variables
• Transformations
• Visualization Theory
• Information Channels
• Harnessing X/Y
Harnessing
• Harnessing Color
• Harnessing Markings
Markings • Harnessing Conditioning
• Harnessing Context
Lecture 8, Data 100 Fall 2025
66

## slide 67

33997766995522
Perception of Markings
The accuracy of our judgments depend on
the type of marking.
67

## slide 68

3976952
How much longer is the long bar?
🤔
68

## slide 69

H
o
w
to D
o
c n
h o
a
n t 3976952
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
How much longer is the
long bar?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 70

3976952
The long bar is 7 times longer than the short bar.
70

## slide 71

3976952
How much bigger is the big circle?
🤔
71

## slide 72

H
o
w
to D
o
c n
h o
a
n t 3976952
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
How much bigger is the big
circle?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 73

3976952
The area of the big circle is 7 times larger than the area of the small circle.
73

## slide 74

Lengths Are Easy to Distinguish. Other Measures, Like Angles, Are Hard.
3976952
Don’t use pie charts! Visual angle
judgments are inaccurate.
74

## slide 75

The king of all bad visualizations: The 3D pie chart
3976952
Steve Jobs introducing the iPhone (2008)
75

## slide 76

Areas Are Hard to Distinguish
3976952
(South Africa has twice the GDP of Algeria,
Avoid area charts! Length is easier.
but that isn’t clear from the areas.)
Visual area judgments are inaccurate.
76

## slide 77

Areas Are Hard to Distinguish
3976952
…that being said, if you are not trying to
Avoid word clouds too!
make quantifiable comparisons, word
It’s hard to tell the area taken up by a word.
clouds can be good for live audiences!
77

## slide 78

Avoid "Jiggling" the Baseline!
Stacked bar charts/histograms are hard to read because the baseline moves ("jiggles"). 3976952
Comparing the number of 15-64 year old
males in Germany and Mexico is difficult.
The top blue bars are all roughly of the same length!
78

## slide 79

Avoid Jiggling the Baseline
Here, by switching to a line plot, comparisons are made somewhat easier (still pretty bad…) 3976952
79

## slide 80

Make life easy for your reader
Why not just label the lines directly? 3976952
Too many colors to keep track of!
80

## slide 81

3976952
• KDE - Revisited
• Relationships between Quantitative
Variables
• Transformations
Harnessing • Visualization Theory
• Information Channels
• Harnessing X/Y
Conditioning
• Harnessing Color
• Harnessing Markings
(Groups)
• Harnessing Conditioning
• Harnessing Context
Lecture 8, Data 100 Fall 2025
81

## slide 82

Use Conditioning (i.e., Grouping) to Aid Comparison
3976952
What comparisons are made easily with this plot?
What comparisons are most interesting and
important?
● Easy to see the effect of
education on earnings.
Bureau of Labor Statistics ● Hard to compare between men
and women.
82

## slide 83

Use Conditioning (i.e., Grouping) to Aid Comparison
3976952
Bureau of Labor Statistics Having two separate lines makes
clear the wage difference between
men and women.
83

## slide 84

How Does the Income Gap Increase with Education?
3976952
See notebook for how to get this figure with groupby!
84

## slide 85

Other Notes: Superposition vs. Juxtaposition
3976952
Superposition: placing multiple density
curves, scatter plots on top of each
other (what we’ve usually been doing)
Juxtaposition: placing multiple plots
side by side, with the same scale (called
“small multiples”) (see left).
An example of small multiples.
85

## slide 86

3976952
• Relationships between Quantitative
Variables
• Transformations
• Visualization Theory
Harnessing
• Information Channels
• Harnessing X/Y
Context (for
• Harnessing Color
• Harnessing Markings
Publication) • Harnessing Conditioning
• Harnessing Context
Lecture 8, Data 100 Fall 2025
86

## slide 87

Publication-ready plots require significant effort
3976952
Default plot. For you!
[ Technically, this is a little bit more
Publication-ready plot. For your audience!
formatted than the true default ]
Exploratory versus explanatory data analysis (from Veridical Data Science ) 87

## slide 88

Publication-Ready: Add Context Directly to Plot
A publication-ready plot needs: 3976952
● Informative title. Takeaway, not description. Verbs!
○ Bad → "Scatter plot of price vs. age".
○ Good → "Older passengers spend more on plane tickets"
● Axis labels, if not obvious.
● Reference lines, markers, and labels for important values.
● Legends, if appropriate.
● Captions that describe the data, if appropriate.
The plots you create in Data 100
always need titles and axis labels.
88

## slide 89

1265874
LECTURE 8
Visualization II
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
89
