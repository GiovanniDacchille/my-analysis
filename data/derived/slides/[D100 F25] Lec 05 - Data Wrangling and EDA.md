# [D100 F25] Lec 05 - Data Wrangling and EDA

- Source: `data/raw/data100/slides/[D100 F25] Lec 05 - Data Wrangling and EDA.pdf`
- SHA-256: `A9B9FE85365E32D5A231A4FE08204EB70DF3AE825DB964E4C80B8C3FA94B3C19`
- Pages: 43

## slide 1

4703861
Join at slido.com
#4703861
Click Present with Slido or install our Chrome extension to display joining
ⓘ
instructions for participants while presenting.

## slide 2

⚠ Reminder to start the Zoom recording!
4703861
💻 Lots of demo code today. Get ready to type!
LECTURE 5
Data Wrangling and EDA
Exploratory Data Analysis and its role in the data science lifecycle.
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
2

## slide 3

📣 Announcements
Homework 2A due tonight! 4703861
Homework 2B: first open-ended question!
Reminder: Josh has office hours in Evans 421 after every lecture. No prep required!
Optional small-group tutoring sign ups are open!
● You can enroll using the Sections Tool .
● You can add, drop, or change your tutoring slot up until Friday, September 26th.
● After that, we’ll lock enrollments until after Midterm 1.
● Then, you’ll have a chance to reassess whether tutoring makes sense for you.
The actual tutoring sessions begin Week 4 (next week).
Reminder: If you schedule a 1-1 call with Josh, put it on your calendar. If you can no longer
make your future time, cancel it so someone else can take your spot. 3

## slide 4

Plan for Next Few Weeks
4703861
?
Question & Data
Problem Acquisition
Formulation
Prediction and Exploratory
Inference Data Analysis
Reports, Decisions,
and Solutions
(Weeks 1 and 2) (Week 3)
Exploring and Cleaning Tabular Data Data Science in Practice
From datascience to pandas EDA, Data Cleaning, Text processing (regular expressions)
4

## slide 5

4703861
Exploratory Data Analysis (EDA)
From Lecture 1
EDA is unboxing
for data!
5

## slide 6

The Data Science Lifecycle is a Cycle
In practice, EDA informs whether you need more data to address your research question. 4703861
Question & Data
Problem Acquisition
Formulation
Prediction and Exploratory
Inference Data Analysis
Reports, Decisions,
and Solutions
6

## slide 7

Structure -- the "shape" of a data file 4703861
Granularity -- how fine/coarse is each
datum
Temporality -- how is the data situated in
time
Key Data
Faithfulness -- how well does the data
Properties to
capture "reality"
Consider in EDA
7

## slide 8

Rectangular Data
Fields /Attributes/
4703861
Features/Columns
We often prefer rectangular data for data analysis
• Easy to manipulate and analyze
swoR/
• Big part of data cleaning: Reshape to be more rectangular
• Example: text file of spam emails → table of word counts
sdroceR
Two kinds of rectangular data: Tables and Matrices.
Tables (DataFrames in R/Python) Matrices
● Named columns with different types ● Numeric data of the same type (float,
● Manipulated w/ data transformation int, etc.)
functions (group by, join, filter …) ● Manipulated w/ linear algebra
● Faster computation, but less flexible
8

## slide 9

Other Illnesses During the COVID-19 Pandemic
4703861
Source: New York Times
9

## slide 10

Other Illnesses During the COVID-19 Pandemic
4703861
You're an analyst at the CDC.
How do you calculate these values?
TB: Tuberculosis
Incidence: # cases per 100,000 people
Source: CDC (Centers for Disease Control and Prevention)
U.S. TB incidence → Need U.S. TB case counts and U.S. population
U.S. TB case counts → State-level TB case counts
State-level TB case counts → Hospital-level TB case counts
10

## slide 11

CSV: Comma-Separated Values
TB data from CDC ( source ) 4703861
CSV is a very common tabular file format.
● Records (rows) are delimited by a
newline: '\n'
● Fields (columns) are delimited by
commas: ','
Pandas: pd.read_csv (header=...)
Fields /Attributes/Features/Columns
Demo Slides swoR/
U.S. jurisdiction TB cases 2019 …
sdroceR
0 Total 8,900 …
lec05-part-1-eda-tuberculosis.ipynb
1 Alabama 87 …
11

## slide 12

(we'll come back to this!)
Structure -- the "shape" of a data file 4703861
Granularity -- how fine/coarse is each
datum → a single "piece" of data
Temporality -- how is the data situated in
Key Data
time
Properties to
Faithfulness -- how well does the data
capture "reality"
Consider in EDA
12

## slide 13

An Important Conundrum in Data Science
4703861
Singular "data" "The data shows …"
Plural "data" (datums) "The data show …"
Either is fine 🙂
13

## slide 14

Granularity: How Fine/Coarse Is Each Datum?
Row 1 4703861
Row 1 Row 2 Row 3
Row 1 Row 2 Row 3
Fine Coarse
Grained Grained
What does each record (row) represent?
● Examples: a single purchase, a single person, a group of users
● Some data will include summaries (aka rollups ) as records.
If the data are coarse , how were the records aggregated?
● Summing, averaging, or something else?
14

## slide 15

H
o
w
to D
o
c n
h o
a
n t 4703861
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
What does each row of the `elections`
dataset represent? In other words, what
is granularity of `elections`?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 16

Granularity of elections
Each row of elections represents a unique combination of candidate and year. 4703861
● Assumptions: One election per year and candidate represents one party per election.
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
n t 4703861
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
the `babynames` dataset?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 18

Granularity of babynames
Each row of babynames represents a unique combination of name, state, sex, and year. 4703861
18

## slide 19

Granularity of TB data
4703861
What does each row of the TB data represent?
Do all rows have the same granularity?
Demo Slides
lec05-part-1-eda-tuberculosis.ipynb
Image source: NPR
19

## slide 20

Multiple Files Structure -- the "shape" of a data file 4703861
File Format
Variable Type Granularity -- how fine/coarse is each
datum
Temporality -- how is the data situated in
time
Key Data
Faithfulness -- how well does the data
Properties to
capture "reality"
Consider in EDA
20

## slide 21

Joining Multiple Files
4703861
Incidence = Case Count / Population
TB case counts → CDC data
U.S. population → Census data
It's time to merge!
Demo Slides
lec05-part-1-eda-tuberculosis.ipynb
Image source: R4DS 21

## slide 22

4703861
2-minute stretch break!
GPT4o
22

## slide 23

Multiple Files Structure -- the "shape" of a data file 4703861
File Format
Variable Type Granularity -- how fine/coarse is each
datum
Temporality -- how is the data situated in
time
Key Data
Faithfulness -- how well does the data
Properties to
capture "reality"
Consider in EDA
23

## slide 24

TSV: Tab Separated Values
Another common table file format. 4703861
● Fields are delimited by '\t' (tab)
● Like a CSV with tabs instead of commas
pd.read_csv : Need to specify
delimiter= '\t'
Demo Slides
lec05-part-2-eda-structure.ipynb
TaB soda: Precursor to Diet Coke 24

## slide 25

JSON: JavaScript Object Notation
CA Senators+Reps data ( congress.gov API ) 4703861
Very similar to Python dictionaries
● Self-documenting: Metadata (data about
the data) + records in the same file
pd.read_json()
pd.DataFrame(json_dict)
Demo Slides
JSON is non-rectangular, so good to
inspect the file before importing.
lec05-part-2-eda-structure.ipynb ●
Nested tables
● Inconsistent fields across records
25

## slide 26

Multiple Files Structure -- the "shape" of a data file 4703861
File Format
Variable Type Granularity -- how fine/coarse is each
datum
Temporality -- how is the data situated in
time
Key Data
Faithfulness -- how well does the data
Properties to
capture "reality"
Consider in EDA
26

## slide 27

Variable Feature Types
Variable 4703861
Qualitative
Quantitative
(categorical)
Measurable numerical values
Examples:
• Price
Ordinal Nominal
• Temperature
• Age
Ordered categories Unordered categories
Examples:
Examples:
• Phone brand
• Grade level
• Randomly assigned
• Age group
ID numbers
27
A safe default: Store qualitative data as strings!

## slide 28

Variable Types
4703861
What is the feature type of each variable?
Q Variable Feature Type Variable
1 CO level (ppm)
Quantitative
2
2 Income bracket
Quantitative Qualitative
Qualitative Ordinal
(low, med, high)
3 Race/Ethnicity Qualitative Nominal
4 Political party Ordinal Nominal
Qualitative Ordinal / Nominal
5 Year
Quantitative / Qualitative Ordinal
6 GPA
Quantitative / Qualitative Ordinal
The distinction between categories is
7 U.S. Postal Code
Slido! sometimes murky. Context matters!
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
n t 4703861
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
What type of variable is a
U.S. postal code (e.g.,
94705?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 30

Postal (ZIP) codes are not randomly assigned!
4703861
If we stored
ZIP as an
integer, what
could go
wrong? Think
about the
northeast!
30

## slide 31

Structure -- the "shape" of a data file 4703861
Granularity -- how fine/coarse is each
datum
Temporality -- how is the data situated in
time
Key Data
Faithfulness -- how well does the data
Properties to
capture "reality"
Consider in EDA
31

## slide 32

4703861
What type of variable is a
datetime (e.g., 01/01/2025
3:30pm)?
Click Present with Slido or install our Chrome extension to activate this poll
ⓘ
while presenting.

## slide 33

Quantitatively Storing Datetimes
4703861
As humans, we write datetimes as strings: 01/01/2025 3:30pm
There are 13 characters in the string 010120250330p
Datetime column with 1 billion entries → ~13 billion characters → 13 GB column 😱
What if we stored datetimes as integers?
1 billion integers → ~4 billion bytes → 4 GB column 😎
33

## slide 34

Temporality: Unix / POSIX Time
Datetimes measured in seconds since January 1st 1970 UTC 4703861
(Coordinated Universal Time)
Feb 4, 2025 5:00pm PDT → 1738674000
(1,738,674,000 seconds)
Feb 4, 1950 5:00pm PDT → -628167600
(-628,167,600 seconds)
Another bonus of numeric representation: We can do math!
For example, we can calculate # days between dates using subtraction and division.
34

## slide 35

Unix / POSIX Time
Berkeley PD calls for service data 4703861
pd.to_datetime()
pd.series.dt.date()
pd.series.dt.dayofweek()
pd.series.dt.hour()
...
Demo Slides
lec05-part-2-eda-structure.ipynb
35

## slide 36

Structure -- the "shape" of a data file 4703861
Granularity -- how fine/coarse is each
datum
Temporality -- how is the data situated in
time
Key Data
Faithfulness -- how well does the data
Properties to
capture "reality"
Consider in EDA
36

## slide 37

4703861
What are some potential
issues with this dataset? You
can answer more than once.
Click Present with Slido or install our Chrome extension to activate this poll
ⓘ
while presenting.

## slide 38

What are Some Potential Issues with this Dataset?
4703861
ID Category State Location Device Purchased …
0 Shoes CA CA 1 1 …
1 Socks NM NM 1 0 …
2 Socks XY XY 1 0 …
3 Shirts NY NY 1 NA …
4 Shoes FL FL 1 0 …
4 Shoes FL FL 1 0 …
5 Shirts CA CA 1 0 …
6 Pnts TX TX 1 1 …
7 Hats CA CA 1 -1 …
… … … … … … …
38

## slide 39

Faithfulness: Do I trust this data?
4703861
Labeling or Spelling
Fully Duplicated Missing data
Errors
Records or Fields
Need to think carefully about
Apply corrections. Only
Identify and ignore/drop. why the data is missing.
ignore if you have to.
Examples
" " 1970, 2000
0, -1 NaN
999, 12345 Null
NaN: "Not a Number"
Real zero or NaN placeholder? Sometimes both!
See footnote 12 in onlinelibrary.wiley.com/doi/abs/10.1111/jels.12343
39

## slide 40

Missing Data: Approaches
NaN 4703861
A. Keep as
● A good default.
● If qualitative/categorical → Consider creating a "Missing" category.
B. Drop records with missing values
● Typically a bad default!
● Temperature probe went offline for a minute → Likely missing at random → OK to drop
● Police officer never records outcomes of vehicle stops → Likely not missing at random
C. Imputation/Interpolation : Infer missing values
● Mean/median imputation: replace NaN with mean/median
● Hot deck imputation: use a random non-NaN value
● Regression imputation: use a model to predict value
(beyond this course)
● Multiple imputation: multiple random values + check sensitivity
40

## slide 41

Missing Values
4703861
Berkeley PD calls for service data
Approaches:
• Keep missing values as NaN
• Drop missing values
• Impute
pd.series.isna()
Demo Slides pd.DataFrame.info()
lec05-part-2-eda-structure.ipynb
41

## slide 42

Structure -- the "shape" of a data file 4703861
Granularity -- how fine/coarse is each
datum
Temporality -- how is the data situated in
time
Faithfulness -- how well does the data
capture "reality"
We did it!
42

## slide 43

4703861
LECTURE 5
Data Wrangling and EDA
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
43
