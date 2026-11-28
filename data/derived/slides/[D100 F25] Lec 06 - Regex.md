# [D100 F25] Lec 06 - Regex

- Source: `data/raw/data100/slides/[D100 F25] Lec 06 - Regex.pdf`
- SHA-256: `5A7C22A149E0BA6D135A6FF4A4E3EF132876C3815D005A54B52FB2D94535CDA5`
- Pages: 58

## slide 1

2419495
Join at slido.com
#2419495
Click Present with Slido or install our Chrome extension to display joining
ⓘ
instructions for participants while presenting.

## slide 2

⚠ Reminder to start the Zoom recording!
2419495
LECTURE 6
Regex
Using string methods and regular expressions (regex) to work with textual data
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
2

## slide 3

📣 Announcements
Lab 2B due tomorrow 2419495
Homework 2B due Thursday, September 18th
Small-Group Tutoring Sign Ups will remain open until September 26th @ 11:59 PM
● Want 1-on-1 or 1-on-2 help? Availability: Mon 7-8p, Wed 5-6p, Thu 5-6p, Thu 6-7p
Watch the recorded Mini-Lecture before discussion section!
Reminder: Josh has office hours in Evans 421 after every lecture. No prep required!!
● Good opportunity to talk about the open-ended Q in HW2B 🙂
Your future job will not take place via recordings at 1.5x speed. Attend lecture in person to
practice digesting information in real time, even if it's not your preferred way to learn.
3

## slide 4

This Week
2419495
?
Question & Data
Problem Acquisition
Formulation
Prediction and Exploratory
Inference Data Analysis
Reports, Decisions,
and Solutions
(Last Lecture) (Today) (Next)
Data Wrangling Working with Text Data Visualization
Intro to EDA Regular Expressions Code for plotting data
4

## slide 5

2419495
Common EDA task: clean text!
• Operate on text data using pandas
str methods
• Apply regex to identify patterns in
Goals for this
strings
Lecture
Lecture 6, Data 100 Fall 2025
5

## slide 6

2419495
• Standard Text Manipulation Tasks
• pandas str methods
• Why regex?
• Regex basics
Why Work With
• Regex functions
Text?
Lecture 6, Data 100 Fall 2025
6

## slide 7

Why Work With Text? Two Common Goals
1. Canonicalization : Convert data into a 2419495
standard form.
Ex Join tables with mismatched labels
7

## slide 8

Regex Pipeline for Canonicalizing High School Names
2419495
Two datasets needed to be merged
based on HS name and location.
Problem: HS names not canonicalized.
For example: "The Bear Preparatory
High School" and "Bear Prep"
Solution: Canonicalize with regex! →
Research Paper: Tomkins et al. (2023) 8

## slide 9

Why Work With Text? Two Common Goals
1. Canonicalization: Convert data into a 2. Extract information. 2419495
standard form.
Ex Join tables with mismatched labels Ex Extract dates and times from log files
169.237.46.168 - -
[26/Jan/2014:10:47:58 -0800] "GET
/stat141/Winter04/ HTTP/1.1" 200 2585
"http://anson.ucdavis.edu/courses/"
join?
day, month, year = "26" , "Jan" , "2014"
hour, minute, seconds = "10" , "47" , "58"
9

## slide 10

Project with a Federal District Court
Motivating question: Can we make pretrial detention decisions more equitably? 2419495
Defendant
released
Criminal trial [ Guilty / Not guilty ]
Arrest Arraignment
or plea bargain
Defendant
detained
10

## slide 11

Defendant Info in PDF Bail Reports
2419495
11

## slide 12

Defendant Info in PDF Bail Reports
2419495
XXX County records provided by XXX reflect that the defendant has 14 Failures to Appear and two prior
probation revocations in XXX County.
12

## slide 13

Identify and Extract Data Using Patterns in Text
2419495
XXX, XXX
03/22/2008
DUI Alcohol/Drugs 04/22/2009:
XXX County, XXX
Subsequent Count of
1. No Arrest
Drive: License Suspended/Etc:
2. Possess Methaqualone
Specific Violation –
03/15/2010: Convicted of Count 2
Dismissed/Furtherance of
(Felony); Sentence: 5 Years
Justice/Plea to Other Charge
Probation
Convicted (Misdemeanor);
03/12/2010: "Conviction
Sentence: 3 Years Probation, 15
Certified
Days Jail
by XXX, Court Clerk, XXX County"
...
03/26/2013: Sentence Modified: 5
XXX County records provided by
Years Probation, 28 Days Jail
XXX reflect that the defendant
08/23/2008
has 14 Failures to Appear
...
and two prior probation
revocations in XXX County.
...
13
For a more detailed description, see footnote 12 in onlinelibrary.wiley.com/doi/abs/10.1111/jels.12343

## slide 14

2419495
• Why work with text?
• pandas str methods
• Why regex?
• Regex basics
pandas str • Regex functions
Methods
Lecture 6, Data 100 Fall 2025
14

## slide 15

From String to str
In "base" Python, we have various string operations to work with text data. 2419495
Recall:
s.lower() replacement/ s.replace(…)
transformation
s.upper() deletion
s.split(…) s[1:4]
split substring
'ab' in s length len(s)
membership
Problem: Python assumes we are working with one string at a time. Looping can be slow!
15

## slide 16

str Methods
Pandas str methods are vectorized. No looping; simultaneous computation! 2419495
.str is a pandas accessor , just like
.dt from the EDA lecture. Accessors
Series.str.<string_operation>()
"unlock" a wide variety of
domain-specific functions.
Apply the function <string_operation> to every string in the Series → Vectorized!
populations[ "County" ] populations[ "County" ].str.lower()
16

## slide 17

.str Methods
Most base Python string operations have a pandas str equivalent 2419495
Operation Python (single string) pandas (Series of strings)
s.lower() ser.str.lower()
transformation
s.upper() ser.str.upper()
replacement/ s.replace(…) ser.str.replace(…)
deletion
split s.split(…) ser.str.split(…)
substring s[1:4] ser.str[1:4]
'ab' in s ser.str.contains(…)
membership
length len(s) ser.str.len()
17

## slide 18

Demo 1: Canonicalization
2419495
def canonicalize_county ( county_series ):
return (county_series
.str.lower() # lowercase
Demo
.str.replace( ' ' , '' ) # remove space
.str.replace( '&' , 'and' ) # replace &
.str.replace( '.' , '' ) # remove dot
lec06.ipynb
.str.replace( 'county' , '' )
.str.replace( 'parish' , '' )
)
18

## slide 19

Demo 2: Extracting Date Info (The Long Way)
2419495
169.237.46.168 - -
[26/Jan/2014:10:47:58 -0800] "GET
/stat141/Winter04/ HTTP/1.1" 200 2585
"http://anson.ucdavis.edu/courses/"
day, month, year = "26" , "Jan" , "2014"
hour, minute, seconds = "10" , "47" , "58"
One possible solution:
Demo
pertinent = line.split( "[" )[ 1 ].split( ']' )[ 0 ]
day, month, rest = pertinent.split( '/' )
year, hour, minute, rest2 = rest .split( ':' )
lec06.ipynb
seconds, time_zone = rest2 .split( ' ' )
Note: While you should understand the code in this part of the demo, regex is
a sleeker way to solve the problem above. 19

## slide 20

2419495
• Why work with text?
• pandas str methods
• Why regex?
• Regex basics
• Regex functions
Why regex?
Lecture 6, Data 100 Fall 2025
20

## slide 21

String Extraction: An Alternate Approach
While we can sometimes "hack" together 2419495
pertinent = line.split( "[" )[ 1 ].split( ']' )[ 0 ]
Code that uses replace/split … day, month, rest = pertinent.split( '/' )
year, hour, minute, rest = rest.split( ':' )
seconds, time_zone = rest.split( ' ' )
It often won't work.
How would you extract moon-like patterns in this
string?
"moon moo moooooon mon moooon"
Circa 2013 meme, "Moon moon"
21

## slide 22

String Extraction: An Alternate Approach
2419495
An alternate approach is to use a regular expression .
● Implementation provided in the Python re library and the pandas str accessor.
● We can simplify the code in the previous demo with regex:
import re
pattern = r '\[(\d+)\/(\w+)\/(\d+):(\d+):(\d+):(\d+) (.+)\]'
day, month, year, hour, minute, second, time_zone = re.findall(pattern, line)[ 0 ]
169.237.46.168 - -
[26/Jan/2014:10:47:58 -0800] "GET
/stat141/Winter04/ HTTP/1.1" 200 2585
"http://anson.ucdavis.edu/courses/"
Productive mindset to adopt: Think of regex problems like word puzzles!
22

## slide 23

2419495
• Why work with text?
• pandas str methods
• Why regex?
• Regex basics
• Regex functions
Regex Basics
Lecture 6, Data 100 Fall 2025
23

## slide 24

Regular Expressions Specify Patterns in Strings
A reg ular ex pression (" reg ex ") is a sequence of characters that specifies a search pattern. 2419495
The language of Social Security
Example: [0-9]{3} - [0-9]{2} - [0-9]{4}
Numbers (e.g., 123 - 45 - 6789 ) is
3 of any digit , then a dash, described by this regular expression.
then 2 of any digit , then a dash,
then 4 of any digit .
"Regex" pronunciation? (as in Regular)
Check out English Stackexchange discussion
24

## slide 25

Goals for regex
The goal of today is NOT to memorize the language of regular expressions! 2419495
Instead:
1. Understand what regex is capable of.
2. Parse and create regex, with a reference table to help you.
25

## slide 26

Resources for Practicing Regex
Many resources to experiment with regexes (e.g., regex101.com, regexone.com, …) 2419495
For experimenting, we recommend regex101.com . We will use it during today's demos.
● Important: Choose the Python "flavor" in the left sidebar. We'll explain the r" soon!
● Note the reference table in the bottom right.
26

## slide 27

Regex Basics
There are four basic operations in regex. 2419495
Concatenation – "look for consecutive characters" | – "or"
BAAB matches BAAB BAB|BAAB matches BAB or BAAB
* – "zero or more" ( ) – "consider a group"
AB*A matches AA, ABA, ABBA, … (AB)*A matches A, ABA, ABABA, …
A(A|B)AAB matches AAAAB or ABAAB
*, ( ), and | are called metacharacters – they represent an operation, rather than a literal text character
27

## slide 28

Summary So Far
2419495
Operation Order Example Matches Doesn't match
concatenation every other string
3 AABAAB AABAAB
(consecutive chars)
AA
or, | 4 AA|BAAB every other string
BAAB
* AA AB
2 AB*A
(zero or more) ABBBBBBA ABABA
AAAAB
A(A|B)AAB every other string
ABAAB
group
1
(parenthesis)
A AA
(AB)*A
ABABABABA ABBA
The regex order of operations. Grouping is evaluated first.
28

## slide 29

2419495
Which pattern matches moon, moooon,
etc? Your expression should match any
EVEN number of “o”s, excluding zero (e.g.,
don’t match mn or mooon).
Click Present with Slido or install our Chrome extension to activate this poll
ⓘ
while presenting.

## slide 30

Try it yourself!
2419495
regex101.com/r/8tkQ23/43
moo(oo)*n
30

## slide 31

Regex Expanded
Six more regex operations. newline 2419495
. – "look for any character other than \n" [ ] – "define a character class"
.U.U.U. matches CUMULUS, JUGULUM [A-Za-z] matches A, a, B, b…
+ – "one or more" ? – "zero or one"
AB+ matches AB, ABB, ABBB, … AB? matches A, AB
{x} – "repeat exactly x times" {x, y} – "repeat between x and y times"
AB{2} matches ABB AB{0,2} matches A, AB, ABB
Keep in mind: * = {0,}, + = {1,}, and ? = {0,1} = {,1} 31

## slide 32

Character Classes
2419495
Regex built-in classes:
[A-Z] – any uppercase letter between A and Z
\w is equivalent to [A-Za-z0-9]
[0-9] – any digit between 0 and 9
\d is equivalent to [0-9]
[A-Za-z0-9] – any letter, any digit
\s matches space, tab or newline
Use ^ to negate a class = match any character other than what follows
[^A-Z] – any character that is not an uppercase letter between A and Z
Capitalized shortcuts: [^A-Za-z0-9] = [^\w] = \W [^\d] = \D [^\s]=\S
32

## slide 33

Summary So Far
2419495
Operation Example Matches Doesn't match
any character CUMULUS SUCCUBUS
.U.U.U.
(except newline) JUGULUM TUMULTUOUS
word camelCase
character class [A-Za-z][a-z]*
Capitalized 4illegal
repeated exactly a j[aeiou]{3}hn jaoehn jhn
times: {a} jooohn jaeiouhn
repeated from a to john jhn
j[ou]{1,2}hn
b times: {a,b} juohn jooohn
john jhn
at least one jo+hn
joooooohn jjohn
33

## slide 34

H
o
w
to D
o
c n
h o
a
n t 2419495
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
What pattern only matches lowercase
alphabetic strings that have a repeated
vowel (e.g., bazaar, beetroot, radii,
oodles, vacuum)?
Presenting with animations, GIFs or speaker notes? Enable our Chrome extension

## slide 35

Try it yourself!
2419495
regex101.com/r/dh54K5/1
[a-z]*(aa|ee|ii|oo|uu)[a-z]*
35

## slide 36

2419495
How Josh learned regex: regexcrossword.com
Email Address Regular Expression
(probably a bad idea)
2-minute stretch!
source , StackOverflow discussion
36

## slide 37

Greediness
Regex is greedy – it looks for the longest possible match in a string. 2419495
<div>.*</div>
regex101.com/r/HATiTH/1
"This is an <div>example</div> of greediness <div>in</div> regular expressions."
37

## slide 38

Greediness
Regex is greedy – it looks for the longest possible match in a string. 2419495
<div>.*</div>
In English:
● "Look for the exact string <div>"
● then, "grab every character except \n…"
● "... until the FINAL instance of the string </div>"
"This is an <div> example</div> of greediness <div>in </div> regular expressions."
38

## slide 39

Greediness
Regex is greedy – it looks for the longest possible match in a string. 2419495
<div>.*?</div>
*? +?
In English:
● "Look for the exact string <div>" ? tags multipliers as non-greedy. Docs .
● then, "grab every character except \n…"
This is another meaning of the ? modifier!
● "... until the FIRST instance of the string </div>"
"This is an <div> example </div> of greediness <div> in </div> regular expressions."
39

## slide 40

Regex Even More Expanded
The last set! 2419495
\ – "read the next character literally"
a\+b matches a+b
^ – "match the beginning of a string" $ – "match the end of a string"
^abc matches "abc 123", not "123 abc" abc$ matches "123 abc", not "abc 123"
Be careful: ^ has different behavior
inside/outside of character classes!
[^abc] → Match any single character
Evan Misshula : Ex-presidents often end up rich.
other than a, b, or c You start with power ^ and end with money $ 40

## slide 41

Summary So Far
2419495
Operation Example Matches Doesn't match
ark two
beginning of line ^ark dark
ark o ark
dark
end of line ark$ ark two
ark o ark
escape character cow\.com cow.com cowscom
41

## slide 42

2419495
Which of the following strings matches
this regex expression?
^w+\.be?r(oco|ke)l+.*\.(edu|com)$

## slide 43

2419495
Starts with at least one "w",
then a literal period (".") followed by "b",
optionally one "e", then an "r",
then either "oco" or "ke",
Then at least one "l",
then any # of characters except newlines,
then a literal period ("."),
and the string must end with "edu" or "com".
43

## slide 44

2419495
44

## slide 45

Additional Regex Functionality
Regex101.com is great for learning basic regex syntax. 2419495
For full functionality of regex (matching, splitting, search and replace, group management, …),
see The Python Regex HOWTO: docs.python.org/3/howto/regex.html .
Regex is also a sleek way to find+replace in your favorite text editor (even Google Slides!)
45

## slide 46

2419495
• Why work with text?
• pandas str methods
• Why regex?
• Regex basics
• Regex functions
Regex Functions
Lecture 6, Data 100 Fall 2025
46

## slide 47

Before We Begin: Raw Strings in Python
When specifying a pattern, use raw strings . 2419495
pattern = r"[0-9]+"
Create by putting r before string delimiters: ( r"…" r'…', r"""…""", r'''…''' )
Python and regex use \ as the escape character. Python interprets first, then regex interprets.
But, Python does not interpret \ in raw strings!
Standard string Raw string Matches
"ab*" r"ab*" a, ab, abb, …
"\\w+\\s+" r"\w+\s+" One or more of [A-Za-z0-9],
then one or more spaces
"\\\\section" r"\\section" \section
For more information see "The Backslash Plague"
47

## slide 48

Why we need four backslashes \\\\ to match one backlash
Suppose we want to match the literal text '\n' in a document (i.e, NOT a newline) 2419495
print('\n') prints a newline
print('\\n') prints '\n', which regex would then interpret as the literal character 'n'
print('\\\n') prints a literal \, followed by a newline
print('\\\\n') prints '\\n', which regex would interpret as the literal string '\n' → Done… 🥲
print(r'\\n') prints '\\n', which regex would interpret as the literal string '\n' → Easier! 😎
Note: All of these examples are in the demo!
48

## slide 49

Extraction
re.findall( pattern , text) docs 2419495
Return a list of all matches to pattern.
text = "My social security number is
123-45-6789 bro, or actually maybe it's
321-45-6789." ;
pattern = r"[0-9]{3}-[0-9]{2}-[0-9]{4}"
re.findall( pattern , text)
['123-45-6789', '321-45-6789']
A match is a substring that
matches the provided regex.
49

## slide 50

Extraction
re.findall(pattern, text) docs ser.str.findall( pattern ) docs 2419495
Return a list of all matches to pattern. Returns a Series of lists
text = "My social security number is df[ "SSN" ].str.findall( pattern )
123-45-6789 bro, or actually maybe it's
321-45-6789.";
pattern = r"[0-9]{3}-[0-9]{2}-[0-9]{4}"
re.findall(pattern, text)
['123-45-6789', '321-45-6789']
0 [987-65-4321]
1 []
2 [123-45-6789, 321-45-6789]
A match is a substring that
3 [999-99-9999]
matches the provided regex.
Name: SSN, dtype: object
50

## slide 51

Extraction with Capture Groups
Earlier we used parentheses to specify the order of operations. 2419495
( ) also specifies a capture group.
● Some re functions extract only the text matched by capture groups, if they are specified
text = """I will meet you at 08:30:00 pm tomorrow"""
The capture groups each
pattern = ".* (\d\d) : (\d\d) : (\d\d) .*"
capture two digits.
matches = re.findall(pattern, text)
matches
[(' 08 ', ' 30 ', ' 00 ')]
51

## slide 52

Extraction with Capture Groups
2419495
ser.str.extract( pattern ) docs ser.str.extractall( pattern ) docs
Returns a DataFrame of each capture Returns a multi-indexed DataFrame of all
group's first match in the string matches for each capture group
df[ "SSN" ].str.extractall( pattern_cg )
pattern_cg = r"([0-9]{3})-([0-9]{2})-([0-9]{4})"
df[ "SSN" ].str.extract( pattern_cg )
52

## slide 53

Substitution
re.sub( pattern , repl , text) docs 2419495
Returns text with all instances of pattern
replaced by repl.
text = '<div><td valign="top">Moo</td></div>'
pattern = r"<[^>]+>"
re.sub( pattern , '' , text)
Moo
How it works:
● pattern matches HTML tags
● Then, sub/replace HTML tags with
repl='' (i.e., empty string)
53

## slide 54

Substitution
re.sub(pattern, repl, text) docs ser.str.replace( pattern , repl , 2419495
regex= True ) docs
Returns text with all instances of pattern Returns Series with all instances of pattern
replaced by repl. in Series ser replaced by repl .
text = '<div><td valign="top">Moo</td></div>' df[ "Html" ].str.replace( pattern , '' ,
pattern = r"<[^>]+>" regex = True)
re.sub(pattern, '', text)
Moo
How it works:
0 Moo
● pattern matches HTML tags 1 Link
2 Bold text
● Then, sub/replace HTML tags with
Name: Html, dtype: object
repl='' (i.e., empty string)
54

## slide 55

re.sub and ser.str.replace
2419495
re.findall → list of matches
re.extract → DataFrame of matches
re.sub/re.replace → Convert matches
Demo
lec06.ipynb
55

## slide 56

String Function Summary
2419495
Base Python re pandas str
s.lower() ser.str.lower()
s.upper() ser.str.upper()
s.replace(…) re.sub(…) ser.str.replace(…)
s.split(…) re.split(…) ser.str.split(…)
s[1:4] ser.str[1:4]
re.findall(…) ser.str.findall(…)
ser.str.extractall(…)
ser.str.extract(…)
'ab' in s re.search(…) ser.str.contains(…)
len(s) ser.str.len()
s.strip() ser.str.strip()
56

## slide 57

Limitations of Regular Expressions
Easier to write than to read. 2419495
Regular expressions sometimes jokingly referred to as a " write only language ". A famous
1997 quote from Jamie Zawinski (co-creator of Firefox's predecessor)
Some people, when confronted with a problem, think "I know, I'll use regular
expressions." Now they have two problems.
Regular expressions are terrible at certain types of problems:
● For parsing a hierarchical structure, such as JSON, use the json.load() parser, not regex!
● Parsing real-world HTML/xml (lots of <div>...<tag>..</tag>..</div>): Use html.parser.
● Counting (same number of instances of a and b). Impossible with regex.
LLMs are also great at regex tasks! But, sometimes unreliable + more computationally expensive.
57

## slide 58

2419495
LECTURE 6
Regex
Data 100/Data 200, Fall 2025 @ UC Berkeley
Josh Grossman
Content credit: Acknowledgments
58
