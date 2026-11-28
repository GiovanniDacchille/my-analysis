# [D100 F25] Lec 01 - Course Overview, Data Science Lifecycle

- Source: `data/raw/data100/slides/[D100 F25] Lec 01 - Course Overview, Data Science Lifecycle.pdf`
- SHA-256: `A58308D1FAC317F835BD8D14663DF85DCE0272BAA4DC2FFFB4E96EAD0B6150F7`
- Pages: 79

## slide 1

8839531
Join at slido.com
#8839531
Click Present with Slido or install our Chrome extension to display joining
ⓘ
instructions for participants while presenting.

## slide 2

Pre-semester Survey
8839531
Take a minute to fill out the pre-semester survey now if you haven’t already!
We need these responses to assign discussion sections. Due midnight Saturday!
2

## slide 3

⚠ Reminder to start the Zoom recording!
8839531
LECTURE 1
Course Overview
An overview of data science, Data 100, and the data science lifecycle.
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
3

## slide 4

Pre-semester Survey
8839531
Take a minute to fill out the pre-semester survey now if you haven’t already!
We need these responses to assign discussion sections. Due midnight Saturday!
4

## slide 5

Slido Q&A
Use the QR code on any slide to post questions to Slido. 8839531
TAs are here to answer your questions in real-time!
Read the syllabus to learn more about the Data 100 attendance policy.
5

## slide 6

8839531
• Intros
• What is data science?
• What will you learn in this class?
• Course overview
• Data Science Lifecycle
Roadmap
Lecture 01, Data 100 Fall 2025
6

## slide 7

Intro - Josh Grossman
Assistant Teaching Professor in Statistics + Data Science (since July 2024) 8839531
BA (2016) in Neurobiology (you don’t have to get it right the first time!)
Ph.D. (2024) in Computational Social Science
Research: Intersection of public policy and data science, broadly
● See jdgrossman.com for more info
Courses: Data 100 ( sp25 , su25 , fa25, sp26), Stat 131A ( fa24 )
Between college and grad school:
● 2 years as a product manager @ IXL Learning (K–12 edtech company)
Want to talk 1-1 about grad school, career plans, life, …? Sign up for a 15-minute chat !
7

## slide 8

Josh Tips
You should call me "Josh" (or "Professor Josh"). Say hi in public; it's OK if I don't know you yet! 8839531
Unless you have a private question for my eyes only, don't use my personal email.
● Email data100.instructors@berkeley.edu or post on Ed.
I have group office hours (i.e., help hours) after every lecture in my office (Evans 421).
● No prep is required for my office hours. I want to talk to you! Just listening is OK, too!
● Many of my past students say they regret not coming sooner in the semester.
● Couch! Snacks! Air conditioning! Vibes! Friendship!
My office hours start next week. I'll take questions outside Wheeler today.
8

## slide 9

8839531
• Intros
• What is data science?
• What will you learn in this class?
• Course overview
What is Data
• Data Science Lifecycle
Science?
Lecture 01, Data 100 Fall 2025
9

## slide 10

What Is Data 100?
8839531
PRINCIPLES AND TECHNIQUES OF DATA SCIENCE
?
10

## slide 11

8839531
A recent+powerful case study
One example of data science driving positive change
⚠Keep in mind: This case study discusses racial bias. Assessing
discrimination is critically important, but also challenging. Please
engage to the extent you are comfortable.
11
Adapted from research by Elzayn et al. (2025)

## slide 12

New York Times, January 2023
8839531
IRS : Internal Revenue Service. U.S. federal agency that collects taxes.
Tax audit : IRS suspects your taxes are incorrect. Burdensome to the IRS + taxpayers.
Discrimination : Unjustified differences in decisions+outcomes across race, gender, age, …
But, taxpayers never provide their race to the IRS. How can the IRS discriminate?
12

## slide 13

Initial Research Question
What are audit rates of Black and non-Black taxpayers? 8839531
- 👥 Human context: Why does this comparison matter? What is implied by X≠Y?
- 📊💡Core component of data science: Calculations across groups.
X% of tax returns of Black taxpayers were audited.
Y% of tax returns of non-Black taxpayers were audited.
13

## slide 14

Calculating Audit Rates Across Race
How do we know who was audited? Data from the IRS. 8839531
- Obtained from partnership between researchers and the IRS.
- 📊💡 Collaboration, whether across agencies or industry teams. Often messy!
Audited?
Not audited?
14

## slide 15

Calculating Audit Rates Across Race
How do we determine the race of each taxpayer? We can’t. 8839531
- 📊💡 Making do with imperfect knowledge. Being explicit about assumptions.
- Could we make an informed prediction of taxpayer race, and then use that prediction?
Race not reported anywhere in tax return
15

## slide 16

First Names, Last Names, Hometowns, and Race/Ethnicity
The prevalence of hometowns, first names, and last names differs across race+ethnicity. 8839531
- 👥 Why might these differences exist? Are they “bad”?
Race/Ethnicity Most Popular Baby Name
Asian, non-Hispanic Sophia
Black, non-Hispanic Madison
Hispanic Isabella
White, non-Hispanic Olivia
Source: NYC Health (2013)
Source: 2020 U.S. Census
16

## slide 17

Inferring Race from Hometown
8839531
New York City (NYC) residents San Francisco (SF) residents
2020 Census: 16% Asian-identifying 2020 Census: 34% Asian-identifying
If I were to randomly choose one NYC resident and one SF resident, there is a higher
probability that the SF resident identifies as Asian.
- 📊💡 Using probability to reason about the world. Importance of random sampling.
17

## slide 18

Inferring Race from First Name, Last Name, and Neighborhood
Drawing on external datasets, the researchers estimated the probability that a taxpayer with a 8839531
particular location+name identifies as Black.
See Bayes’ rule , Naive Bayes , BIFSG
- 📊💡 Joining in external datasets to enable novel analysis.
Robert Johnson from neighborhood A in NYC: X% probability of identifying as Black
Tanisha Tompkins from neighborhood B in SF: Y% probability of identifying as Black
And so on for the remaining taxpayers.
18

## slide 19

Visualizing the Data
8839531
)%(
etar
tiduA
Estimated probability of identifying as Black
19

## slide 20

Black Taxpayers 3-5x More Likely to be Audited
8839531
Taxpayers with a higher estimated
probability of identifying as Black
were more likely to be audited.
)%(
- 📊💡Visualization is a critical
form of communication
etar
tiduA
Estimated probability of identifying as Black
20
Each point is one of 100 equally-sized groups of taxpayers.

## slide 21

Visualizing the Data, with Income
8839531
)%(
etar
tiduA
Reported income ($)
21

## slide 22

Differences in Income Do Not Fully Explain the Gap in Audit Rates
8839531
Gap in audit rates persists across
income levels, esp. lower incomes.
- 📊💡”Adjusting” or “controlling”
)%(
for additional variables
etar
Remember, the IRS does not observe
tiduA
taxpayer race.
So, what’s driving the gap?
Reported income ($)
22
Each point is one of 20 equally-sized groups of taxpayers.

## slide 23

H
o
w
to D
o
c n
h o
a
n t
g e 8839531
e d
it
th
e
d
e
What do you think could be responsible s
ig
n
for the patterns in this plot? Remember,
the IRS does not know the race or
ethnicity of taxpayers.
Talk to your neighbor! Introduce yourself!
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 24

Identifying a Potential Root Cause
As it turns out, the IRS uses an algorithm to flag errors in tax returns. 8839531
- 📊💡Models built by data scientists can improve efficiency, but they must be scrutinized.
Tax returns Audited?
Algorithm
24

## slide 25

Identifying a Potential Root Cause
The algorithm seems to have prioritized catching errors in claimed tax credits over catching 8839531
errors that, if addressed, would recover the most money.
- 📊💡Thinking carefully about choosing a metric for success
Income underreporting error
Up to $5,000 recovered
Tax credit error
Up to $500 recovered
25

## slide 26

Identifying a Potential Root Cause
Black taxpayers were more likely to file the kinds of returns targeted by the algorithm. 8839531
- Thus, audit rates of Black taxpayers were higher.
With better policy, IRS may have recovered a lot more money with smaller racial disparities.
There’s a lot more to this story. See research paper and NYTimes article . Come discuss during office hours (i.e., help hours)!
26

## slide 27

New York Times, September 2023
8839531
You can improve the world with tools from Data 100.
There’s a lot more to this story. See research paper and NYTimes article . Come discuss during office hours (i.e., help hours)!
27

## slide 28

What Is Data 100?
8839531
PRINCIPLES AND TECHNIQUES OF DATA SCIENCE
?
28

## slide 29

What Is Data Science?
8839531
Wrangling the IRS data into a usable format
Designing a model for inferring race
Writing and debugging analysis code
Estimating the influence of variables on audit rates
Generating the visualizations
Quantifying statistical uncertainty
…
…
Understanding the IRS auditing pipeline
Building relationships at the IRS
Convincing the public of the results
…
by Drew Conway in 2010 ( link )
29

## slide 30

Transitioning From Data 8 to Data 100
8839531
Textbook title: Computational and Inferential Thinking
Data Science is the application of data-centric,
computational, and inferential thinking to:
● Understand the world (science).
● Solve problems (engineering).
Prof. Joey Gonzalez
Long-time Data 100
Instructor
30

## slide 31

What Do Industry Data Scientists Do All Day?
8839531
Hmm, can't a large language
model (LLM) do a lot of these
tasks? Will LLMs replace
data scientists?
The tasks that data scientists
say they work on regularly.
Self-reported. Based on the results of the
2016 Data Science Salary Survey .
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
n t
g e 8839531
e d
it
th
e
d
e
What is/are the role(s) of LLMs, like s
ig
n
Gemini and ChatGPT, in the future of data
science?
Talk with your neighbor! Ask for their
name again if you forgot!
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 33

Are LLMs going to replace data scientists?
Short answer: No one knows for sure. But, Josh has hope! 8839531
Step 1 Step 2 Step 3
Gather context and ask Plan analyses that address
Run your chosen analyses.
insightful questions. your question(s).
LLMs cannot deeply LLMs can provide advice as With proper context and
understand the nuanced you weigh options. instructions, LLMs can
desires, abilities, and help a lot here!
personalities of complex But, the choice of "best"
organizations. analysis is often subjective. But, you must be able to
Experience matters. verify outputs. Don't do
At least for now 🙂 analysis by "vibes".
33
Much of the text on this slide is grossly oversimplified. Just a heads up!

## slide 34

Are LLMs going to replace data scientists?
Short answer: No one knows for sure. But, Josh has hope! 8839531
Step 1 Step 2 Step 3
Gather context and ask Plan analyses that address
Run your chosen analyses.
insightful questions. your question(s).
The secret is out: Many Data 100 homework problems can be answered by LLMs.
If LLMs write your answers, you are fully outsourcing Steps 1 and 2, and you never learn
to verify the outputs of Step 3.
In other words, you are setting yourself up for future replacement by LLMs, regardless of
your degree/honors/grades/etc. Interviewers know this, so they test steps 1+2. Beware!
34

## slide 35

Large language models (LLMs) in Data 100
We encourage you to use LLMs appropriately in Data 100! 8839531
● Appropriate: "What does this error message mean?"
● Inappropriate: "HW 3 Problem 2: Imagine you have three boxes…" → Academic dishonesty!
● Be sure to read Data 100's academic honesty policy carefully.
Be sure to sign up for FREE Gemini pro for students before October 6th!
35

## slide 36

8839531
• Intros
• What is data science?
What Will You
• What will you learn in this class?
• Course overview
Learn in This
• Data Science Lifecycle
Class?
Lecture 01, Data 100 Fall 2025
36

## slide 37

What Is Data 100?
8839531
PRINCIPLES AND TECHNIQUES OF DATA SCIENCE
37

## slide 38

Course Goals
8839531
Prepare you for advanced courses in data management,
Prepare
machine learning, and statistics.
Enable you to start a career as a data scientist by providing
Enable
experience with real-world data, tools, and techniques.
Empower you to apply computational and inferential thinking
Empower
to address real-world problems.
38

## slide 39

Tentative List of Topics to be Covered in Data 100
● Pandas and NumPy ● Model design and loss formulation
8839531
● Relational Databases & SQL ● Linear Regression
● Exploratory Data Analysis (EDA) ● Feature Engineering
● Regular Expressions ● Regularization, Bias-Variance Tradeoff,
● Visualization Cross-Validation
○ matplotlib ● Gradient Descent
○ Seaborn ● Logistic Regression
○ plotly ● Clustering
● Sampling ● PCA
● Probability and random variables
Remember, these are just tools. More importantly, you’ll learn how to reason with data.
39

## slide 40

8839531
• Intros
• What is data science?
• What will you learn in this class?
• Course overview
Course Overview
• Data Science Lifecycle
(with Jake!)
Lecture 01, Data 100 Fall 2025
40

## slide 41

8839531
Prerequisites
41

## slide 42

Prerequisites
Official prerequisites for this course: 8839531
● Completion of Data 8.
● Completion of CS 61A, Data C88C, or Engineering 7.
● Co-enrollment in EE 16A or Math 54 or Stat 89A (i.e., linear algebra).
The prereqs are being strictly enforced ! We will not be teaching:
● How to use Python.
● How to use Jupyter notebooks.
● Inference from Data 8.
● Linear algebra (though we will review this topic to a greater degree since linear algebra is
a corequisite, not prerequisite).
Homework 1 and Lab 1 will help calibrate your background.
● For Homework 1, the Data 8 textbook will be helpful.
42

## slide 43

8839531
Staff
43

## slide 44

TAs
Head TA 8839531
Jake Pastoria Van Hovenga Sarah Kiefer James Geronimo
Sarika Pasumarthy Milena Novakovic Emrie Loh
TAs teach discussions and lead or assist in a wide variety of tasks (examples include:
developing content, exam prep, etc.). Contact info: ds100.org/fa25/staff
44

## slide 45

TAs
8839531
Rohan Bijukumar Sara Eginova Willy Guan Ella Hammond
Cristina Prieto Gisella Chan Kevin Hu
TAs teach discussions and lead or assist in a wide variety of tasks (examples include:
developing content, exam prep, etc.). Contact info: ds100.org/fa25/staff
45

## slide 46

UCS1s
8839531
Aadil Jamari Collin Duong Henry Hong Kathryn Sun Kelly Hu Alex Huang Neil Chen Skyla Ma
Daphne Yang Dennis Li
Tyler Pham Aarti Anand Annie Gao Brandon Carlos Charisse Yeung Clinton Fees
UCS1s help review and grade our assignments, answer lecture and Ed questions, host office
hours, and get trained for future semesters! Contact info: ds100.org/fa25/staff
46

## slide 47

UCS1s
8839531
Hridayaa Harian Jennifer Huang Majed AlFaraj Melody Wu Philip Ngo Rohit Vasantha Samion Suwito Sasha Murray
Calli Shif Sean Li Ved Barakam Yuhan Hua Zara Wang
UCS1s help review and grade our assignments, answer lecture and Ed questions, host office
hours, and get trained for future semesters! Contact info: ds100.org/fa25/staff
47

## slide 48

8839531
Course Logistics
48

## slide 49

Make sure to read the syllabus!
8839531
ds100.org/fa25/syllabus
49

## slide 50

8839531
Course Websites /
Platforms
50

## slide 51

Online Platforms
Course Website ( ds100.org/fa25 ) 8839531
● All lectures, assignments, and discussions are posted here.
DataHub ( data100.datahub.berkeley.edu )
● Where you will work on all assignments (links on the course website automatically take you here).
Ed ( edstem.org/us/courses/83980/discussion )
● A place to ask and answer questions about assignments and concepts.
● Where all announcements are posted (exam logistics, new assignment released, etc).
Pensieve ( pensieve.co )
● Where all assignments are submitted, and where your assignment grades will live. Not Gradescope!
Lecture Notes ( ds100.org/course-notes )
● A summary of each lecture. Think of the course notes as the unofficial course textbook!
Supplemental Textbook ( learningds.org )
● Supplemental reading (not synchronized with the class schedule).
51

## slide 52

Programming Environment for our Course: JupyterLab
8839531
52

## slide 53

Learning Advanced JupyterLab
JupyterLab offers notebooks and more tools for data science. 8839531
We’ll be accessing JupyterLab using DataHub ( data100.datahub.berkeley.edu ).
Resources for learning ~fancier~ JupyterLab functionality:
● The quickest intro is this great 2-minute overview by Serena Bonaretti .
○ Note: Unlike Serena’s example, in our course we’re using JupyterLab notebooks hosted on the
internet, not on your own local computer.
● The interface overview from the official docs has more details and short, embedded videos.
● A more detailed discussion from a bio/data angle: ~45 minute video .
● Full ~3h in-depth tutorial is available from the core team.
53

## slide 54

Office hours and discussions
8839531
Discussions and office hours start next week.
We need your pre-semester survey responses to assign discussion sections (Deadline is
Aug 30th).
If you have questions before next week, post to Ed !
54

## slide 55

8839531
Changes to Data 100
This Semester
55

## slide 56

Why Makes Changes to Data 100?
8839531
Where we could be! 🤩
Where we are
Student
Experience
in Data 100
Possible formats of Data 100
There may be a hiccup or two as we try things out. But, if needed, we will always make
adjustments to ensure things stay fair!
56

## slide 57

Changes to Data 100 This Semester
1. Assignments are submitted to Pensieve, not Gradescope. AI-assisted grading. 8839531
2. New tutoring program. AI-assisted grading frees up a lot of course staff time! More info soon.
3. One open-ended question on most assignments. Almost like a mini-project. Starting with HW 2B.
4. Two 50-minute computerized midterms instead of one 2-hour written midterm. You will sign up for one
testing slot between 9am and 7pm over three days. Randomization within questions to deter cheating.
5. Midterm retakes during dead week to recover from a low score. More info later in the semester.
6. Weekly catch-up session. Starting Week 2.
7. Mega-discussion for those who prefer lecture-style instruction. Standard discussions will be more focused
on interaction among students and individualized help.
8. Askademia: Have your questions answered live while you watch lecture recordings! More info soon.
57

## slide 58

Askademia
8839531
58

## slide 59

8839531
Pre-semester survey!
Interlude
2-min stretch break!
xkcd.com/2582
59

## slide 60

8839531
• Intros
• What is data science?
• What will you learn in this class?
• Course overview
Data Science
• Data Science Lifecycle
Lifecycle
Lecture 01, Data 100 Fall 2025
60

## slide 61

Data Science Lifecycle
The "data science lifecycle" you will see in the wild may be slightly different than the one we teach you, but 8839531
the core ideas are all the same.
61

## slide 62

Data Science Lifecycle
The data science lifecycle is a high-level 8839531
description of the data science
workflow.
Ask a Obtain
Note the two distinct entry points!
Question Data
Understand Understand
the World the Data
Reports, Decisions,
and Solutions
62

## slide 63

1. Question/Problem Formulation
● What problems should we solve?
8839531
● What hypotheses should we test?
● What are our metrics for success?
Ask a Obtain
Question Data
Understand Understand
the World the Data
Reports, Decisions,
and Solutions
63

## slide 64

2. Data Acquisition and Cleaning
● What data do we have and what
8839531
data do we need?
● How can we sample more data?
Ask a Obtain
● Is our data representative of the
Question Data
population we want to study?
Understand Understand
the World the Data
In Data 100, we hand you the data.
In real life, data can take years of
Reports, Decisions,
exploration and negotiation to obtain!
and Solutions
64

## slide 65

3. Exploratory Data Analysis & Visualization
● How is our data organized and
8839531
what does it contain?
● Do we have relevant data?
Ask a Obtain
● What are the biases, anomalies, or
Question Data
other issues with the data?
● How do we transform the data to
enable effective analysis?
Understand Understand
the World the Data
Reports, Decisions,
and Solutions
65

## slide 66

4. Prediction and Inference
● What does the data say about the
8839531
world?
● Does it answer our questions or
accurately solve the problem? Ask a Obtain
Question Data
● How robust are our conclusions
and can we trust the predictions?
Understand Understand
the World the Data
Reports, Decisions,
and Solutions
66

## slide 67

8839531
Start Pandas!
Time permitting
Lecture 01, Data 100 Fall 2025
67

## slide 68

8839531
Congratulations!!!
B
o
x
o
f
D
a
ta
You have collected or have been given
a box of data.
What does this "data" actually look like?
How will you work with it?
68

## slide 69

Data Scientists Love Tabular Data
"Tabular data" = data in a table. 8839531
Typically:
A row represents one observation
(here, a single person running for
president in a particular year).
A column represents some
characteristic, or feature, of that
observation (here, the political party of
that person).
In Data 8, you worked with the datascience library using Tables.
In Data 100 (and beyond), we’ll use an industry-standard library called pandas.
69

## slide 70

Introducing the Standard Python Data Science Tool: pandas
8839531
Stands for "panel data"
The Python Data
Analysis Library
a cartoon panda
The Data 100 logo
70

## slide 71

DataFrames
In the "language" of pandas, we call a table a DataFrame.
8839531
We think of DataFrames as collections of named columns, called Series.
A Series named "Candidate"
A DataFrame
71

## slide 72

Series
A Series is a 1-dimensional array-like object. It contains: 8839531
pd is the conventional
● A sequence of values of the same type.
alias for pandas
● A sequence of data labels, called the index.
import pandas as pd
s = pd. Series ([ "welcome" , "to" , "data 100" ])
Values , accessed by calling s. values
Index , accessed by calling s. index
72

## slide 73

Constructing a Series
● We can provide index labels for items in a Series by passing an index list.
8839531
s = pd. Series ([ -1, 10, 2 ], index = [ "a" , "b" , "c" ])
s. index
● A Series index can also be changed.
s. index = [ "first" , "second" , "third" ]
s. index
73

## slide 74

Selection in Series
● We can select a single value or a set of values in a Series using:
8839531
○ A single label
○ A list of labels
○ A filtering condition
s = pd. Series ([ 4, -2, 0, 6 ], index = [ "a" , "b" , "c" , "d" ])
74

## slide 75

Selection in Series
● We can select a single value or a set of values in a Series using:
8839531
○ A single label
○ A list of labels
○ A filtering condition
s = pd. Series ([ 4, -2, 0, 6 ], index = [ "a" , "b" , "c" , "d" ])
s[ "a" ]
A single string label A single value
75

## slide 76

Selection in Series
● We can select a single value or a set of values in a Series using:
8839531
○ A single label
○ A list of labels
○ A filtering condition
s = pd. Series ([ 4, -2, 0, 6 ], index = [ "a" , "b" , "c" , "d" ])
s[[ "a" , "c" ]]
A list of string labels
A Series
76

## slide 77

Selection in Series
● We can select a single value or a set of values in a Series using:
8839531
○ A single label
○ A list of labels
○ A filtering condition
s = pd. Series ([ 4, -2, 0, 6 ], index = [ "a" , "b" , "c" , "d" ])
How to select values in the Series that satisfy a condition:
1) Apply a boolean condition to the Series, creating a new boolean Series (often called a
"boolean mask").
2) Index into our original Series using the boolean mask. pandas selects only the entries
in the Series that satisfy the condition.
s > 0 s[s > 0]
Boolean mask
77

## slide 78

DataFrames of Series!
In Data 100, we primarily think of Series as columns in a DataFrame. 8839531
We can think of a DataFrame as a collection of Series that all share the same Index.
[...]
The Series "Year" The Series "Candidate" The DataFrame elections
78
Non-native English speaker note: The plural of "series" is "series". Sorry.

## slide 79

8839531
LECTURE 1
Course Overview
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
79
