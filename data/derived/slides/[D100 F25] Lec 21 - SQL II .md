# [D100 F25] Lec 21 - SQL II 

- Source: `data/raw/data100/slides/[D100 F25] Lec 21 - SQL II .pdf`
- SHA-256: `9EB4AE235CF2467E9589608F8D70A50B0A18FFA48EE354105E7EC6702B28C52C`
- Pages: 53

## slide 1

3347702
Join at slido.com
#3347702
Click Present with Slido or install our Chrome extension to display joining
ⓘ
instructions for participants while presenting.

## slide 2

3347702
Lots of demo code today! Take out your laptop.
LECTURE 21
SQL II: The Sequel
Expanding our SQL syntax.
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
2

## slide 3

Announcements!
3347702
Lab 10 due tomorrow
HW 7 due Monday
Midterm 2 Review Session: 3-5pm tomorrow in VLSB 2060
Midterm 2 is one week from today.
● OLS+GD+Probability material is a lot more math-heavy than Midterm 1 material.
● For this reason, many students will find Midterm 2 harder than Midterm 1.
● Study hard! Don't be complacent.
3

## slide 4

Clarification: Primary keys and foreign keys
A primary key constraint tells SQL that the values in a column must uniquely identify rows. 3347702
A foreign key constraint tells SQL that all values in a column of a child table must exist in a
primary key column of a parent table. No orphan records!
name spotted
name born cute TEXT , Foreign Key DATE
TEXT , Primary Key INT , >=2000 INT
hiccup 2011-01-01
hiccup 2010 10
drogon 2012-12-28
drogon 2011 -100 Duplicates
dragon 2 2020-09-01
OK here!
dragon 2 2019 0
drogon 2017-12-12
charizard
4
Not allowed!

## slide 5

3347702
Continue our tour of SQL
• Grouping
• Filtering Groups
• Perform EDA in SQL
• Join Tables Together
• IMDB Demo
Agenda
Lecture 21, Data 100 Fall 2025
5

## slide 6

3347702
• Grouping
• Filtering Groups
• Perform EDA in SQL
• Join Tables Together
• IMDB Demo
Grouping
Lecture 21, Data 100 Fall 2025
6

## slide 7

The Dish Table
We’re ready for a more complicated table. 3347702
SELECT *
FROM Dish;
7

## slide 8

The Dish Table
We’re ready for a more complicated table. 3347702
SELECT *
FROM Dish;
Notice the repeated dish types . What are
the trends across each type?
8

## slide 9

GROUP BY
GROUP BY is similar to pandas groupby(). 3347702
By itself, GROUP BY provides unique values.
SELECT type
FROM Dish
GROUP BY type ;
9

## slide 10

Aggregating Across Groups
Like pandas, SQL has aggregate functions : MAX, SUM, AVG, FIRST, etc. 3347702
For more aggregations, see: duckdb.org/docs/sql/aggregates.html
SELECT type, SUM(cost)
FROM Dish
GROUP BY type;
10

## slide 11

Declarative Programming
Wait, something’s weird…
3347702
SELECT type, SUM(cost)
We told SQL to SUM in our SELECT statement…
FROM Dish
GROUP BY type;
…but didn’t specify the groups until GROUP BY
This is okay!
Unlike Python, SQL is a declarative programming language.
Declarative programming is a non-imperative style of programming in which programs describe
their desired results without explicitly listing commands or steps that must be performed.
Wikipedia
Regex is a declarative programming language, too! 11

## slide 12

Declarative Programming
Declarative programming is a non-imperative style of programming in which programs describe their 3347702
desired results without explicitly listing commands or steps that must be performed.
Wikipedia
What this means to us:
● We “declare” our desired end result
● SQL handles the rest! We do not specify the steps to create the result
We just need to follow the SQL order of operations .
SELECT → FROM → WHERE → GROUP BY → HAVING → ORDER BY → LIMIT
Everything else is optimized behind the scenes.
12

## slide 13

Using Multiple Aggregation Functions
3347702
SELECT type,
SUM(cost),
MIN(cost),
MAX(name)
FROM Dish
GROUP BY type;
Dish
13

## slide 14

The COUNT Aggregation
COUNT is used to count the number of rows in each group. 3347702
SELECT year, COUNT(cute)
FROM Dragon
GROUP BY year;
COUNT(*) returns
Similar to pandas groupby().count()
the number of rows
in each group,
including rows with
SELECT year, COUNT(*)
NULLs.
FROM Dragon
GROUP BY year;
Similar to pandas groupby().size()
14

## slide 15

New keywords
SELECT <column expression list>
3347702
FROM <table>
[WHERE <predicate>]
[GROUP BY <column list>]
[ORDER BY <column list>]
[LIMIT <number of rows>]
[OFFSET <number of rows>];
● By convention, use ALL CAPS for keywords.
Summary
● Use newlines to make SQL code more readable.
● AS keyword: Rename columns during selection process.
So Far
● Column expressions may include aggregation functions
(MAX, MIN, etc.)
15

## slide 16

3347702
• Grouping
• Filtering Groups
• Perform EDA in SQL
• Join Tables Together
• IMDB Demo
Filtering Groups
Lecture 21, Data 100 Fall 2025
16

## slide 17

Filtering Groups With HAVING
What if we only want to keep groups that obey a certain condition? 3347702
HAVING filters groups with some condition applied across all rows in each group.
How to interpret: “keep only the groups HAVING some condition”
SELECT columns
FROM table
GROUP BY grouping_column
HAVING condition_applied_across_group ;
Same as filter in groupby(“type”) .filter(lambda f: condition)
17

## slide 18

Animation: WHERE vs. HAVING
3347702
To filter:
● Rows, use WHERE.
● Groups, use HAVING.
WHERE precedes HAVING.
SELECT *
FROM Dish
WHERE cost > 4 Dish
GROUP BY type
HAVING MAX(cost) < 10;
18

## slide 19

Animation: WHERE vs. HAVING
3347702
To filter:
● Rows, use WHERE.
● Groups, use HAVING.
WHERE precedes HAVING.
❌
❌
SELECT * ❌
FROM Dish
WHERE cost > 4 Dish
GROUP BY type
HAVING MAX(cost) < 10;
19

## slide 20

Animation: WHERE vs. HAVING
3347702
To filter:
● Rows, use WHERE.
● Groups, use HAVING.
WHERE precedes HAVING.
❌
❌
SELECT * ❌
FROM Dish
WHERE cost > 4 Dish
GROUP BY type
HAVING MAX(cost) < 10;
20

## slide 21

Animation: WHERE vs. HAVING
3347702
To filter:
● Rows, use WHERE.
● Groups, use HAVING.
WHERE precedes HAVING.
❌
❌
SELECT * ❌
FROM Dish
WHERE cost > 4 Dish
GROUP BY type
HAVING MAX(cost) < 10;
21

## slide 22

Quick Check: WHERE vs. HAVING
How many rows will be returned from the following query?
3347702
SELECT year, MAX(cute)
FROM Dragon
WHERE name in ( 'hiccup' , 'drogon' , 'puff' )
GROUP BY year
HAVING MIN(cute) >= 0;
Dragon
🤔
22

## slide 23

3347702
How many rows will be
returned from the following
query?
Click Present with Slido or install our Chrome extension to activate this poll
ⓘ
while presenting.

## slide 24

Quick Check: WHERE vs. HAVING
How many rows will be returned from the following query?
3347702
SELECT year, MAX(cute)
FROM Dragon
WHERE name in ( 'hiccup' , 'drogon' , 'puff' )
❌
GROUP BY year
HAVING MIN(cute) >= 0; ❌
❌
Dragon
24

## slide 25

New keywords
SELECT <column expression list>
3347702
FROM <table>
[WHERE <predicate>]
[GROUP BY <column list>]
[ HAVING <predicate>]
[ORDER BY <column list>]
[LIMIT <number of rows>]
[OFFSET <number of rows>];
● By convention, use ALL CAPS for keywords in SQL statements.
Summary
● Use newlines to make SQL code more readable.
● AS keyword: Rename columns during selection process.
So Far
● WHERE: rows; HAVING: groups. WHERE precedes HAVING.
25

## slide 26

3347702
• Grouping
• Filtering Groups
• Perform EDA in SQL
• Join Tables Together
Perform EDA in
• IMDB Demo
SQL
Lecture 21, Data 100 Fall 2025
26

## slide 27

The IMDB Dataset
IMDB = “Internet Movie Database” 3347702
Contains information about movies and actors. For example, the Title table:
27

## slide 28

Working with Text: LIKE
We can perform simple text comparisons in SQL using the LIKE keyword 3347702
How to interpret: “look for entries that are LIKE the provided example string”
SELECT titleType, primaryTitle
FROM Title
WHERE primaryTitle LIKE '%Star Wars%' ;
DuckDB and most real DBMSs
also support: Two “wildcard” characters:
SIMILAR TO '.*Star Wars.*' ● % means “look for any character, any
(regex) number of times”
● _ means “look for exactly 1 character”
28

## slide 29

Converting Data Types: CAST
To convert a column to a different data type, use the CAST keyword as part of the SELECT 3347702
statement. Returns a column of the new data type, which we then SELECT for our output.
SELECT primaryTitle, CAST(runtimeMinutes AS INT)
FROM Title;
Creates a copy of the column
with all values of converted to
the new data type. We then
SELECT this column to
include it in the output.
Similar to .astype in pandas
29

## slide 30

Applying Conditions: CASE
We create conditional statements (like a Python if) using CASE 3347702
CASE WHEN <condition> THEN <value>
WHEN <other condition> THEN <other value>
…
ELSE <yet another value>
END
Conceptually, very similar to CAST – the CASE statement creates a new column, which we then
SELECT to appear in the output.
30

## slide 31

Applying Conditions: CASE
We create conditional statements (like a Python if) using CASE 3347702
SELECT titleType, startYear,
CASE WHEN startYear < 1950 THEN 'old'
All of this occurs
WHEN startYear < 2000 THEN 'mid-aged'
within the SELECT
ELSE 'new' statement
END AS movie_age
FROM Title;
31

## slide 32

3347702
Interlude
32

## slide 33

3347702
• Grouping
• Filtering Groups
• Perform EDA in SQL
• Join Tables Together
Join Tables
• IMDB Demo
Together
Lecture 21, Data 100 Fall 2025
33

## slide 34

Multidimensional Data
To minimize redundant storage, DBs store data across fact and dimension tables. 3347702
Fact table: Central table w/ info to link its
entries to other dimension tables. Few
columns, many records.
Dimension table: More detailed
information about each type of fact.
More columns and fewer records.
. . . . . . . . .
Granularity: Every possible
drink+topping combinations
across all stores. Lots of rows!
34

## slide 35

Multidimensional Data
A structure that uses fact and dimension tables is called a star schema. No need to store 3347702
lots of duplicated data in one giant table!
35

## slide 36

Cats
3347702
Persian Ragdoll Bengal
Helios* 36

## slide 37

Inner Join
Inner join: Combine every row from the first table with its matching entry in the second table. 3347702
If a row does not have a match, it is omitted.
37

## slide 38

Inner Join
Inner join: Combine every row from the first table with its matching entry in the second table. 3347702
If a row does not have a match, it is omitted.
This is the default behavior of pd.merge
38

## slide 39

JOIN Syntax
Specify joins between tables as part of the FROM statement 3347702
Desired type of join
SELECT *
FROM table1 INNER JOIN table2
ON table1.key = table2.key
What columns to use to
determine matching entries
39

## slide 40

Cross Join
Cross join: Every combination of possible rows. Also called a cartesian product. 3347702
40

## slide 41

Cross Join
Cross join: Every combination of possible rows. Also called a cartesian product. 3347702
Notice that there is no need to specify a matching key
(i.e., the columns to use for merging)
41

## slide 42

Inner Join: Cross Join With Filtering
Conceptually, you can imagine an inner join as a cross join filtered to include only matching rows. 3347702
SELECT *
Equivalent
FROM s CROSS JOIN t
WHERE s.id = t.id;
SELECT *
FROM s INNER JOIN t
ON s.id = t.id;
42

## slide 43

Left Outer Join
In a left outer join (or just left join), keep all rows from the left table and only matching rows 3347702
from the right table. Fill NULL for any missing values.
SELECT *
FROM s LEFT JOIN t
ON s.id = t.id;
Fill values without matching
entries in the right table
with NULL
The “left table” is whichever table is
referenced first in the JOIN statement.
43

## slide 44

Right Outer Join
In a right outer join (or just right join), keep all rows from the right table and only matching 3347702
rows from the left table. Fill NULL for any missing values.
SELECT *
FROM s RIGHT JOIN t
ON s.id = t.id;
The “right table” is whichever table is
referenced second in the JOIN statement.
44

## slide 45

Full Outer Join
In a full outer join, keep all rows from both the left and right tables. Pair any matching rows, 3347702
then fill missing values with NULL. Conceptually similar to performing both left and right joins.
SELECT *
FROM s FULL JOIN t
ON s.id = t.id;
45

## slide 46

H
o
w
to D
o
c n
h o
a
n t 3347702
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
Which of the following returns the same
information as the SQL query at the top?
Note: Column order does not matter.
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 47

Equivalent Joins Slido
3347702
SELECT *
FROM s LEFT JOIN t
ON s.id = t.id;
SELECT *
A FROM s LEFT JOIN t ✅ Equality order does not matter.
ON t.id = s.id;
SELECT *
B ✅ A right join is just a left join with the table order reversed.
FROM t RIGHT JOIN s
ON s.id = t.id; t.id and breed will now be the first two columns.
SELECT *
C FROM s FULL JOIN t
✅
ON s.id = t.id
WHERE s.id IS NOT NULL;
47

## slide 48

Aliasing in Joins
When working with long table names, we often create aliases. 3347702
SELECT primaryTitle, averageRating
FROM Title AS T INNER JOIN Rating AS R
ON T.tconst = R.tconst ;
We can then reference columns using
the aliased table names
48

## slide 49

Aliasing in Joins
When working with long table names, we often create aliases. 3347702
SELECT primaryTitle, averageRating
FROM Title AS T INNER JOIN Rating AS R
ON T.tconst = R.tconst;
The AS is actually optional! We usually include it for
clarity.
SELECT primaryTitle, averageRating
FROM Title T INNER JOIN Rating R
ON T.tconst = R.tconst;
49

## slide 50

Common Table Expression (CTE)
Common table expressions (CTEs) allow you to compose multiple queries. 3347702
WITH
WITH
good_action_movies AS (
table_name1 AS ( SELECT *
FROM Title T JOIN Rating R ON T.tconst = R.tconst
SELECT ...
WHERE genres LIKE '%Action%' AND averageRating > 7 AND numVotes > 5000
),
),
table_name2 AS ( prolific_actors AS (
SELECT N.nconst, primaryName, COUNT(*) as numRoles
SELECT ...
FROM Name N JOIN Principal P ON N.nconst = P.nconst
) WHERE category = 'actor'
SELECT ... GROUP BY N.nconst, primaryName
)
FROM
SELECT primaryTitle, primaryName, numRoles, ROUND(averageRating) AS rating
table_name1, FROM good_action_movies m, prolific_actors a, principal p
WHERE p.tconst = m.tconst AND p.nconst = a.nconst
table_name2, ...
ORDER BY rating DESC, numRoles DESC
LIMIT 10
50

## slide 51

3347702
• Grouping
• Filtering Groups
• Perform EDA in SQL
• Join Tables Together
• IMDB Demo
IMDB Demo
Lecture 21, Data 100 Fall 2025
51

## slide 52

Typical Database Workflow
3347702
1. Query large amounts of data using SQL.
Coarse filtering and cleaning.
2. Use pandas to perform more detailed
analysis (visualization, modeling, etc.)
Demo Slides
52

## slide 53

3347702
LECTURE 21
SQL II
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
53
