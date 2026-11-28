# [D100 F25] Lec 09 - Sampling

- Source: `data/raw/data100/slides/[D100 F25] Lec 09 - Sampling.pdf`
- SHA-256: `0614211DA974EC52CDC00A4A91CFD0CCC6A9B7D25FC80F004A16AAD2B571B556`
- Pages: 63

## slide 1

2140781
Join at slido.com
#2140781
Click Present with Slido or install our Chrome extension to display joining
ⓘ
instructions for participants while presenting.

## slide 2

⚠ Reminder to start the Zoom recording!
2140781
LECTURE 9
Sampling
How to sample effectively
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
2

## slide 3

📣 Announcements!
2140781
Very important: The AC in the Soda computer labs broke. The AC will not be fixed
until after midterm 1. This issue is out of our control.
Midterm 1 (50 min) will now take place on paper.
Three sessions w/ randomized exam Qs:
1. Thu 10/16 at 11am
2. Thu 10/16 at 6:30pm
3. Thu 10/16 at 8pm
The most important thing for you to do ASAP:
Fill out the midterm availability form .
If you don't, you will be randomly assigned to one of the three sessions.
Please read the Ed post about these changes before reaching out with questions. 3

## slide 4

📣 Announcements!
Homework 3 due today! 2140781
Tutoring sign ups will be locked tomorrow. Make any necessary changes before then.
Josh will not have office hours after lecture today. He needs to catch a flight. Sorry!
4

## slide 5

2140781
Ask a Obtain
Question Data
Understand Understand
Before
the World the Data
We focused on EDA
Reports, Decisions,
and Solutions
5

## slide 6

2140781
Ask a Obtain
Question Data
Today
Understand Understand
How do we collect data?
the World the Data
Reports, Decisions,
How does understanding data
and Solutions
collection help us understand
the world?
6

## slide 7

2140781
• Censuses and Surveys
• Sampling: A Case Study
• Sampling Errors
• Types of Sampling
• Post-stratification
Today's Roadmap
Lecture 9, Data 100 Fall 2025
7

## slide 8

2140781
• Censuses and Surveys
• Sampling: A Case Study
• Sampling Errors
• Types of Sampling
Censuses and
• Post-stratification
Surveys
Lecture 9, Data 100 Fall 2025
8

## slide 9

A Census
A census is a complete count or survey of a population . 2140781
● Every individual is included!
The population is the complete set of studied individuals.
Example populations:
● People living in a particular country
● Bacteria in a person's gut
● Trees of a certain species
9

## slide 10

"The Census"
The US Decennial Census 2140781
● Last held in 2020; next one in 2030
● Attempts to count every person living in all 50 states, DC, and US territories.
Between decades: American Community
Survey (ACS). A sample, not a census!
Note: Reversed color scale!
Source
Interactive Version
10

## slide 11

Survey
Recall: A census is "a complete count or survey of a population." 2140781
● A survey is a set of questions or measurements.
Source
2020 Census Form ( source )
11
A 2020 Census Taker ( source )

## slide 12

Sampling
A census is ideal, but expensive and difficult to execute. 2140781
A sample is a subset of a population.
● Inference: Drawing conclusions about a population based on a sample.
Population Inference
Sample
Sampling
12
Note: We often think of a population as having infinite size, or as a data-generating process. More on this when we get to inference!

## slide 13

2140781
• Censuses and Surveys
• Sampling: A Case Study
• Sampling Errors
• Types of Sampling
Sampling: A Case
• Post-stratification
Study
Lecture 9, Data 100 Fall 2025
13

## slide 14

Case study: 1936 Presidential Election
2140781
Roosevelt Landon
(Democrat) (Republican)
In 1936, President Franklin D. Roosevelt went up for re-election against Alf Landon.
Election polls were conducted to try and predict the outcome.
14

## slide 15

The Literary Digest: 1936 Election Prediction
A magazine called Literary Digest 2140781
% Roosevelt # surveyed
successfully predicted the outcome of 5
presidential elections before 1936.
The Literary Digest 43% 10,000,000
poll
They sent a survey to 10,000,000 (!)
Actual election 61% All voters
individuals, using contact info from:
(~45,000,000)
● Phone books.
● Literary Digest subscribers.
● Automobile registrations.
Think about the labor required to send
10 million letters in 1936!
15

## slide 16

H
o
w
to D
o
c n
h o
a
n t 2140781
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
Why did this happen? Be specific!
It's OK to speculate! You can
submit more than once.
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 17

The Literary Digest: What happened?
Contacts: Phone books + Literary Digest 2140781
% Roosevelt # surveyed
subscribers + automobile registrations.
The Literary Digest 43% 10,000,000
poll
(1) The Literary Digest sample was
not representative of the population.
Actual election 61% All voters
● The sampled voters were more
(~45,000,000)
affluent and tended to vote
Republican (Landon).
(2) Only 2.4 million out of 10 million people
actually filled out the survey!
● 24% response rate
● Who knows how the 76%
non-respondents would have polled?
17

## slide 18

George Gallup's Poll: Election Prediction
George Gallup, a rising statistician, also 2140781
% Roosevelt # surveyed
made predictions about the 1936 elections.
The Literary Digest 43% 10,000,000
His estimate was much closer despite poll
having a smaller sample size of 50,000.
Actual election 61% All voters
(~45,000,000)
Gallup's secret sauce: A more
representative random sample. George Gallup's 56% 50,000
poll
A huge sample size does not fix a bad sampling method !
But, in the last part of the lecture, we will discuss how to salvage the
non-representative Literary Digest sample. The payoff is coming, be patient!
18
Adapted from Statistics by Freedman, Pisani, and Purves, W.W. Norton NY

## slide 19

2140781
The best way to get a representative sample
randomization
is through .
(Though, often it's not easy or possible.)
19

## slide 20

2140781
• Censuses and Surveys
• Sampling: A Case Study
• Sampling Errors
• Types of Sampling
• Post-stratification
Sampling Errors
Lecture 9, Data 100 Fall 2025
20

## slide 21

Sources of Error in Sampling
Chance error (i.e., variance) 2140781
● Random samples can vary from what is expected, in any direction.
● One way to reduce: Increase size of random sample.
● Another option: Stratify. More on this soon!
Random
sample
Population n=5
Larger random sample is more
likely to be representative.
[ i.e., less likely to get an
"unlucky" draw ]
Random
sample
n=10
21

## slide 22

H
o
w
to D
o
c n
h o
a
n t 2140781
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
Was chance error
responsible for the problems
with the Literary Digest poll?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 23

Chance error and the Literary Digest Poll
Chance error occurs when the sample differs from the population due to randomness in 2140781
sampling.
If Literary Digest were to repeat its poll, every new sample would suffer from the same
problem. None of them would look like the actual voting population.
The Literary Digest Poll was not problematic due to chance error. There was something
systematically wrong with the sampling method.
23

## slide 24

Sources of Error in Sampling
Chance error (i.e., variance) 2140781
● Random samples can vary from what is expected, in any direction.
● One way to reduce: Increase size of random sample.
● Another option: Stratify. More on this soon!
Bias
● A systematic error in one direction.
● Solution: Lots of possible sources, each with different reduction strategies.
24

## slide 25

Common Biases
Selection Bias 2140781
● Systematically excluding (or favoring) particular groups.
● Example: The Literary Digest poll excluded people not in phone books.
All voters (Population)
Phone book entries, magazine subscribers,
automobile owners (Sampling frame)
Literary Digest survey
respondents (Sample)
25

## slide 26

Common Biases
Selection Bias 2140781
● Systematically excluding (or favoring) particular groups.
● Example: The Literary Digest poll excluded people not in phone books.
● How to avoid: Randomly sample, and improve overlap of sampling frame and population.
All voters (Population)
Gallup's Sampling frame
Gallup's
Sample
26

## slide 27

Common Biases
Response Bias 2140781
● Miscalibrated survey questions. Desired measure differs from actual measure.
● Obvious example: "Will you vote for Roosevelt or Landon? If you say 'Roosevelt', I will give
you $1."
● Subtle example: "Do you agree that you will vote for Roosevelt?" We tend to prefer
agreeing over disagreeing .
● How to avoid: Improve questions. Lots of response bias subtypes+prevention methods .
Non-response Bias
● Survey respondents differ from non-respondents.
● Example: ~24% response rate to The Literary Digest poll.
● How to avoid: Increase response rate. For example, reduce the number and length of
questions, incentivize completion, and follow up.
Students love writing surveys → Almost all suffer from the issues above. Understanding biases has lots of practical
27
value. You have to learn to think like a lazy respondent → No one is as motivated as you to read your survey!

## slide 28

Convenience Samples
Convenience sample. Individuals we can 2140781
easily access. Non-random!
Example: Scientists in New South Wales
(Australia) collect specimens from eucalyptus
trees to keep in museums, recording where
they came from in latitude / longitude.
Uncorrected (Raw)
Can we use this data to map the geographic
distribution of eucalyptus trees?
Species
intensity
Warning: Selection bias !
People are also bad at mimicking true randomness .
(source)
Corrected for bias 28

## slide 29

2140781
• Censuses and Surveys
• Sampling: A Case Study
• Sampling Errors
• Types of Sampling
• Post-stratification
Types of sampling
Lecture 9, Data 100 Fall 2025
29

## slide 30

Probability Samples
If we know the probability that any subset of individuals in the sampling frame will be 2140781
selected, our sample is a probability sample (i.e., a random sample).
For example, suppose I have 3 TA's (Alan, Ben, Celine). I want to sample 2 of them.
󰰡
Alan is always selected. P(A) = 100%
󰰦󰰘
We flip a coin to pick Ben or Celine. P(B) = P(C) = 50%
P(A and B) = 50%
P(A and C) = 50%
P(B and C) = 0%
30

## slide 31

Simple Random Sample (SRS)
2140781
Sample is drawn uniformly at random
without replacement.
• Every subset of n individuals has the
same chance of being selected,
where n=1,2,3…
In other words:
• Every individual has the same chance
as every other individual
• Every pair has the same chance as
every other pair.
• Every triplet has the same chance as SRS → "Names in a hat" sample
every other triplet.
• And so on.
31

## slide 32

Example Sampling Scheme: Simple Random Sample?
We have the following sampling scheme: 2140781
● A class roster has 1200 students listed alphabetically.
● We pick one of the first 10 students on the list at random (e.g., Student 3 ).
● To create the sample, pick the chosen student and every 10th student listed after that
(e.g., Students 3, 13, 23, 33, …).
󰰘🧍󰙭󰰡󰙯󰰠󰰤💃🧍󰰧󰙏󰰦🧍󰙯󰰘󰰠󰰦
󰙯🧍󰰘🧍…
1. Is this a probability sample? 2. Does each student have the 3. Is this a simple
same probability of being random sample (SRS)?
selected?
32

## slide 33

2140781
Is this a probability
sample?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 34

Example Sampling Scheme: Simple Random Sample?
2140781
󰰘🧍󰙭󰰡󰙯󰰠󰰤💃🧍󰰧󰙏󰰦🧍󰙯󰰘󰰠󰰦
󰙯🧍󰰘🧍…
1. Is this a probability sample? 2. Does each student 3. Is this a simple random
have the same probability sample (SRS)?
of being selected?
Yes.
There are 10 possible
samples. Each one is equally
likely. All other combinations
have probability 0.
34

## slide 35

2140781
Does each student have the
same probability of being
selected?
Click Present with Slido or install our Chrome extension to activate this poll
ⓘ
while presenting.

## slide 36

Example Sampling Scheme: Simple Random Sample?
2140781
󰰘🧍󰙭󰰡󰙯󰰠󰰤💃🧍󰰧󰙏󰰦🧍󰙯󰰘󰰠󰰦
󰙯🧍󰰘🧍…
1. Is this a probability sample? 2. Does each student 3. Is this a simple random
have the same probability sample (SRS)?
of being selected?
Yes.
Yes.
There are 10 possible
samples. Each one is equally Each student is
likely. All other combinations chosen with
have probability 0. probability 1/10.
36

## slide 37

2140781
Is this a simple random
sample?
Click Present with Slido or install our Chrome extension to activate this poll
ⓘ
while presenting.

## slide 38

Example Sampling Scheme: Simple Random Sample?
2140781
󰰘🧍󰙭󰰡󰙯󰰠󰰤💃🧍󰰧󰙏󰰦🧍󰙯󰰘󰰠󰰦
󰙯🧍󰰘🧍…
1. Is this a probability sample? 2. Does each student 3. Is this a simple random
have the same probability sample (SRS)?
of being selected?
Yes.
No.
Yes.
There are 10 possible
The chance of selecting
samples. Each one is equally Each student is
(3, 13) is 1/10; the chance
likely. All other combinations chosen with
of selecting (3, 4) is 0.
have probability 0. probability 1/10.
38

## slide 39

Simple Random Sample (SRS)
The 1936 Literary Digest poll predicted Roosevelt would lose 2140781
the presidential election with 43% of the vote.
• In reality, Roosevelt won with 61% of the vote.
With a small representative sample of 1936 voters, could the
election have been predicted accurately?
Demo
lec09.ipynb
39

## slide 40

2140781
2-minute stretch break!
GPT4o
40

## slide 41

Another Example Sampling Scheme
2140781
Data 100 Enrolled Students (Population)
100 grad students 1,100 undergraduate students
1 sampled 11 sampled
I want to interview a representative sample of 12 students enrolled in Data 100.
● Suppose there are 1,200 students in Data 100.
● 100 students are graduate students. The remaining 1,100 are undergraduates.
● I conduct an SRS with n=1 on the 100 graduate students, and an SRS with n=11 on the
1,100 undergraduates.
41

## slide 42

2140781
Does every student have the
same probability of being
selected for an interview?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 43

Another Example Sampling Scheme
Data 100 Enrolled Students (Population) 2140781
100 grad students 1,100 undergraduate students
1 sampled 11 sampled
1. Does each student have the same
probability of being selected?
Yes.
Each student is chosen with
probability 1/100.
43

## slide 44

2140781
Is there any benefit or downside to
sampling this way, instead of selecting 12
students at random from all 1200 enrolled
students?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 45

Another Example Sampling Scheme
Data 100 Enrolled Students (Population) 2140781
100 grad students 1,100 undergraduate students
1 sampled 11 sampled
2. Is there any benefit or
1. Does each student have the same downside to sampling this way?
probability of being selected?
Yes, a benefit!
Yes.
We have guaranteed proportional
Each student is chosen with representation of undergrads and
probability 1/100. grad students.
In other words, we have reduced
chance error.
45

## slide 46

Stratified Random Sampling
Data 100 Enrolled Students (Population) 2140781
100 grad students 1,100 undergraduate students
Stratum 1 Stratum 2
1 sampled 11 sampled
Sampling frame is divided into non-overlapping strata according to chosen characteristics.
• Then, a simple random sample (SRS) is conducted on each stratum, with each sample
size proportional to the stratum size.
Note: In this example, the sampling frame perfectly overlaps with the population. 46

## slide 47

Stratified Random Sampling
Data 100 Enrolled Students (Population) 2140781
100 grad students 1,100 undergraduate students
Stratum 1 Stratum 2
1 sampled 11 sampled
Benefits
● Guaranteed proportional representation from groups of interest.
● Reduced chance error (i.e., variance). Less likely to get an unrepresentative sample.
Limitations
● Adds a layer of complexity to data analysis.
● Minimal chance error reduction with large sample size and "big enough" strata.
● Population proportions of group characteristics not always known (e.g., if we did not
know # of undergrads and grads in Data 100)
47

## slide 48

2140781
The best way to get a representative sample
randomization
is through .
(Though, sometimes it's not easy or possible.)
What can we do with a non-representative sample?
48

## slide 49

Non-representative Samples Are Common
We are often limited to collecting convenience samples. Non-random! 2140781
● Customer surveys → Not everyone responds or provides contact info.
● Election polling → Not all voters are reachable or want to talk to you.
● Clinical trials → Patients have to voluntarily join a trial.
49

## slide 50

Non-representative Sampling Scheme
2140781
Data 100 Enrolled Students (Population)
100 grad students 1,100 undergraduate students
Twenty Data 100 students in a room (Non-representative Sample)
10 grads 10 undergrads
9 are enjoying Data 100 this week 5 are enjoying Data 100 this week
Based on just these 20 students, what's your best guess of the percentage of all Data 100
students who are enjoying Data 100 this week?
50

## slide 51

2140781
Based on just these 20 students, what's
your best guess of the percentage of all
Data 100 students who are enjoying Data
100?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 52

Non-representative Sampling Scheme
2140781
Data 100 Enrolled Students (Population)
100 grad students 1,100 undergraduate students
Twenty Data 100 students in a room (Non-representative Sample)
10 grads 10 undergrads
9 are enjoying Data 100 this week 5 are enjoying Data 100 this week
There are a lot more undergraduates in Data 100 than grad students.
● Overweight the opinions of the 10 undergraduates relative to the 10 grad students.
To trust our estimate, we might assume that the 10 grad students are representative of all 100
grad students, and the 10 undergrads of all 1100 undergraduates. Giant assumption!
52

## slide 53

Non-representative Sampling Scheme
2140781
Data 100 Enrolled Students (Population)
100 grad students 1,100 undergraduate students
Twenty Data 100 students in a room (Non-representative Sample)
10 grads 10 undergrads
9 are enjoying Data 100 this week 5 are enjoying Data 100 this week
(9 / 10) * (100 / 1200) + (5 / 10) * (1100 / 1200) = 53.3%
Post-stratification: After sampling, use knowledge about the population to reweight responses.
53

## slide 54

Post-stratification: Definition
1. Divide your sample and population into distinct cells according to chosen characteristics 2140781
(e.g., undergrad and grad).
2. Calculate the outcome in each sample cell (e.g., proportion enjoying Data 100)
3. Aggregate over the sample cells, proportionally weighting each sample cell by the size of
the corresponding population cell.
Assumptions:
1. The population cell sizes are accurate.
2. Sample cells are representative of the population cells. This is a big assumption!
100 grad students 1,100 undergraduate students
10 grads 10 undergrads
9 are enjoying Data 100 this week 5 are enjoying Data 100 this week
What if you don't have representation in the sample for every population cell? See MRP . 54

## slide 55

Post-stratification and the 1936 Literary Digest Poll
2140781
Raw 1936 Poll Numbers.
Prediction: Landon wins easily.
What if Literary Digest had
post-stratified their poll?
Would the prediction have
changed?
Lohr and Brick (2017)
55

## slide 56

Post-stratification of 1936 Literary Digest poll results
1. Divide your sample and population into distinct cells according to chosen characteristics 2140781
(e.g., combinations of U.S. state of residence and political party).
2. Calculate the outcome in each sample cell (e.g., number of intended votes).
3. Aggregate over the sample cells, proportionally weighting each sample cell by the size of
the corresponding population cell.
1936 Literary Digest Poll (Sample) Actual 1936 Votes (Population)
Roosevelt Landon Roosevelt Landon
(Democrat) (Republican) (Democrat) (Republican)
Alabama 10,082 3,060 Alabama ? ?
Arizona 1,975 2,337 Arizona ? ?
… … … … … …
Wyoming 1,533 2,526 Wyoming ? ?
From the perspective of Literary Digest in 1936, we don't know the population cell sizes. 56

## slide 57

Respondents Reported Their Actual 1932 Votes!
2140781
57

## slide 58

Post-stratification of 1936 Literary Digest poll results
2140781
What if we calculate weights with 1932 reported votes and 1932 election results, and then apply to 1936?
Reported 1932 Votes
from 1936 poll (Sample)
Actual 1932 Votes (Population)
Democrat Republican Democrat Republican
Alabama 9,828 1,589 Alabama 207,910 34,675
33x more Democrats
in election than poll
Arizona 2,202 1,679 Arizona 79,294 36,104
… … … … … …
19x more Republicans
Wyoming 1,654 2,072 Wyoming 54,370 39,583
in election than poll
58
Democrats are underrepresented in the Wyoming poll; Republicans are overrepresented.

## slide 59

Revisiting the 1936 Literary Digest Poll
The 1936 Literary Digest poll predicted Roosevelt would lose 2140781
the presidential election with 43% of the vote.
• In reality, Roosevelt won with 61% of the vote.
By using post-stratification, could Literary Digest have made
a more accurate prediction?
Demo
lec09.ipynb
59

## slide 60

Post-stratification and the 1936 Literary Digest Poll
2140781
Raw Results (Unweighted) Post-stratified Results (Weighted)
Prediction: Landon wins easily. Prediction: Roosevelt wins by a small margin.
Lohr and Brick (2017)
60

## slide 61

XBox Polling: 2012 Presidential Election
2140781
Wang et al. (2014)
61

## slide 62

XBox Polling: 2012 Presidential Election
Support for Obama v. Romney in 2012 Election 2140781
Post-stratified estimate
Election
result
Pollster.com
Raw XBox poll
Debate 1 Debate 2 Debate 3
Wang et al. (2014)
62

## slide 63

2140781
LECTURE 9
Sampling
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
63
