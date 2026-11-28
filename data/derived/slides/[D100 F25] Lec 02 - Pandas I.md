# [D100 F25] Lec 02 - Pandas I

- Source: `data/raw/data100/slides/[D100 F25] Lec 02 - Pandas I.pdf`
- SHA-256: `BF758083CBD79595D0B8687B3770E55EE860CD15106A4BBC0D0E3467D8E1BB81`
- Pages: 74

## slide 1

3349541
Join at slido.com
#3349541
Click Present with Slido or install our Chrome extension to display joining
ⓘ
instructions for participants while presenting.
1

## slide 2

⚠ Reminder to start the Zoom recording!
3349541
LECTURE 2
Pandas, Part I
Introduction to pandas syntax, operators, and functions
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
2

## slide 3

Announcements!
3349541
Assignments due soon (Submit both on Pensieve)
● Lab 1 due tomorrow!
● Homework 1 due Thursday, Sept. 4th
Discussions start today! [ Mega discussion 4-5p in Dwinelle 145 is open to all. ]
Office Hours start today! Calendar here . Josh's OH right after lecture in Evans 421.
Catch-Up Session begins this Friday 3-4p in Evans 458!
3

## slide 4

Recall the Data Science Lifecycle
3349541
?
Question & Data
Problem Acquisition
Formulation
Prediction and Exploratory
Inference Data Analysis
Reports, Decisions,
and Solutions
4

## slide 5

Plan for First Few Weeks
3349541
?
Question & Data
Problem Acquisition
Formulation
Prediction and Exploratory
Inference Data Analysis
Reports, Decisions,
and Solutions
(Weeks 2 and 3) (Weeks 3 and 4)
Exploring and Cleaning Tabular Data Data Science in Practice
From datascience to pandas EDA, Data Cleaning, Text processing (regular expressions)
5

## slide 6

3349541
• Introduce pandas, an important
Python library for working with data
• Key data structures: DataFrames,
Series, Indices
• Extracting data: loc, iloc, []
This is the first of a three-lecture sequence
about pandas.
Goals for This
Get ready: lots of code incoming!
Lecture
• Lecture: introduce high-level concepts
• Lab, homework: practical
experimentation
Lecture 02, Data 100 Fall 2025
6

## slide 7

3349541
• Tabular data
• Series, DataFrames, and Indices
• Data extraction with loc, iloc, and []
Agenda
Lecture 02, Data 100 Fall 2025
7

## slide 8

3349541
• Tabular data
• Series, DataFrames, and Indices
• Data extraction with loc, iloc, and []
Tabular Data
Lecture 02, Data 100 Fall 2025
8

## slide 9

3349541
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
9

## slide 10

Data Scientists Love Tabular Data
"Tabular data" = data in a table. 3349541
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
10

## slide 11

Introducing the Standard Python Data Science Tool: pandas
3349541
Stands for "panel data"
The Python Data
Analysis Library
a cartoon panda
The Data 100 logo
11

## slide 12

Accessing Today's Lecture Code
󰍽 3349541
󰍹
ds100.org/fa25
During demos, you are encouraged to have a laptop+notebook open to work alongside us!
12

## slide 13

Accessing Today's Lecture Code
3349541
󰍼
Data used in this lecture
Unofficial datascience → pandas translations
Primary notebook for lecture
During demos, you are encouraged to have a laptop+notebook open to work alongside us!
13

## slide 14

Introducing the Standard Python Data Science Tool: pandas
pandas is the standard tool across research and industry for working with tabular data. 3349541
Using pandas, we can:
● Arrange data in a tabular format.
● Extract useful information filtered by specific conditions.
● Operate on data to gain new insights.
● Apply NumPy functions to our data (our friends from Data 8).
● Perform vectorized computations to speed up our analysis (Lab 1).
The first week of Data 100 will serve as a "bootcamp" in helping you build familiarity with
operating on data with pandas.
Your Data 8 knowledge will serve you well! Much of our work will be in translating syntax .
14

## slide 15

DataFrames
In the "language" of pandas, we call a table a DataFrame. 3349541
We think of DataFrames as collections of named columns, called Series.
A Series named "Candidate"
A DataFrame
15

## slide 16

Series
A Series is a 1-dimensional array-like object. It contains: 3349541
pd is the conventional
● A sequence of values of the same type.
alias for pandas
● A sequence of data labels, called the index.
import pandas as pd
s = pd. Series ([ "welcome" , "to" , "data 100" ])
Values , accessed by calling s. values
Index , accessed by calling s. index
16

## slide 17

Constructing a Series
● We can provide index labels for items in a Series by passing an index list. 3349541
s = pd. Series ([ -1, 10, 2 ], index = [ "a" , "b" , "c" ])
s. index
● A Series index can also be changed.
s. index = [ "first" , "second" , "third" ]
s. index
17

## slide 18

Selection in Series
● We can select a single value or a set of values in a Series using: 3349541
○ A single label
○ A list of labels
○ A filtering condition
s = pd. Series ([ 4, -2, 0, 6 ], index = [ "a" , "b" , "c" , "d" ])
18

## slide 19

Selection in Series
● We can select a single value or a set of values in a Series using: 3349541
○ A single label
○ A list of labels
○ A filtering condition
s = pd. Series ([ 4, -2, 0, 6 ], index = [ "a" , "b" , "c" , "d" ])
s[ "a" ]
A single string label A single value
19

## slide 20

Selection in Series
● We can select a single value or a set of values in a Series using: 3349541
○ A single label
○ A list of labels
○ A filtering condition
s = pd. Series ([ 4, -2, 0, 6 ], index = [ "a" , "b" , "c" , "d" ])
s[[ "a" , "c" ]]
A list of string labels
A Series
20

## slide 21

Selection in Series
● We can select a single value or a set of values in a Series using: 3349541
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
21

## slide 22

Nuts and bolts of Series
3349541
Demo Slides
lec02.ipynb
22

## slide 23

3349541
What is the output of the following code?
Think for a moment, then try it out at the
end of the notebook!
Click Present with Slido or install our Chrome extension to activate this poll
ⓘ
while presenting.

## slide 24

DataFrames of Series!
In Data 100, we primarily think of Series as columns in a DataFrame. 3349541
We can think of a DataFrame as a collection of Series that all share the same Index.
[...]
The Series "Year" The Series "Candidate" The DataFrame elections
24
Non-native English speaker note: The plural of "series" is "series". Sorry.

## slide 25

3349541
• Tabular data (Covered last lecture!)
• DataFrames, Series, and Indices
• Data extraction with loc, iloc, and []
DataFrames,
Series, and Indices
Lecture 02, Data 100 Fall 2025
25

## slide 26

The Relationship Between DataFrames, Series, and Indices
We can think of a DataFrame as a collection of Series that all share the same Index . 3349541
● Candidate, Party, %, Year, and Result Series all share an Index from 0 to 5.
Candidate Series Party Series % Series Year Series Result Series
26

## slide 27

Creating a DataFrame
The syntax of creating DataFrame is: 3349541
pandas. DataFrame (data, index, columns)
Many approaches exist for creating a DataFrame. Here, we will go over the most popular ones.
● From a CSV file.
● Using a list and column name(s).
● From a dictionary.
● From a Series.
Understanding the syntax we show you is far more important than memorizing it.
● Great data scientists look up syntax all the time (even basic syntax!).
Knowing what you want to do is more essential than knowing precisely how to code it.
● LLMs, Google, and documentation are good at the precise "how".
27

## slide 28

Creating a DataFrame
The syntax of creating DataFrame is: 3349541
pandas. DataFrame (data, index, columns)
Many approaches exist for creating a DataFrame. Here, we will go over the most popular ones.
● From a CSV file. elections = pd. read_csv ( "data/elections.csv" )
● Using a list and column name(s).
● From a dictionary.
● From a Series.
The DataFrame elections
28

## slide 29

Creating a DataFrame
The syntax of creating DataFrame is: 3349541
pandas. DataFrame (data, index, columns)
Many approaches exist for creating a DataFrame. Here, we will go over the most popular ones.
● From a CSV file. elections = pd. read_csv ( "data/elections.csv" , index_col= "Year" )
● Using a list and column name(s).
● From a dictionary.
● From a Series.
The DataFrame elections with "Year" as Index 29

## slide 30

Creating a DataFrame
3349541
Many approaches exist for creating a DataFrame. Here, we will go over the most popular ones.
● From a CSV file.
● Using a list and column name(s).
● From a dictionary.
● From a Series. Each sublist is a row or observation.
pd. DataFrame ([ 1 , 2 , 3 ], pd. DataFrame ([[ 1 , "one" ], [ 2 , "two" ]],
columns=[ "Numbers" ]) columns = [ "Number" , "Description" ])
30

## slide 31

Creating a DataFrame
3349541
Many approaches exist for creating a DataFrame. Here, we will go over the most popular ones.
● From a CSV file.
● Using a list and column name(s).
● From a dictionary.
Specify columns of the DataFrame
● From a Series.
pd. DataFrame ({ "Fruit" :[ "Strawberry" , "Orange" ],
"Price" : [ 5.49 , 3.99 ]})
Looks like JSON file format!
pd. DataFrame ([{ "Fruit" : "Strawberry" , "Price" : 5.49 },
Future lecture.
{ "Fruit" : "Orange" , "Price" : 3.99 }])
Specify rows of the DataFrame
31

## slide 32

Creating a DataFrame
3349541
Many approaches exist for creating a DataFrame. Here, we will go over the most popular ones.
● From a CSV file.
● Using a list and column name(s).
● From a dictionary.
● From a Series.
s_a = pd. Series ([ "a1" , "a2" , "a3" ], index = [ "r1" , "r2" , "r3" ])
s_b = pd. Series ([ "b1" , "b2" , "b3" ], index = [ "r1" , "r2" , "r3" ])
pd. DataFrame ({ "A-column" :s_a, "B-column" :s_b})
pd. DataFrame (s_a)
s_a. to_frame ()
32

## slide 33

Indices Are Not Necessarily Row Numbers
The Index (a.k.a. row labels) can also: 3349541
● Be non-numeric.
● Have a name, e.g., "Candidate".
# Creating a DataFrame from a CSV file and specifying the Index column
elections = pd. read_csv ( "data/elections.csv" , index_col = "Candidate" )
33

## slide 34

Indices Are Not Necessarily Unique
The row labels of an index can be non-unique. 3349541
● Left: The index values are unique and numeric, acting as a row number. The default!
● Right: The index values are named and non-unique.
34
When are non-unique indices useful? Note that performance is worse when non-unique .

## slide 35

Modifying Indices
● We can select a new column and set it as the index of the DataFrame. 3349541
elections = elections. set_index ( "Candidate" )
On the Data 100 Reference Sheet !
35

## slide 36

Resetting the Index
● We can change our mind and reset the Index back to the default list of integers. 3349541
elections = elections. reset_index ()
On the Data 100 Reference Sheet !
36

## slide 37

Column Names Are Usually Unique!
Column names in pandas are almost always unique. 3349541
● Example: Really shouldn’t have two columns named "Candidate".
37

## slide 38

Retrieving the Index, Columns, and shape
elections = elections. set_index ( "Candidate" )
3349541
To extract row labels, use DataFrame. index : elections. index
To extract column labels, use DataFrame. columns :
elections. columns
For dimensions use DataFrame. shape : elections. shape
38

## slide 39

DataFrame construction
3349541
Demo Slides
lec02.ipynb
39

## slide 40

3349541
Which of the following lines
of code creates this
DataFrame?
Click Present with Slido or install our Chrome extension to activate this poll
ⓘ
while presenting.

## slide 41

Slido solution
Slido solution is in the lecture demo code! 3349541
41

## slide 42

The DataFrame API
The API for the DataFrame class is enormous. 3349541
● API: "Application Programming Interface".
● The API is the set of abstractions supported by the class (e.g., DataFrame.index)
Full documentation is at pandas.pydata.org/docs/reference/api/pandas.DataFrame.html
● Compare with the Table class from Data8: data8.org/datascience/tables.html
● We will only consider a tiny portion of the pandas API.
We want you to get familiar with the real world programming practice of… looking up syntax!
● Ask an LLM, check the pandas documentation, read Stack Overflow, Google, etc.
42

## slide 43

3349541
Interlude
2-min stretch break!
43

## slide 44

3349541
• Tabular data
Data Extraction
• DataFrames, Series, and Indices
• Data extraction with loc, iloc, and []
with loc, iloc,
and [ ]
Lecture 02, Data 100 Fall 2025
44

## slide 45

Extracting Data
There are lots of different ways to extract rows and columns of interest from a DataFrame: 3349541
● Grab the first or last n rows in the DataFrame
● Grab data with a certain label.
● Grab data at a certain position.
We'll find that all three of these methods are useful to us in different contexts.
45

## slide 46

.head and .tail
The simplest scenarios: Extract the first or last n rows. 3349541
● df.head(n) returns the first n rows of the DataFrame df.
● df.tail(n) returns the last n rows.
elections elections.head(5)
elections.tail(5)
46
Note: If you don't specify n, elections.head() returns 5 rows by default. Common practice!

## slide 47

Label-based Extraction: .loc
A more complex task: Extract data with specific column or index labels. 3349541
df. loc [row_labels, column_labels] . loc stands for location
The .loc accessor allows us to specify labels of rows and columns we wish to extract.
● Labels are the bolded text at the top and left of a DataFrame.
Column labels
Row labels
47

## slide 48

Label-based Extraction: .loc
Each of the two arguments to .loc can be: 3349541
● A list.
● A slice (inclusive of the right hand side of the slice).
● A single value.
48

## slide 49

Label-based Extraction: .loc
Each of the two arguments to .loc can be: 3349541
● A list.
● A slice (inclusive of the right hand side of the slice).
● A single value.
List List
elections. loc [[ 87 , 25 , 179 ], [ "Year" , "Candidate" , "Result" ]]
Select the columns with labels
"Year", "Candidate", and "Result".
Select the rows with
labels 87, 25, and 179.
49

## slide 50

Label-based Extraction: .loc
Each of the two arguments to .loc can be: 3349541
● A list.
● A slice (inclusive of the right hand side of the slice).
● A single value.
List Slice
elections. loc [[ 87 , 25 , 179 ], "Popular vote" : "%" ]
Select all columns starting
from "Popular vote" until "%".
Select the rows with
labels 87, 25, and 179.
50

## slide 51

Label-based Extraction: .loc
To extract all rows or all columns, use a colon (:) 3349541
elections. loc [:, [ "Year" , "Candidate" , "Result" ]]
All rows for the columns with labels "Year", "Candidate", and "Result".
Ellipses (...) indicate more rows not shown.
elections. loc [[ 87 , 25 , 179 ], :]
All columns for the rows with labels 87, 25, 179.
Technical note: elections. loc [[ 87 , 25 , 179 ]] is the same as elections. loc [[ 87 , 25 , 179 ], :].
51
With one argument, .loc assumes the second argument is a colon (:).

## slide 52

Label-based Extraction: .loc
Each of the two arguments to .loc can be: 3349541
● A list.
● A slice (inclusive of the right hand side of the slice).
● A single value.
List Single value
elections. loc [[ 87 , 25 , 179 ], "Popular vote" ]
Wait, what? Why did everything get so ugly?
We've extracted a subset of the "Popular
vote" column as a Series.
elections. loc [ 0 , "Candidate" ]
We've extracted the single element with row
label 0 and column label "Candidate".
52

## slide 53

Extraction with .loc
3349541
Demo Slides
lec02.ipynb
53

## slide 54

H
o
w
to D
o
c n
h o
a
n t 3349541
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
.loc: Which of the following statements
correctly returns the value "blue fish"
from the "weird" DataFrame?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 55

Slido solution
Slido solution is in the lecture demo code! 3349541
55

## slide 56

Integer-based Extraction: .iloc
A different scenario: We want to extract data according to its numeric position. 3349541
● Example: Grab the 1st, 2nd, and 3rd columns of the DataFrame.
.iloc stands for integer location
df. iloc [row_integers, column_integers]
The .iloc accessor allows us to specify the integers of rows and columns we wish to extract.
● Python convention: The first position has integer index 0.
0 1 2 3 4 5 Column integers
0
1
Row
2
integers
3
4
56

## slide 57

Integer-based Extraction: .iloc
Each of the two arguments to .iloc can be: 3349541
● A list.
● A slice (exclusive of the right hand side of the slice, akin to range(a,b)).
● A single value.
57

## slide 58

Integer-based Extraction: .iloc
Each of the two arguments to .iloc can be: 3349541
● A list.
● A slice (exclusive of the right hand side of the slice, akin to range(a,b)).
● A single value.
elections. iloc [[ 1 , 2 , 3 ], [ 0 , 1 , 2 ]]
Select the columns
at positions 0, 1,
and 2.
Select the rows at
positions 1, 2, and 3.
58

## slide 59

Integer-based Extraction: .iloc
Each of the two arguments to .iloc can be: 3349541
● A list.
● A slice (exclusive of the right hand side of the slice, akin to range(a,b)).
● A single value.
elections. iloc [[ 1 , 2 , 3 ], 0 : 3 ]
0 1 2
Select all columns from
integer 0 to integer 2.
Select the rows Remember:
at positions 1, 2, Integer-based slicing is
and 3. right-end exclusive!
59

## slide 60

Integer-based Extraction: .iloc
Just like .loc , we can use a colon with .iloc to extract all rows or all columns. 3349541
elections. iloc [:, 0 : 3 ]
Grab all rows of columns at integer positions 0 to 2.
60

## slide 61

Integer-based Extraction: .iloc
Each of the two arguments to .iloc can be: 3349541
● A list.
● A slice (syntax is exclusive of the right hand side of the slice).
● A single value.
elections. iloc [[ 1 , 2 , 3 ], 1 ]
As before, the result for a single value
argument is a Series.
Extract row integers 1, 2, and 3 from the
column at position 1.
elections. iloc [ 0 , 1 ]
Extract the single element with row position
0 and column position 1.
61

## slide 62

Extraction with .iloc
3349541
Demo Slides
lec02.ipynb
62

## slide 63

H
o
w
to D
o
c n
h o
a
n t 3349541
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
.iloc: Which of the following statements
correctly returns the value "blue fish"
from the "weird" DataFrame?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 64

Slido solution
Slido solution is in the lecture demo code! 3349541
64

## slide 65

.loc vs .iloc
Remember: 3349541
● .loc performs label-based extraction
● .iloc performs integer-based extraction
When choosing between .loc and .iloc , you'll usually choose .loc .
● Safer: If the order of data gets shuffled in a public database, your code still works.
● Readable: Easier to understand what elections. loc [:, [ "Year" , "Candidate" ,
"Result" ]] means than elections. iloc [:, [ 0 , 1 , 4 ]]
.iloc is still useful.
● Example: DataFrame of movies sorted by box office earnings. Use .iloc to get the
median earnings (i.e., index into the middle).
65

## slide 66

… Just When It Was All Making Sense
3349541
i
l
o
c
c
o
l
[]
66

## slide 67

Context-dependent Extraction: [ ]
Selection operators: 3349541
● .loc selects items by label . First argument is rows, second argument is columns.
● .iloc selects items by integer . First argument is rows, second argument is columns.
● [] only takes one argument, which may be:
○ A slice of row numbers (right-hand exclusive).
○ A list of column labels.
○ A single column label.
That is, [] is context sensitive! But, it's the most popular.
67

## slide 68

Context-dependent Extraction: [ ]
[] only takes one argument, which may be: 3349541
● A slice of row integers (right-hand exclusive).
● A list of column labels.
● A single column label.
elections[ 3 : 7 ]
68

## slide 69

Context-dependent Extraction: [ ]
[] only takes one argument, which may be: 3349541
● A slice of row numbers (right-hand exclusive).
● A list of column labels.
● A single column label.
elections[[ "Year" , "Candidate" , "Result" ]]
Common typo: Forget inner brackets!
69

## slide 70

Context-dependent Extraction: [ ]
[] only takes one argument, which may be: 3349541
● A slice of row numbers (right-hand exclusive).
● A list of column labels.
● A single column label.
elections[ "Candidate" ]
Extract the "Candidate" column as a Series.
elections[["Candidate"]] returns a one-column DataFrame. 70

## slide 71

Context-dependent extraction
3349541
Demo Slides
lec02.ipynb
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
n t 3349541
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
Context-dependent extraction with [ ]:
Which of the following statements
correctly returns the value "blue fish"
from the "weird" DataFrame?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 73

Why Use []?
In short: [ ] can be much more concise than .loc or .iloc 3349541
● Example: Extracting the "Candidate" column. It is far simpler to write
elections[ "Candidate" ] than elections.loc[:, "Candidate" ]
In practice, [ ] is often used over .iloc and .loc in data science work. Typing time adds up!
73

## slide 74

3349541
LECTURE 2
Pandas, Part I
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
74
