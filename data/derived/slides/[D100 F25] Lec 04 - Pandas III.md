# [D100 F25] Lec 04 - Pandas III

- Source: `data/raw/data100/slides/[D100 F25] Lec 04 - Pandas III.pdf`
- SHA-256: `9EAA002299553394EF2F7456D1E5105E4DDFB5174B43D377AB00AB7D4C09647F`
- Pages: 62

## slide 1

2063584
Join at slido.com
#2063584
Click Present with Slido or install our Chrome extension to display joining
ⓘ
instructions for participants while presenting.
1

## slide 2

2063584
LECTURE 4
Pandas, Part III
Advanced Pandas (Sorting, Grouping, Aggregation, Pivot Tables, and Merging)
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content Credit: Acknowledgments
2

## slide 3

📣 Announcements
Lab 2A is due tomorrow 2063584
Homework 2A is due Thursday, September 11th.
Optional tutoring sign ups are live!
● You can enroll using the Sections Tool .
● You can add, drop, or change your tutoring slot up until Fri September 26th.
● After that, we’ll lock enrollments until after Midterm 1.
● Then, you’ll have a chance to reassess whether tutoring makes sense for you.
The actual tutoring sessions begin next week.
Remember to watch the recorded Mini-Lecture BEFORE discussion section!
3

## slide 4

2063584
• Grouping
• Pivot Tables
• Joining Tables
Today’s Roadmap
Lecture 4, Data 100 Fall 2025
4

## slide 5

2063584
• Grouping
• Pivot Tables
• Joining Tables
Grouping
Lecture 4, Data 100 Fall 2025
5

## slide 6

Why group?
Grouping allows us to perform complex+simultaneous operations and summarize trends. 2063584
Two steps:
1. Group rows with the same value in one or more columns .
○ For example, rows with the same year and month.
2. For each group of rows, aggregate the rows using an operation.
○ For example, sum up the total # of babies born in each year and month.
6

## slide 7

Visual Review of Data 8: Grouping and Collection
2063584

## slide 8

Split-Apply-Combine Paradigm
2063584
Step 1: Split Step 2: Apply Step 3: Combine
8

## slide 9

.groupby()
2063584
.groupby() splits a DataFrame (df) into "mini" DataFrames (subframes, or sf's)
● There is one sf for each group.
● The sf's are stored in a single DataFrameGroupBy object.
sf for 1910
sf for 2005
sf for 2015
9
By default, .groupby() sorts the group index.

## slide 10

.groupby() and .agg()
.agg() applies an aggregation operation to each subframe (sf), and combines the sf's. 2063584
apply +
split combine
Where did the non-numeric columns go? Explained on the next slide!
Note: We very rarely work directly with DataFrameGroupBy objects. .groupby() should always be followed by something else, like .agg() or .filter()
10

## slide 11

Putting It All Together
Syntax to compute the total # of babies born in each year: 2063584
babynames. groupby ( "Year" )[[ "Count" ]]. agg ( "sum" )
Only aggregate the Count column.
On the Data 100 Reference Sheet ! Ignore the other columns. 🙈
11
Why [["Count"]] and not ["Count"]? Both will work! ["Count"] returns a Series.

## slide 12

Aggregation Functions
What can go inside of . agg ( )? 2063584
● Any function that aggregates several values into one summary value.
● Common examples:
In-Built Python NumPy In-Built pandas
Functions Functions functions
. agg (sum) . agg (np.sum) . agg ( "sum" )
. agg (max) . agg (np.max) . agg ( "max" )
. agg (min) . agg (np.min) . agg ( "min" )
. agg (np.mean) . agg ( "mean" )
Some aggregation functions can be called directly, without using . agg ( ) !
babynames. groupby ( "Year" ). mean ()
↕
babynames. groupby ( "Year" ). agg ( "mean" )
12

## slide 13

Plotting Birth Counts
A plot of the babynames data summarized by year tells an interesting story. 2063584
babies_by_year = babynames. groupby ( "Year" )[[ "Count" ]]. agg ( "sum" )
import plotly.express as px
px. line (babies_by_year, y= "Count" )
13

## slide 14

Alternatives …
Different ways to create groups for each year: 2063584
babynames. groupby ( "Year" )[[ "Count" ]]. agg ( "sum" )
or
babynames. groupby ( "Year" )[[ "Count" ]]. sum ()
or
babynames. groupby ( "Year" ). sum ( numeric_only = True )
14

## slide 15

Concluding groupby.agg
A groupby operation involves some combination of splitting the object, applying a function, 2063584
and combining the results.
● So far, we've seen that df. groupby ( "Year" ). agg ( "sum" ):
○ Split df into sub-DataFrames based on Year .
○ Apply the sum function to each column of each sub-DataFrame.
○ Combine the results of sum into a single DataFrame, indexed by Year .
15

## slide 16

.groupby() mystery to ponder
2063584
col1 col2 col3
A 3 ak
B 1 tx
C 4 fl
A 1 hi A ?? ??
df =
B 5 mi df.groupby('col1').agg('max') = B ?? ??
C 9 ak C ?? ??
A 2 ca
C 5 sd
B 6 nc
16

## slide 17

2063584
What do you think will go in
the first row?
Click Present with Slido or install our Chrome extension to activate this poll
ⓘ
while presenting.

## slide 18

.groupby() question to ponder
If we don't specify the columns to aggregate, .agg() aggregates all ungrouped columns. 2063584
col1 col2 col3
A 3 ak
B 1 tx
C 4 fl
A 1 hi A ?? ??
df =
B 5 mi df.groupby('col1').agg('max') = B ?? ??
C 9 ak ↕ C ?? ??
A 2 ca
df.groupby('col1')[['col2','col3']].agg('max')
C 5 sd
B 6 nc
18

## slide 19

Visualizing the correct answer
2063584
groupby .agg('max')
A 3 ak
A 3 ak
A 1 hi
B 1 tx
A 2 ca
C 4 fl
A 1 hi B 1 tx A 3 hi
B 5 mi B 5 mi B 6 tx
C 9 ak B 6 nc C 9 sd
A 2 ca
C 4 fl
C 5 sd
C 9 ak
B 6 nc
C 5 sd
19

## slide 20

Case Study: Name "Popularity"
Goal: Find the baby name with sex="F" that has fallen in popularity the most in California. 2063584
How do we define "fallen in popularity?"
● Let’s create a yearly metric: "Ratio to Peak" (RTP). Note: You will create a metric in HW2B!
● RTP = (# babies w/ name in given year) / (Max # of babies w/ same name from any year)
Example for "Jennifer":
● In 1972, we hit peak Jennifer! 6,065 Jennifers were born.
● In 2022, there were only 114 Jennifers.
● RTP for 2022 is 114 / 6065 ≈ 0.02 → 2% of peak Jennifer
Jennifer Garner
Born in 1972
(In Texas, not CA)
20

## slide 21

Case Study: Name "Popularity"
Goal: Find the baby name with sex="F" that has fallen in popularity the most in California. 2063584
f_babynames = babynames[babynames[ "Sex" ]== "F" ]
jenn_counts_ser = f_babynames[f_babynames[ "Name" ]== "Jennifer" ][ "Count" ]
Number of Jennifers Born in California Per Year.
21

## slide 22

Calculating RTP
max_jenn = max (jenn_counts_ser) 2063584
6065
latest_jenn = jenn_counts_ser. iloc [ -1 ]
114
Remember: f_babynames is sorted ascending by year.
.iloc[-1] means “grab the last element of the Series”
rtp = latest_jenn / max_jenn
0.018796372629843364
def ratio_to_peak ( series ):
return series. iloc [ -1 ] / max (series)
ratio_to_peak(jenn_counts_ser)
0.018796372629843364
22

## slide 23

Calculating RTP Using .groupby()
. groupby () makes it easy to compute the RTP for all names at the same time! 2063584
def ratio_to_peak ( series ):
return series. iloc [ -1 ] / max (series)
rtp_table = f_babynames. groupby ( "Name" )[[ "Year" , "Count" ]]. agg (ratio_to_peak)
23

## slide 24

2063584
Are there any rows for which Year is not
1.0? Recall that `babynames` is sorted
ascending by year.
Click Present with Slido or install our Chrome extension to activate this poll
ⓘ
while presenting.

## slide 25

Slido solution
Slido solution is in the lecture demo code! 2063584
25

## slide 26

A Note on Nuisance Columns
Executing the .agg() call below may result in a TypeError or warning, depending on the 2063584
version of pandas. (How would you do mathematical division with a string, like "CA"?)
f_babynames. groupby ( "Name" ). agg (ratio_to_peak)
We should specify the numeric column to aggregate:
rtp_table = f_babynames. groupby ( "Name" )[[ "Count" ]]. agg (ratio_to_peak)
26

## slide 27

Renaming Columns After Grouping
By default, .groupby() does not rename aggregated columns 2063584
● For example, our column is still named "Count", even though it now represents the RTP.
For better readability, we can rename "Count" to "Count RTP":
rtp_table = f_babynames. groupby ( "Name" )[[ "Count" ]]. agg (ratio_to_peak)
rtp_table = rtp_table. rename (columns={ "Count" : "Count RTP" })
27

## slide 28

Some Data Science Payoff
By sorting rtp_table we can see the names whose popularity has decreased the most. 2063584
rtp_table. sort_values ( "Count RTP" )
px. line (f_babynames[f_babynames[ "Name" ]== "Debra" ],
x= "Year" , y= "Count" )
28

## slide 29

Some Data Science Payoff
We can get the list of the top 10 names and then plot popularity: 2063584
top10 = rtp_table. sort_values ( "Count RTP" ). head ( 10 ). index
px. line (f_babynames[f_babynames[ "Name" ]. isin (top10)],
x= "Year" , y= "Count" , color= "Name" )
29

## slide 30

2063584
Interlude
2-min stretch break!
30

## slide 31

Raw GroupBy Objects and Other Methods
The result of a groupby operation applied to a DataFrame is a DataFrameGroupBy object. 2063584
● It is not a DataFrame!
grouped_by_year = elections. groupby ( "Year" )
type (grouped_by_year)
pandas.core.groupby.generic.DataFrameGroupBy
Given a DataFrameGroupBy object, can use various functions to generate DataFrames (or
Series). agg is only one choice:
df. groupby (col). mean () df. groupby (col). head (n) df. groupby (col). filter ()
df. groupby (col). sum () df. groupby (col). tail (n)
df. groupby (col). min () df. groupby (col). size ()
df. groupby (col). max () df. groupby (col). count () 🤨What’s the difference?
See pandas.pydata.org/docs/reference/groupby.html for a list of DataFrameGroupBy methods. 31

## slide 32

.size()
2063584
groupby("year") .size()
1992 3 ak
1992 3 ak
1992 mi
NaN
1996 1 tx Series object with # of
rows in each group.
2000 4 fl
1996 1 hi 1996 1 tx 1992 2
1992 mi 1996 1 hi 1996 2
NaN
2000 9 2000 4
NaN
2000 4 fl
2000 2 ca
2000 9
NaN Similar to value_counts()
2000 6 sd
(though size() does not sort
2000 2 ca
by # of rows).
2000 6 sd
32

## slide 33

.count()
2063584
groupby("year") .count()
1992 3 ak
1992 3 ak
1992 mi
NaN
DataFrame with the
1996 1 tx
counts of non-missing
values in each column.
2000 4 fl
1996 1 hi 1996 1 tx 1992 1 2
1992 mi 1996 1 hi 1996 2 2
NaN
2000 9 2000 4 3
NaN
2000 4 fl
2000 2 ca
2000 9
NaN
2000 6 sd
2000 2 ca
2000 6 sd
33

## slide 34

.filter()
groupby 2063584
num .filter(f), where
A 3 f = lambda sf: sf["num"].sum() > 10
num
A 3
A 1
sf: sub-DataFrame
B 1 sf["num"].sum()
A 2
6
C 4
B 1
B 1
A 1
sf["num"].sum()
"Keep subframes
B 5
B 5 12
where the num
B 5
B 6 col has a sum
B 6
C 9
sf["num"].sum() greater than 10."
13 C 4
A 2 C 4
C 9
D 5 C 9
5
B 6
sf["num"].sum()
D 5
34
lambda sf: sf["num"].sum() > 10 is an anonymous function (i.e., not given a name, temporary, one-time use) that is applied to each subframe sf.

## slide 35

Filtering by Group
Another common use for groups is to filter data. 2063584
● groupby(___).filter(func)
● Filtering is done per group, not per row.
● filter applies func to each group's sub-DataFrame (sf):
○ If func returns True for a sf, then all rows belonging to the group are preserved .
○ If func returns False for a sf, then all rows belonging to that group are filtered out .
● func must return a single True or False for each sf.
Unlike .agg(), the column we grouped on does NOT become the index!
35

## slide 36

H
o
w
to D
o
c n
h o
a
n t 2063584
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
Which of the following returns all rows of
`babynames` with names that appeared
for the first time after 2010?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 37

Slido solution
Slido solution is in the lecture demo code! 2063584
37

## slide 38

Filtering Elections Dataset
Filtering to the years of elections where the max winning percentage is less than 45%. 2063584
elections. groupby ( "Year" ). filter ( lambda sf: sf[ "%" ]. max () < 45 )
38

## slide 39

groupby Puzzle
Puzzle: We want to know the best election by each party. 2063584
● Best election: The election with the highest % of votes.
● For example, Democrat’s best election was in 1964, with candidate Lyndon Johnson
winning 61.3% of votes.
39

## slide 40

Attempt #1
Why does the table seem to claim that Woodrow Wilson won the presidency in 2020? 2063584
elections. groupby ( "Party" ). max ()
…
40

## slide 41

Problem with Attempt #1
Why does the table seem to claim that Woodrow Wilson won the presidency in 2020? 2063584
elections. groupby ( "Party" ). max ()
Every column is aggregated
independently! Among
Democrats:
● Last year they ran: 2020.
● Alphabetically the latest
candidate name: Woodrow
Wilson.
● Highest % of vote: 61.3%.
…
41

## slide 42

Attempt #2
.sort_values("%",
.groupby("Party") Grab the first row of each sf
2063584
ascending = False)
.head(1)
Order is preserved in
sub-DataFrames!
DR 1824 57% Dem 1964 61% Dem 1964 61%
DR 1824 43% Dem 1936 60% Dem 1936 60%
…
Dem 1828 56% Rep 1972 60%
Nat 1828 44% Rep 1920 60%
Rep 1972 60% Dem 1964 61%
Dem 1832 54% Rep 1984 59%
Rep 1920 60% Rep 1972 60%
… …
Rep 1984 59% Green 2000 2.7%
…
…
Dem 2020 51% Cons 2004 0.1%
Green 2020 0.2%
Rep 2020 47% Pop 1992 0.1%
Green 2004 0.01%
Green 2020 0.2% Green 2004 0.01%
42

## slide 43

Attempt #2
1. Sort the DataFrame so that rows are in descending order of %. 2063584
2. Group by Party and take the first item of each sub-DataFrame.
elections_sorted_by_percent = elections. sort_values ( "%" , ascending= False )
elections_sorted_by_percent. groupby ( "Party" ). head (1)
elections_sorted_by_percent
43

## slide 44

groupby Puzzle - Alternate Approaches
2063584
Using a lambda function
elections_sorted_by_percent = elections. sort_values ( "%" , ascending= False )
elections_sorted_by_percent. groupby ( "Party" ). agg ( lambda x : x. iloc [ 0 ])
Using idxmax function
best_per_party = elections.loc[elections.groupby( "Party" )[ "%" ]. idxmax ()]
Using drop_duplicates function
best_per_party2 = elections.sort_values( "%" ). drop_duplicates ([ "Party" ], keep= "last" )
44

## slide 45

More on DataFrameGroupby Object
We can look into DataFrameGroupby objects in following ways: 2063584
grouped_by_party = elections. groupby ( "Party" )
grouped_by_party. groups
grouped_by_party. get_group ( "Socialist" )
45

## slide 46

2063584
• Grouping
• Pivot Tables
• Joining Tables
Pivot Tables
Lecture 4, Data 100 Fall 2025
46

## slide 47

Grouping by Multiple Columns
We want the total # of babies born of each sex in each year. One way is to group both 2063584
columns of interest:
babynames. groupby ([ "Year" , "Sex" ])[[ "Count" ]]. agg ( "sum" )
Note: Resulting DataFrame is
multi-indexed. That is, its index
has multiple dimensions.
…
47
Why [["Count"]] and not ["Count"]? Both will work! ["Count"] returns a Series.

## slide 48

Pivot Tables
Another approach is to create a pivot table. 2063584
babynames_pivot = babynames. pivot_table (
index = "Year" , # rows (turned into index)
columns = "Sex" , # column values
values = [ "Count" ], # field(s) to process in each group
aggfunc = "sum" , # group operation
)
babynames_pivot
…
Pivot tables are especially useful as a "final" result (e.g., a lookup table provided to the public). When plotting data, it's often easier to
use the output of .groupby(). See Tidy data paradigm (i.e., "one row per data point").
48

## slide 49

Pivot Table Mechanics
2063584
f = sum
R C A F 3
f
A F 5
A F 3
A F 2
B M 1
f
A M 1 A M 1
F M
C F 4
f
B F 5 B F 5 A 5 1
A M 1
group
B 5 7
B F 5 B M 1
...
f
B M 7
C 4 9
B M 6
C M 9
D 5
f NaN
A F 2
C F 4 C F 4
D F 5
f
C M 9 C M 9
B M 6
f
D F 5 D F 5
49

## slide 50

Pivot Tables with Multiple Values
We can include multiple values in our pivot tables. 2063584
babynames_pivot = babynames. pivot_table (
index = "Year" , # rows (turned into index)
columns = "Sex" , # column values
values = [ "Count" , "Name" ],
aggfunc = "max" , # group operation
)
babynames_pivot
…
50

## slide 51

2063584
• Grouping
• Pivot Tables
• Joining Tables
Joining Tables
Lecture 4, Data 100 Fall 2025
51

## slide 52

Joining Tables
Suppose want to know the popularity of presidential candidate's names in 2022. 2063584
● Example: Dwight Eisenhower's name Dwight is not popular today, with only 5 babies born
with this name in California in 2022.
To begin solving this problem, we’ll have to join datasets.
● This will be almost exactly like Table.join from data 8 ( Table.join - datascience 0.17.6
documentation )
52

## slide 53

Creating Table 1: Baby names in 2022
Let's set aside names in California from 2022 first: 2063584
babynames_2022 = babynames[babynames[ "Year" ] == 2022 ]
babynames_2022
53

## slide 54

Creating Table 2: Presidents with First Names
To join our table, we’ll also need to set aside the first names of each candidate. 2063584
elections[ "First Name" ] = elections[ "Candidate" ]. str .split(). str [ 0 ]
54
Don't worry about these .str methods for now!

## slide 55

Joining Our Tables: Two Options
merged = pd. merge (left = elections, right = babynames_2022,
2063584
left_on = "First Name" , right_on = "Name" )
merged = elections. merge (right = babynames_2022,
Alternative!
left_on = "First Name" , right_on = "Name" )
From here, use your new .groupby() tools! 55

## slide 56

2063584
• Custom sorts (from last lecture!)
Custom Sorts
Lecture 03, Data 100 Fall 2025
56

## slide 57

Sorting By Length
Suppose we want to sort entries based on the length of each name. 2063584
● Familiar approach:
○ Create a new column with the length of each name and then sort on it.
57

## slide 58

Approach 1: Create a New Column and Sort Based on the New Column
2063584
babynames[ "name_lengths" ] = babynames[ "Name" ]. str . len ()
babynames = babynames. sort_values (by= "name_lengths" , ascending= False )
babynames. head ( 5 )
58

## slide 59

Approach 2: Sorting Using the key Argument
2063584
babynames. sort_values ( "Name" , key= lambda x: x. str . len (), ascending= False )
Create a temporary column with the length of each name, sort on it, then drop it.
…
Recall that lambda x: x. str . len () is an anonymous function (i.e., not given a name, temporary, one-time use). This
anonymous function is applied to the sorting column(s). 59

## slide 60

Approach 3: Sorting Using the Series.map method
Using the Series. map method to sort by the number of occurrences of "dr" and "ea"s: 2063584
# Returns number of times 'dr' and 'ea' appear in `string`
def dr_ea_count (string):
return string. count ( 'dr' ) + string. count ( 'ea' )
# Apply dr_ea_count to each name in the "Name" column
babynames[ "dr_ea_count" ] = babynames[ "Name" ]. map (dr_ea_count)
babynames. sort_values (by= "dr_ea_count" , ascending= False )
…
60

## slide 61

2063584
Just Finished…
abcnews.go.com/Lifestyle/silly-baby-panda-falls-flat-face-public-debut/story?id=42481478 61

## slide 62

2063584
LECTURE 4
Pandas, Part III
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content Credit: Acknowledgments
62
