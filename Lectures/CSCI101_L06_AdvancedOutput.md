CSCI 101: Introduction to Computer Science
Lecture 06: Advanced Output

Agenda
▪ Strings
▪ Formatting
▪ Functions
▪ Files:
▪ Reading
▪ Writing

String Formatting: Substitution
▪ If radius = 10/3 and the following output is desired:
Radius = 3.33, Area = 34.91
▪ One way to format the output is:
print('Radius =', radius, ', Area =', area)
▪ It can be done in another way:
print(f'Radius = {radius}, Area = {area}')
Use brackets to indicate that this is a
Tells Python to treat the
variable to substitute with its value.
following as a format
Can ONLY be used with the 'f'.

String Formatting: Type Conversions
print(f'Radius = {radius}, Area = {area}')
->
Radius = 3.3333333333333335, Area = 34.90658503988659
▪ The above line will show many decimal places. How to control the
output format in order to show two decimal places as desired?!
▪ Use type conversions to convert the output as needed.
%? Results
%d Display value in standard decimal notation (integer)
%e Display value in exponential form
%f Display value in fixed(floating)-point form
%s Display a string of characters (not used with numbers)

String Formatting: Type Conversions
| '%f' % 10.12345678  |                | # defaults to 6 decimal places    |
| ------------------- | -------------- | --------------------------------- |
| ->                  | '10.123457'    | # because of rounding!!           |
| '%d' % 10.9         |                | # converts to integer             |
| ->                  | '10'           | # NO rounding!!                   |
| '%e' % 10.12345678  |                | # converts to format x.xxxxxxePWR |
| ->                  | '1.012346e+01' | # because of rounding!!           |
.0000123456 = 1.234560e-05

String Formatting: Type Conversions
%-8.2f
Conversion
Number insertion
character
marker
Optional Flag indicating Field width &
positioning inside the decimal precision
“field”

String Formatting: Type Conversions
| '%.2f' % 10.12345678  |            | # specifies 2 decimal places     |
| --------------------- | ---------- | -------------------------------- |
| ->                    | '10.12'    |                                  |
| '%8.2f' % 10.12345678 |            | # reserves at least 8 places for |
| ->                    | '   10.12' | # the whole number including '.' |
'%08.2f' % 10.12345678 # pads with 0s instead of spaces
| ->  | '00010.12' |     |
| --- | ---------- | --- |
'%-8.2f' % 10.12345678  # '-' means Left aligned
| ->  | '10.12   ‘ |     |
| --- | ---------- | --- |
'%2d. %8.2f %8.2f %8.2f' % ( X, Y, Z, N) # What is this
statement means?

Escape Sequences
Character Display
\n Newline
\t Tab
\' '
\\ \
Example:
print('ID\tName\n123\t\'A\\B\\C\'')
-> ID Name
123 'A\B\C'

Examples
x = 3.1253
print('X=%10.3f,%.0f,%%' % (x,x))
print('x=%-10.3f,%.0f,\n%%' % (x,x))
print('x=%-10.2f,%f' % (x,x))
| Xx == |       |       | 33 .. | 11 22 | 55 ,, | 33 ,, | %%  |     |     |
| ----- | ----- | ----- | ----- | ----- | ----- | ----- | --- | --- | --- |
| xx == | 33 .. | 11 22 | 55    |       | ,,    | 33 ,, |     |     |     |
%%
| xx == | 33 .. | 11 33 |     |     | ,,  | 33 .. | 11 22 55 | 33 00 | 00  |
| ----- | ----- | ----- | --- | --- | --- | ----- | -------- | ----- | --- |

Printing a table
Angle Sin
import math
-90 -1.00
-80 -0.98
print('%-10s%-10s' % ('Angle', 'Sin'))
-70 -0.94
-60 -0.87
for d in range(-90, 91, 10):
-50 -0.77
-40 -0.64
r = d * math.pi / 180
-30 -0.50
-20 -0.34
s = math.sin(r)
-10 -0.17
0 0.00
print('%-10d%-10.2f' % (d, s))
10 0.17
20 0.34
30 0.50
40 0.64
50 0.77
60 0.87
70 0.94
80 0.98
90 1.00

Strings: Functions
Function name Functionality
split Splits a string at specified character and returns a list
splitlines Splits a string at line breaks and returns a list
Trims a string by removing any of the given characters and returns a new string.
strip('.’) or strip (‘A’) or strip(‘ ')
strip
Note: strip() by default means strip (remove) the new line.
rstrip / lstrip Right strip / left strip
join Joins a list of strings using this given separator and returns a string
lower / upper / capitalize Convert string to lower / upper / capitalize first and returns a new string
find Finds if a given string is a substring of this string and returns position (-1 if not found)
startswith / endswith Checks whether this string starts / ends with the given string
count Counts how many times a given string occurs in this string and returns the count
isdigit / isalpha / isalnum Checks whether all characters are digits/alphabet/alphanumeric and returns True/False
isnumeric / isdecimal Checks whether the string is a number / decimal and returns True / False
Read more about them and try them!!

String Formatting: Type Conversions
s = 'Zewail, Ahmed. '
s.split(',')  # split on ','
| ->  | ['Zewail', ' Ahmed. '] |     |
| --- | ---------------------- | --- |
s.split(',')[1] # same and then return second item
| ->                          | ' Ahmed. ' |                              |
| --------------------------- | ---------- | ---------------------------- |
| s.split(',')[1].strip(‘ ')  |            | # same and then strip spaces |
| ->                          | 'Ahmed. '  |                              |
| s.split(',')[1].strip('. ') |            | # same and then strip spaces |
| ->                          | ‘ Ahmed'   | # and dots                   |

String Formatting: Type Conversions
s = 'Zewail, Ahmed.'
s.find('Ahm')
-> 8
s.count('e’)
-> 2
S = ‘1/2/1990.’
s.split(‘/’)
[‘1’,’2’,’1990.’]
'12'.isdigit()
-> True
'12 '.isdigit()
-> False

String Formatting: Type Conversions
l = ['I', 'love', 'programming']
' '.join(l) # join using spaces
-> 'I love programming'
'-'.join(l) # join using dashes
-> 'I-love-programming'

Files
▪ File extension is just an organizational matter:
▪ You can change it as long as the content matches the extension.
▪ Windows can understand what application to use based on the extension.
▪ Two types:
1. Text file: the content is text no matter what the extension is. It can be
opened with any text editor.
▪ Pure text files: .txt, .csv (comma separated values)
▪ Programming language code: .py, .c, .h, .cpp, .hpp, .m,….
2. Binary file: application specific file written according to the application
format. Only the application that support this format can read/write it.

Files: Reading
# Define the file by filename and mode r/w
grades.txt
# Assumes file grades.txt in same folder
ID,Grade
file = open('grades.txt', 'r') 202012345,9
202054321,10
# Loop on file contents
202022222,10
for line in file:
print(line) # Extra newlines in the output
file.close() # Done with file
ID,Grade
202012345,9
202054321,10
202022222,10

Files: Reading
# Define the file by filename and mode r/w
grades.txt
# Assumes file grades.txt in same folder
ID,Grade
file = open('grades.txt', 'r') 202012345,9
202054321,10
# Loop on file contents
202022222,10
for line in file:
print(line, end='') # end='' to avoid double newlines
file.close()
ID,Grade
202012345,9
202054321,10
202022222,10

Files: Reading
# Define the file by filename and mode r/w
grades.txt
# Assumes file grades.txt in same folder
ID,Grade
file = open('grades.txt', 'r') 202012345,9
202054321,10
# Loop on file contents
202022222,10
for line in file:
print(line.strip())
# Better to use strip to remove newline if you are
going to parse
file.close()
ID,Grade
202012345,9
202054321,10
202022222,10

Files: Reading
grades.txt
file = open('grades.txt', 'r')
ID,Grade
IDs = []
202012345,9
grades = []
202054321,10
for line in file: 202022222,10
x = line.strip().split(',') # line contains 'ID,grade'
IDs.append(x[0])
grades.append(x[1])
print(IDs)
print(grades)
file.close()
['ID', '202012345', '202054321', '202022222']
[' Grade', ' 9', ' 10', ' 10']

Average Grades in File
grades.txt
file = open('grades.txt', 'r')
ID,Grade
IDs = []
202012345,9
grades = []
202054321,10
202022222,10
for line in file:
x = line.strip().split(',') # line contains 'ID,grade'
IDs.append(x[0])
grades.append(x[1])
sum = 0
for g in grades[1:]:
# Loop on values of grades starting from the second element
sum += int(g)
average = sum/(len(grades)-1)
print('Grades average = %.2f' % average); file.close()
Grades average = 9.67

Files: Writing
file = open('myfile.txt','w')
file.write('It is easy to write to a file.\n')
file.write('Again, it is easy.\n')
file.close() # File must be closed
myfile.txt
It is easy to write to a file.
Again, it is easy.

Files: Writing
file = open('myfile.txt','w')
L = ['First line\n', 'Second line\n', 'Third line\n']
file.writelines(L)
file.close() # File must be closed
myfile.txt
First Line
Second Line
Third Line