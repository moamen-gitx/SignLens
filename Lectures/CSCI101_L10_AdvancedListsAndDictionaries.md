CSCI 101: Introduction to Computer Science

Lecture 10: Advanced Lists and Dictionaries

Agenda

▪ Multi-dimensional Lists

▪ Dictionaries

▪ Tuples

▪ Sets

▪ Exceptions

Multi-dimensional Lists

▪ Basically, list of lists of lists….as many dimensions as needed

▪ 2D lists:

Matrix  𝑎 =

1 2
3
6
4 5
7 8 9

a = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

>>> a[1]
[4, 5, 6]
>>> a[1][0:2]
[4, 5]

Two-Dimensional Lists: Structure

a = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

for x in a:

print(x)
for y in x:

print(y, end=' | ')

print('')

[1, 2, 3]
1 | 2 | 3 |
[4, 5, 6]
4 | 5 | 6 |
[7, 8, 9]
7 | 8 | 9 |

Two-Dimensional Lists: Updating

a = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
a[1] = [10, 11]
for x in a:

for y in x:

print(y, end=' | ')

print('')

1 | 2 | 3 |
10 | 11
7 | 8 | 9 |

Two-Dimensional Lists: Structure

a = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

for i in range(len(a)):

print(a[i])
for j in range(len(a[i])):

print(a[i][j], end=' | ')

print('')

[1, 2, 3]
1 | 2 | 3 |
[4, 5, 6]
4 | 5 | 6 |
[7, 8, 9]
7 | 8 | 9 |

Two-Dimensional Lists: Deletion

a = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
del a[1]
for x in a:

for y in x:

print(y, end=' | ')

print('')

1 | 2 | 3 |
7 | 8 | 9 |

Two-Dimensional Lists: Input from User

▪ To enter a matrix as input, it must be split in a way:

▪ To separate rows from each other

▪ For each row, separate each column from each other within the same row

▪ Use one character to separate rows

▪ Use a different character to separate columns

▪ Example

1 2 3, 4 5 6, 7 8 9

Two-Dimensional Lists: Input from User

x = input('Enter 2D matrix: ')

rows = x.split(',')
for i in range(len(rows)):

rows[i] = rows[i].split()

print(rows)

Enter 2D matrix: 1 2 3, 4 5 6
[['1', '2', '3'], ['4', '5', '6']]

Two-Dimensional Lists: Input from User

def conv_list_float(z):

return (float(a) for a in z)

x = input('Enter 2D matrix: ')
rows = x.split(',')
for i in range(len(rows)):

rows[i] = conv_list_float(rows[i].split())

print(rows)

Enter 2D matrix: 1 2 3, 4 5 6
[[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]]

Storing Related Data using Lists

▪ To represent related data, it was done through representing each in

a separate list.

▪ Example: to represent student IDs and grades, represent each as a

list

IDs = [20201234, 20204321,…]

grades = [9, 8.5, …]

▪ To relate an ID with the corresponding grade, the same index is the

connection

Dictionaries

▪ The ID and grade can be related together in a dictionary, initialization looks

like:

ID_grades = {20201234: 9, 20204321:8.5}

Curly brackets

▪ The ID is called the key (int/float/string) while the grade is called the value

▪ Accessing the dictionary is through the key not an index:

print(ID_grades[20201234])

▪ Updating the dictionary:

ID_grades[20201234] = 10

del ID_grades[20201234]

Dictionaries: Iterating through items

ID_grades = {1: 11, 3:33, 5:55}

for key in ID_grades:

print(key, ID_grades[key])

1 11
3 33
5 55

Dictionaries: Common Functions

ID_grades = {1: 11, 3:33, 5:55}

print(ID_grades.keys())
print(ID_grades.values())
print(ID_grades.items())

dict_keys([1, 3, 5])
dict_values([11, 33, 55])
dict_items([(1, 11), (3, 33), (5, 55)])

Dictionaries: Common Functions

ID_grades = {1: 11, 3:33, 5:55}

print(list(ID_grades))
print(list(ID_grades.keys()))
print(list(ID_grades.values()))
print(list(ID_grades.items()))

[1, 3, 5]
[1, 3, 5]
[11, 33, 55]
[(1, 11), (3, 33), (5, 55)]

Problem

Write a Python program to read from the user the filename which
contains the students grades in three subjects. The file has four
columns. It start with the student ID followed by Math, Chemistry and
Physics grades.

Compute the total for every student and write it as a fifth column in a
new file whose name is the original name + “_total”.

Print the students who are above average of total.

The script should be calling functions only.

full_grades.txt

ID,Math,Chemistry,Physics
202012345,9,8,9
202054321,10,9,8
202022222,10,7,8

Problem Solution

# Main script
# Functions go here

full_grades.txt

ID,Math,Chemistry,Physics
202012345,9,8,9
202054321,10,9,8
202022222,10,7,8

grades_filename = get_filename()
header, data = read_grades_file(grades_filename)
compute_total(data)
total_filename = modify_filename(grades_filename)
write_total_file(total_filename, header, data)
print_above_avg(data)

Problem Solution

def get_filename():

return (input('Enter filename: ‘))

Problem Solution

def read_grades_file(grades_filename):
file = open(grades_filename, 'r')
data = {} # Create empty dictionary
for line in file:

vals = line.strip().split(',')
if vals[0].isnumeric():

full_grades.txt

ID,Math,Chemistry,Physics
202012345,9,8,9
202054321,10,9,8
202022222,10,7,8

vals = [int(v) for v in vals]
data[vals[0]] = [vals[1], vals[2], vals[3]]
#data[vals[0]] = vals[1:]

else:

header = vals

return header, data

Problem Solution

def compute_total(data):
for id in data:

total = sum(data[id])
data[id].append(total)

def modify_filename(grades_filename):
s = grades_filename.split('.')
return s[0] + '_total.' + s[1]

Problem Solution

def write_total_file(total_filename, header, data):

file = open(total_filename,'w')
file.write(','.join(header) + ',total\n')
for id in data:

vals_str = [str(v) for v in data[id]]
file.write('%d,%s\n' % (id, ','.join(vals_str)))

file.close()

Problem Solution

def print_above_avg(data):

totals = [data[id][3] for id in data]
avg = sum(totals)/len(totals)
print('Students above average:')
for id in data:

if data[id][3] > avg:
print('ID =', id)

Tuples

▪ Similar to construct as lists but with round brackets

shapes = ('circle', 'square', 'triangle’)

▪ Concatenation

new_shapes = shapes + ('pentagon','rectangle’)

▪ Similar to lists in indexing and slicing

Sets

▪ As defined in mathematics, sets contain unique elements:

>>> set([1,2,1,3,2])
{1,2,3}
>>> set('awarw')
{‘a', 'w', ‘r’}
▪ Union and intersection

>>> s1 = {1, 2, 3}; s2 = {3, 4, 5}
>>> s1.union(s2)
{1,2,3,4,5}
>>> s1.intersection(s2)
{3}

Exceptions

▪ When an error happens in code, it is needed to handle the error

without stopping the program.

▪ If a code is expected to hit an error, a special block of code is used

to catch it and respond to it.
try:

Optional

...

except ErrorType:

...

Exceptions

while True:
try:

x = int(input("Please enter a number: "))
break

except:

print(“Invalid number.  Try again...")

while True:
try:

x = int(input("Please enter a number: "))
break

except ValueError:

print(“Invalid number.  Try again...")

