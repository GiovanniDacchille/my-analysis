# [D100 F25] Lec 13 - CCAO Case Study (HCE)

- Source: `data/raw/data100/slides/[D100 F25] Lec 13 - CCAO Case Study (HCE).pdf`
- SHA-256: `AFD5BDBF06CF949AE20076D2EE51E05EC5D61E723030FFED5567490554F395BC`
- Pages: 50

## slide 1

H
o
w
to D
o
c n
h
a o
n t 2539733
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
Join at slido.com
#2539733
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 2

2539733
Human Contexts and Ethics Guest Lecture
Fairness in Housing Appraisal
Contextualizing the Cook County Assessor’s Office Open Data Initiative
Ari Edmundson
Data 100/Data 200, Fall 2025 @ UC Berkeley

## slide 3

Case Study: Cook County Assessor’s Office and Property
2539733
Appraisal
We start with an institution: Cook County
Assessor’s Office (CCAO) - Chicago, IL and
surrounding townships
It has a mandate to assess the value of all
commercial and residential property values every
three years in order to determine property taxes

## slide 4

2539733
The Problem
The Response
Key Takeaways

## slide 5

2539733
The Problem

## slide 6

2539733
The Chicago Tribune , June 10, 2017

## slide 7

2539733
The Chicago Tribune , June 10, 2017

## slide 8

2539733
Progressive
Proportional
Tax rate
Regressive
Income

## slide 9

2539733
The Chicago Tribune , June 10, 2017

## slide 10

1942992
https://www.clccrul.org/bpnc-v-berrios-facts?r
q=berrios

## slide 11

H
o
w
to D
o
c n
h
a o
n t 2539733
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
Most homeowners would
generally prefer tax
assessors to
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 12

H
o
w
to D
o
c n
h
a o
n t 2539733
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
Which of the following is an
example of a regressive
tax?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 13

2539733

## slide 14

The role of the appeals
2539733
process in producing
inequity.
“Appeals are a good thing,” Thomas
Jaconetty, deputy assessor for
valuation and appeals, said in an
interview. “The goal here is fairness.
We made the numbers. We can
change them.”
Fairness as equal access: “anyone
can appeal” - but that’s not really the
case:
Part of a deeper, institutional
pattern, potential corruption

## slide 15

Human impacts 2539733
The Chicago Tribune , June 10, 2017

## slide 16

H
o
w
to D
o
c n
h
a o
n t 2539733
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
What was identified as the primary cause
of the “unfair burdenˮ in Cook County
property assessment?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 17

2539733
The Response

## slide 18

CCAO’s mandate under new Assessor
2539733
● Distributional equity in property taxation =
properties of same value treated alike
during assessments
● Creates new Office of Data Science

## slide 19

Data science lifecycle 2539733
Ask a Obtain
Question Data
The data science lifecycle is a
high-level description of the
data science workflow.
Note the two distinct entry
Understand Understand
points!
the World the Data
Reports, Decisions,
and Solutions

## slide 20

1. Question/Problem Formulation 2539733
What problems are we trying to solve?
1. “Accurately*, uniformly, and
Ask a Question
impartially assess the value of a
home”
a. → accurately predict the sale
price of a home within the next
year
2. Create a “robust pipeline” that
assesses at scale, and and is fair to
all people, across perceived racial and
income differences
What are our metrics for success?

## slide 21

H
o
w
to D
o
c n
h
a o
n t 2539733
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
Which of the following best describes the
goal of the CCAO and it's new data
science department?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 22

H
o
w
to D
o
c n
h
a o
n t 2539733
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
Are the goals on the
previous slide equivalent to
one another?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 23

2539733
Restore public trust in the CCAO
Series of translations
Ensure distributional equity in property taxes by
maintaining a flat tax rate How do these goals
get held to be
Undermine the ability of wealthy homeowners to
equivalent?
disproportionately win appeals at the Board of Review
How does a detour
Send out fair assessments at scale to every
through the
household every three years
abstractions of data
and algorithms
Create robust pipeline that estimates the value of
address a social
each property accurately, uniformly, and impartially
problem?

## slide 24

1. Question/Problem Formulation 2539733
a. What is an assessment of a
home’s value?
b. What does it mean for Ask a Question
assessments to be accurate?
c. What does accuracy have to do
with fairness?

## slide 25

1. Question/Problem Formulation 2539733
a. What is an assessment?
An estimate of the value of a home
Ask a Question
What is the value of a home? What
determines it? How do we know?
One can imagine many different
responses…

## slide 26

1. Question/Problem Formulation 2539733
a. What is an assessment?
An estimate of the value of a home
Ask a Question
What is the value of a home? What
determines it? How do we know?
Here: its market value
The “true” value of a home is only
determined only at the moment of its
sale (at least as far as property tax
assessors are concerned)

## slide 27

H
o
w
to D
o
c n
h
a o
n t 2539733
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
The monetary value of a
home that hasnʼt been sold
in ten years is...
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 28

1. Question/Problem Formulation 2539733
a. What is an assessment?
Obviously the assessor can’t make
Ask a Question
everyone sell their house every year.
So how do they generate a reliable
estimate?
Make predictions

## slide 29

2. Data Acquisition and Cleaning 2539733
● What data do we have and what data
do we need?
● How will we sample more data?
● Is our data representative of the
population we want to study?
Obtain Data

## slide 30

What’s in the data? 2539733
1. Sales data
a. All recorded sales data 2013-2019
2. Property characteristics
a. Property Identification Number
b. Physical characteristics (Age, Bedroom, Baths,
Square feet, Neighborhood, Site Desirability,
etc.)
How was this data collected? When? By whom? For what
purposes? How and why were particular categories
created?

## slide 31

What’s in the data? 2539733
Are these attributes differentially reported?
How are “improvements” (i.e. renovations) tracked and
updated?
How might these attributes be differentially reported?
Which data is missing, and for which neighborhoods or
populations is it missing? And how do you know?
What other data sources might be valuable?
Creating new attributes (flood plains, airport flight path)

## slide 32

What’s in the Data? 2539733
Which attributes are most predictive of
sales price?
Is the data uniformly distributed? Do all
neighborhoods have up to date data? Same
granularity? Or do some neighborhoods
have missing or outdated data?
CCAO noticed that low income
neighborhoods had disproportionately
spottier data
Understand the Data
Need to develop new data collection
practices--including finding new sources of
data

## slide 33

4. Prediction and Inference 2539733
● What does the data say about the world?
● Does it answer our questions or accurately solve the problem?
● How robust are our conclusions and can we trust the predictions?
Understand the
World
Reports,
Decisions, and
Solutions

## slide 34

Predicting housing prices at scale (“mass appraisal”) 2539733
Predict sale price (“fair market value”) of unsold properties by discovering
patterns in data sets containing known sale prices and characteristics of
similar and nearby properties.
How do I know if my assessment is accurate*? What counts as getting
close? Who decides?
One option: measure Root Mean Square Error (RMSE)
Is RMSE a good proxy for fairness in this context?

## slide 35

Predicting housing prices at scale (“mass appraisal”) 2539733
Broad metrics of error like RMSE can be limiting when evaluating the
“fairness” of a property appraisal system.
RMSE doesn’t tell you:
● The distribution of the errors
● The sign (+/-) of the errors
● The relative size of the errors
In short - it doesn’t tell you anything about regressivity

## slide 36

2539733
The Chicago Tribune , June 10, 2017

## slide 37

Translating fairness into accuracy
2539733
Standardized metrics of error, loss, are products of professionalized
expert institutions.
These standards are often produced for many good reasons.
But they’re not natural facts about fairness in the world. They’re the
results of decisions made by experts.
Experts are important, but they’re also fallible, and their
knowledge-making practices are always political and reflect
particular conceptions of what’s good and right.
What are some alternatives?

## slide 38

2539733
IAAO standards set limits to
how regressive a model should
be
But that framing is a political
choice
For example: you could
mandate that average errors in
the lowest quintile must reduce
rather than increase the tax
burden (i.e. that error must
always be progressive)
The Chicago Tribune , June 10, 2017

## slide 39

H
o
w
to D
o
c n
h
a o
n t 2539733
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
What does it mean to say the
choice of a measure of error is
a political choice?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 40

H
o
w
to D
o
c n
h
a o
n t 2539733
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
Which of the following best captures
your intuition about the meaning of
fairness in this context?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 41

Translating fairness into accuracy 2539733
What does an error mean? How is it experienced?
The experience of being over/under-assessed is simply different depending
on who you are.
“Fairness as accuracy” overlooks effects of cumulative harms,
dispossessions
Fairness vs egalitarianism
Fairness beyond abstractions - how do numbers do things in the world?

## slide 42

Social trust and translating fairness into accuracy 2539733
Why should any individual believe that the model is accurate for their property?
The CCAO counts on its performance of “transparency” (putting data, models,
pipeline onto GitLab) to foster public trust in the accuracy/fairness of the system
We often expect the numbers to “speak for themselves”--but it takes social work to
put them to work

## slide 43

2539733
Restore public trust in the CCAO
Series of translations
Ensure distributional equity in property taxes by
maintaining a flat tax rate How do these goals
get held to be
Undermine the ability of wealthy homeowners to
equivalent?
disproportionately win appeals at the Board of Review
How does a detour
Send out fair assessments at scale to every
through the
household every three years
abstractions of data
and algorithms
Create robust pipeline that estimates the value of
address a social
each property accurately, uniformly, and impartially
problem?
Create a model that makes predictions about
individual home prices with error that falls within some
specified threshold

## slide 44

2539733
Hyde Park Herald,
September 11th, 2025

## slide 45

What happens to your predictions once they circulate in the wider
2539733
world? What work do they do? How do they shift power?
https://www.axios.com/local/chica https://wgntv.com/news/co https://www.axios.com/local/chicag
go/2023/05/22/cook-county-prope ver-story/tax-pilsen/ o/2022/12/01/why-chicagos-propert
rty-tax-appeal-process y-tax-bills-so-high

## slide 46

2539733
Key Takeaways

## slide 47

Key Takeaways 2539733
We’ve been asking:
● Under what conditions can data science solve a social problem?
● Under what conditions can a detour through abstractions (numbers,
data, models) bring about social change?
In this case:
● How does accuracy contribute to making a system more or less fair?
● Under what conditions does accuracy become equivalent to fairness?

## slide 48

Key Takeaways 2539733
Accuracy is not one, simple thing
Fairness is not one, simple thing
When evaluating the accuracy and fairness of your model:
● Think about the model as part of a larger system
● Pay attention to the underlying distribution of social power
● Consider the concrete impacts the system on different identities, on
people differently positioned in society.
○ The same mathematical error doesn’t have the same impact on
everyone

## slide 49

Key Takeaways 2539733
Accuracy isn’t “neutral:” trying to make accuracy equivalent to fairness is
always a political act
● It involves a commitment to a particular and contestable vision of a
good social order
● Which means prioritizing some interests over others
Improving accuracy doesn’t necessarily bring about fairness
● The numbers don’t “speak for themselves”
● Making accuracy equate to fairness is a rhetorical act that might fail to
persuade (homeowners, voters, members of the Review Board) and
engender social trust

## slide 50

H
o
w
to D
o
c n
h
a o
n t 2539733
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
Write down one take-away
from today's lecture
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension
