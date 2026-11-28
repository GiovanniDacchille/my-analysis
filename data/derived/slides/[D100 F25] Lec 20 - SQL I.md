# [D100 F25] Lec 20 - SQL I

- Source: `data/raw/data100/slides/[D100 F25] Lec 20 - SQL I.pdf`
- SHA-256: `DBC74DE0285F0F43A6EB0B9EC77F03885FF142D6714572E05C1A5CFE252140AB`
- Pages: 54

## slide 1

4071439
Join at slido.com
#4071439
Click Present with Slido or install our Chrome extension to display joining
ⓘ
instructions for participants while presenting.

## slide 2

4071439
Lots of demo code today! Take out your laptop.
LECTURE 20
SQL I
SQL and databases: alternatives to pandas and CSV files.
Data 100/Data 200, Fall 2025 @ UC Berkeley
➡➡➡ Jake Pastoria and Emrie Loh ⬅⬅⬅
Content credit: Acknowledgments
2

## slide 3

Announcements!
4071439
Midterm 2 Time Slot Assignments have been sent out via email
● If there is an issue with your assignment, you must reply to that email by tomorrow 11/7 at
11:59 pm (CC data100.support@berkeley.edu)
Midterm 2 Logistics post is released, be sure to read it over
Homework 6 is due tomorrow
No discussions next week (Tue 11/11, Wed 11/12) due to Veterans day!
● We will release a recording that goes over SQL content!
● Everyone will receive attendance credit
Limited tutoring availability → Sign up for extra help!
3

## slide 4

4071439
Stepping away from Python and pandas
• Recognize situations where we need
"bigger" tools for manipulating data
Goals for Today's
• Write our first database queries
Lecture
Lecture 20, Data 100 Fall 2025
4

## slide 5

4071439
• Why Databases?
• Basic Queries
• SQL in Practice
• Tables and Schema
Agenda
Lecture 20, Data 100 Fall 2025
5

## slide 6

4071439
• Why Databases?
• Basic Queries
• SQL in Practice
• Tables and Schema
Why Databases?
Lecture 20, Data 100 Fall 2025
6

## slide 7

So Far: CSV Files and pandas
So far in Data 100, we've worked with data stored in CSV files. 4071439
Berkeley_PD_-_Calls_for_Service.csv pd.read_csv
Good for moderately-sized data that is static (i.e., unchanging)
● No larger than ~10GB
● For example, a weekly "snapshot" of data
7

## slide 8

Brief Databases Overview
A database is an organized collection of data. 4071439
A Database Management System (DBMS) is a software system that stores , manages , and
facilitates access to one or more databases.
Common Large-Scale DBMS Systems used in Data Science:
● Google BigQuery
● Amazon Redshift
● Snowflake
● Databricks
● Microsoft SQL Server
● …
8

## slide 9

Common symbol
for a database Platters on a Disk Drive
Looks Like?

## slide 10

Looks Like?
"...We must immediately...attack accounting
problems under the philosophy of handling each
business transaction as it occurs, rather than
under the present condition of batching
1956: IBM MODEL 350 RAMAC
techniques...."
First Commercial Disk Drive
-- F. J. Wesley IBM Senior Manager
5MB @ 1 ton

## slide 11

Advantages of DBMS over Raw Files (e.g., CSV)
Data Storage: 4071439
● Reliable storage to survive system crashes and disk failures.
● Optimize to compute on data that does not fit in memory .
● Special data structures to improve performance (see CS (W)186 ).
Data Management:
● Configure how data is logically organized and who has access .
● Can enforce guarantees on the data (e.g., non-negative age of person).
○ Can be used to prevent data anomalies .
○ Ensures safe concurrent operations on data (multiple users reading and writing
simultaneously, e.g., ATM transactions).

## slide 12

Customers
Products
Interacting with a DBMS
Sales
Query
SELECT *
FROM sales DBMS
Server
WHERE price > 100.0
Python
Analysis
Response
Date Purchase ID Name Price
9/20/2012 1234 Sue $200.00
8/21/2012 3453 Joe $333.99

## slide 13

Customers
Products
Interacting with a DBMS
Sales
Web Servers
DBMS
Server
Web Applications
Python Analysis Often many
Visualization
systems connect
to a DBMS
concurrently (i.e.,
at the same time)

## slide 14

In the real world…
Data is typically stored in a Database Management System (DBMS): 4071439
Operational Data Data
Database Systems Warehouse "Lakehouse" Lake
Latest Data Snapshots in Time
Small and Organized Large and Organized Massive & Messy
Interact with data using Structured Query Language (SQL) SQL + Code
14

## slide 15

4071439
• Why Databases?
• Basic Queries
• SQL in Practice
• Tables and Schema
Basic Queries
Lecture 20, Data 100 Fall 2025
15

## slide 16

SQL Queries
SELECT <column list>
4071439
FROM <table>
[WHERE <predicate>]
[ORDER BY <column list>]
[LIMIT <number of rows>]
[OFFSET <number of rows>];
Marks the end of a
SQL query.
Goal of this
Summary
section
So Far
By the end of this
section, you will learn
all these keywords!
16

## slide 17

Returning tables with SELECT & FROM
This is our simplest SQL query, which returns the full table: 4071439
SELECT *
FROM Dragon;
table name
SELECT specifies the desired column(s). FROM specifies the database table(s).
Every query must include a SELECT clause (how else would we know what to return?) and a
FROM clause (how else would we know where to get the data?)
An asterisk (*) is shorthand for "all columns".
17

## slide 18

Returning tables with SELECT & FROM
This is our simplest SQL query, which returns the full table: 4071439
SELECT *
FROM Dragon;
table name
We can also SELECT only a subset of the columns :
column expression list
Columns selected in
SELECT cute, year specified order
FROM Dragon;
18

## slide 19

Aliasing with AS
To rename a SELECTed column, use the AS keyword 4071439
SELECT cute AS cuteness,
year AS birth Dragon
FROM Dragon;
An alias is a name given to a
column or table by a programmer.
Here, cuteness is an alias of the
original cute column (and birth is
an alias of year)
19

## slide 20

SQL Style: Newline Separators
The following two queries both retrieve the same table: 4071439
SELECT cute AS cuteness,
year AS birth Dragon
FROM Dragon;
SELECT cute AS
(more readable)
cuteness, year AS
birth FROM Dragon;
(yuck)
Use newlines and whitespace
wisely in your SQL queries.
It will simplify debugging!
20

## slide 21

Uniqueness with DISTINCT
To return only unique values, combine SELECT with the DISTINCT keyword 4071439
SELECT DISTINCT year
FROM Dragon;
Notice that 2010 and 2011 only
appear once each in the output.
Dragon
21

## slide 22

WHERE: Select a rows based on conditions
To select only some rows of a table, we can use the WHERE keyword. 4071439
❌
❌
SELECT name, year
FROM Dragon
❌
WHERE cute > 0 ; Dragon
condition
22

## slide 23

WHERE: Select a rows based on conditions
Comparators OR, AND, and NOT let us form 4071439
more complex conditions.
Dragon
SELECT name, year
FROM Dragon
WHERE cute > 0 OR year > 2013 ;
condition
Check if values are contained IN a specified list
SELECT name, year
FROM Dragon
WHERE name IN ('hiccup', 'puff') ;
23

## slide 24

Strings and SQL
Strings in SQL should use single quotes: 4071439
● 'Hello World' is a String
● "Hello World" is a column (with a name that contains a space!)
Double quoted strings refer to columns:
● SELECT "birth weight" FROM patient WHERE "first name" = 'Emrie'
24

## slide 25

WHERE with NULL Values
NULL (the SQL equivalent of NaN) is stored in a 4071439
special format. We can't use the "standard"
operators =, >, and < with NULL.
Dragon
Instead, check if something IS or IS NOT NULL
SELECT name, cute
FROM Dragon
WHERE cute IS NOT NULL ;
Always work with NULLs using the IS operator. NULL
does not work with standard comparisons.
In fact, NULL = NULL actually returns False!
25

## slide 26

Quick Check: WHERE
Which table does this query produce?
4071439
SELECT name, year
FROM Dragon
WHERE year = 2011 AND Dragon
cute IS NOT NULL;
A. B. C.
🤔
26

## slide 27

H
o
w
to D
o
c n
h o
a
n t 4071439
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
Which of the following
tables does this query
produce?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 28

Quick Check: WHERE
Which table is produced by this query?
4071439
SELECT name, year
FROM Dragon
WHERE year = 2011 AND Dragon
cute IS NOT NULL;
A. B. C.
✅
28

## slide 29

ORDER BY: Sort rows
Specify which column(s) we should order the data by 4071439
SELECT *
Dragon
FROM Dragon
ORDER BY cute DESC ;
column
(by default, SQL orders by
ascending order: ASC )
29

## slide 30

ORDER BY: Sort rows
Specify which column(s) we should order the data by 4071439
SELECT *
Dragon
FROM Dragon
ORDER BY year, cute DESC ;
Can also order by multiple
columns (for tiebreaks)
Sorts year in ascending order and cute in
descending order. If you want year to be
descending, you need to specify year
DESC, cute DESC;
30

## slide 31

OFFSET and LIMIT?
4071439
1. SELECT * A.
FROM Dragon
LIMIT 2 ; Dragon
Matching: Which query
2. SELECT * B. matches each table?
FROM Dragon
What do you think the
LIMIT 2 LIMIT and OFFSET
OFFSET 1; keywords do?
🤔
31

## slide 32

4071439
Matching: Which query
matches each table?
Click Present with Slido or install our Chrome extension to activate this poll
ⓘ
while presenting.

## slide 33

OFFSET and LIMIT
The LIMIT keyword lets you retrieve N rows (like df.head(n)). 4071439
SELECT *
FROM Dragon
LIMIT 2 ; Dragon
The OFFSET keyword tells SQL to skip the first N rows of the output, then apply LIMIT.
SELECT *
FROM Dragon
LIMIT 2
OFFSET 1;
⚠ Unless you use ORDER
BY, there is no guaranteed
order of rows in the table!
33

## slide 34

New keywords
SELECT <column list>
4071439
FROM <table>
[WHERE <predicate>]
[ORDER BY <column list>]
[LIMIT <number of rows>]
[OFFSET <number of rows>] ;
● All queries must include SELECT and FROM. The remaining
Summary
keywords are optional.
● By convention, use all caps for keywords in SQL statements.
So Far
● Use newlines to make code more readable.
34

## slide 35

Sampling
We can use RANDOM or SAMPLE to get a sample of the dataset. 4071439
"Seed" for reproducibility
More efficiently draw two rows randomly from the table.
Randomly shuffle the entire
table and return two rows.
Reservoir sampling is a family of efficient sampling algorithms. 35

## slide 36

4071439
Interlude
36

## slide 37

4071439
• Why Databases?
• Basic Queries
• SQL in Practice
• Tables and Schema
SQL in Practice
Lecture 20, Data 100 Fall 2025
37

## slide 38

SQL - Structured Query Language
SQL is a special purpose programming language, distinct from Python. 4071439
○ Dominant language for working with data (i.e., you must know it!)
○ All inputs and outputs are tables
○ Introduced in the 1970s
In Data 100, we will connect to SQL databases with DuckDB and SQLite.
● Every SQL system is a bit different (MySQL, PostgreSQL, …). Core functionality is shared!
But how can we use these
SQL systems in Python?
38

## slide 39

Some Database Systems we will use in Data100
4071439
Library for manipulating a database file or in-memory DB using a simplified version of SQL.
● Often used to store data for small apps on mobile devices (e.g., standard on Android)
● Optimized for speed of simple data tasks (e.g., lookup, add record etc…)
Library for manipulating a database file, collection of table-formatted files (e.g., CSV), or
in-memory pandas dataframes using a more complete version of SQL
● Increasingly popular for data analysis tasks on large datasets.
● Optimized for speed of advanced data analysis tasks.
39

## slide 40

Step 1: Load the SQL Module
Our first step is to load the SQL module. We do so 4071439
using the ipython line magic command:
40

## slide 41

Step 2: Connect to a Database
Our first step is to load the SQL module. We do so 4071439
using the ipython line magic command:
The second step is to connect to a database.
We use %sql to tell Jupyter that this line
represents SQL code, not Python code.
41

## slide 42

(A note about DBMS Technologies used in Data100)
Our first step is to load the SQL module. We do so 4071439
using the ipython line magic command:
The second step is to connect to a database.
We use %sql to tell Jupyter that this line
represents SQL code, not Python code.
In Data 100, our database is stored in a local file.
In practice, you'd probably connect
to a remote server.
42

## slide 43

3. Run SQL Statements
Now that we're connected, let's make some queries! 4071439
For example, we might show all the data in the Dragon table.
returns
Thanks to Pandas magic, the returned data is displayed in a
format similar to a Pandas dataframe (but, without an index).
43

## slide 44

Quick SQL Overview
4071439
DuckDB
…
database
Dragon
Dish
results
SQL query
SELECT *
FROM Dish;
Demo
lec20.ipynb
44

## slide 45

4071439
• Why Databases?
• Basic Queries
• SQL in Practice
• Tables and Schema
Tables and
Schema
Lecture 20, Data 100 Fall 2025
45

## slide 46

SQL Terminology
Column or Attribute or Field
4071439
Type name Legs year Weight cute
TEXT, TEXT , PK PK INT, INT , >=0 >=2000 INT, INT >=0
Row or Corgi hiccup 4 2010 10 10
Record or
T-Rex drogon 2 2011 12000 -100
Tuple
Penguin dragon 2 2 2019 10 0
Dragon
Relation (table) name
SQL tables are also called relations.
Every column has three properties: ColName , Type , and zero or more Constraints .
(Contrast with pandas: Series have names and types, but no constraints.)
46

## slide 47

Table Schema
A schema describes the logical structure of a table. Whenever a new table is created, the 4071439
creator must declare its schema.
For each column, specify the: CREATE TABLE Dragon (
● Column name name TEXT PRIMARY KEY,
● Data type year INTEGER CHECK (year >= 2000) ,
● Constraint(s) on values cute INTEGER
)
47

## slide 48

Example Types
Some examples of SQL types : 4071439
● INT: Integers.
● FLOAT: Floating point numbers.
● VARCHAR: Strings of text (also called TEXT).
● BLOB: Arbitrary data, e.g., songs, video files, etc.
● DATETIME: A date and time.
Note: Different implementations of SQL support different types.
● DuckDB: duckdb.org/docs/sql/data_types/overview.html
● SQLite: sqlite.org/datatype3.html
● MySQL: dev.mysql.com/doc/refman/8.0/en/data-types.html
48

## slide 49

Example Constraints
Some examples of constraints : 4071439
● CHECK: Data must obey the given check constraint.
● PRIMARY KEY: Specifies that this key is used to uniquely identify rows in the table.
● NOT NULL: Null data cannot be inserted for this column.
● DEFAULT: Provides a default value to use if user does not specify on insertion.
What is this
primary key
constraint?
49

## slide 50

Primary Keys
A primary key is a column or set of columns that uniquely identifies each record in the table. 4071439
● In the Dragon table, the name of each Dragon is the primary key.
● In other words, no two dragons can have the same name!
name year cute
TEXT , PK INT , >=2000 INT
hiccup 2010 10
drogon 2011 -100
dragon 2 2019 0
Why specify primary keys?
More next time when we
discuss JOINs…
50

## slide 51

Foreign Keys
A foreign key is a column or set of columns that references a primary key in another table. 4071439
● A foreign key constraint ensures that a primary key exists in the referenced table.
CREATE TABLE student ( CREATE TABLE assignment (
student_id INTEGER PRIMARY KEY, assignment_id INTEGER PRIMARY KEY,
name VARCHAR, description VARCHAR
email VARCHAR );
);
CREATE TABLE grade (
student_id INTEGER,
assignment_id INTEGER,
score REAL,
FOREIGN KEY (student_id) REFERENCES student(student_id),
FOREIGN KEY (assignment_id) REFERENCES assignment(assignment_id)
);
51

## slide 52

H
o
w
to D
o
c n
h o
a
n t 4071439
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
Which of the following
statements are true?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 53

SQL Slido
Which of the following statements are true? 4071439
✅ A foreign key must reference a primary key in another table
✅ A table can have multiple foreign keys
✅ Multiple records in a table can share a foreign key
❌ Multiple records in a table can share a primary key
❌ Primary keys can contain NULL values
53

## slide 54

4071439
LECTURE 20
SQL I
Data 100/Data 200, Fall 2025 @ UC Berkeley
Jake Pastoria and Emrie Loh
Content credit: Acknowledgments
54
