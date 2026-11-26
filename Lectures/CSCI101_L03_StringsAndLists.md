CSCI 101: Introduction to Computer Science
Lecture 03: Strings and Lists

Agenda
▪ Strings
▪ Lists
▪ Problems:
▪ Calculating sum & average of students’ grades
▪ Finding the maximum
▪ Counting number of zeroes
▪ Counting number of occurrences
▪ Finding the matched elements

Arrays
▪ Programs typically work with real-life data
▪ Such data can’t be represented using single variables
▪ Examples:
▪ Array of students’ grades
▪ Array of students’ IDs

Strings
▪ One example of arrays in programming languages
Index
>> s = ‘abcdef’
a
| >> len(s) | s[0] |     |
| --------- | ---- | --- |
b
| 6               | s[1] |     |
| --------------- | ---- | --- |
| >> s = s + ‘gh’ | s[2] | c   |
| >> print(s)     |      | d   |
s[3]
| ‘abcdefgh’ |     | e   |
| ---------- | --- | --- |
s[4]
| >> print(‘xy’ + s) |     | f   |
| ------------------ | --- | --- |
s[5]
‘xyabcdefgh’
>> s[0] = ‘a’ # not allowed in strings

Slicing
>> s = ‘abcdef’
>> s[0]
‘a’
>> s = ‘012345’ # It is a text not a number
>> s[0:3] # Think of 0:3 as range(0, 3), 0 to 2 and stop before 3
‘012’
>> s[1:6:2] # Think of 1:6:2 as range(1, 6, 2)
‘135’
>> s[5:3:-1] # Think of 5:3:-1 as range(5, 3, -1)
‘54’

Slicing
>> s = ‘012345’
>> s[2:] # 2 to the end
0
|     | s[0] | s[-6] |
| --- | ---- | ----- |
‘2345’
1
| >> s[:2] # From beginning to before 2 | s[1] | s[-5] |
| ------------------------------------- | ---- | ----- |
2
| ‘01’ | s[2] | s[-4] |
| ---- | ---- | ----- |
>> s[-1] 3
|     | s[3] | s[-3] |
| --- | ---- | ----- |
‘5’ 4
|     | s[4] | s[-2] |
| --- | ---- | ----- |
>> s[-3:-1]
# range(-3, -1, 1)
5 s[-1]
s[5]
‘34’
>> s[-3:]
‘345’

Looping on Strings
| s = input(‘Enter string: ’) |     | Enter string: Hello World |
| --------------------------- | --- | ------------------------- |
H
| for i | in range(0,len(s)): | e   |
| ----- | ------------------- | --- |
l
| print(s[i]) |     | l   |
| ----------- | --- | --- |
o
W
o
r
l
d

Looping on Strings
Enter string: Hello World
s = input(‘Enter string: ’)
Character 0 is H
Character 1 is e
for i in range(len(s)):
Character 2 is l
print(‘Character‘, i, ‘is’, s[i]) Character 3 is l
Character 4 is o
Character 5 is
Character 6 is W
Character 7 is o
▪ Use the above loop if the index (and typically
Character 8 is r
Character 9 is l
the value in s) are needed.
Character 10 is d

Looping on Strings
| s = input(‘Enter string: ’) |     | Enter string: Hello World |
| --------------------------- | --- | ------------------------- |
H
| for c in s: |     | e   |
| ----------- | --- | --- |
l
print(c) l
o
W
o
▪ Use the above loop if the values are what is
r
| needed only. The index i | is not needed. | l   |
| ------------------------ | -------------- | --- |
d

Lists
▪ A kind of arrays, but lists allow having different types inside:
>> l = [8, 4, 5, 2, 10]
>> a = [‘a’, 4, 4.0, ‘abc’]
>> len(a)
4
>> a[0]
‘a’
>> a[3]
‘abc’

Lists
>> a = [‘a’, 4, 4.0, ‘abc’]
>> a.append(‘xyz’) # append to end of list
>> print(a)
['a', 4, 4.0, 'abc', 'xyz']
>> s = ‘I speak Python’
>> l = s.split() # split string at spaces, pass ‘,’, ‘;’,…
>> l
['I', 'speak', 'Python']

Looping on Strings
s = input(‘Enter string: ’).split() Enter string: Hello World
[‘Hello’, ‘World’]
print(s)
Element 0 is Hello
Element 1 is World
for i in range(len(s)):
print(‘Element‘, i, ‘is’, s[i])
▪ If you want the ‘for loop’ to iterate on words/numbers, use split to
divide the input.
▪ If you want the ‘for loop’ to iterate on letters/characters/single digits,
do not use split.

Looping on Strings
s = input(‘Enter string: ’).split() Enter string: Hello World
Hello
for c in s: World
print(c)

Calculate Sum & Average of Students’ Grades
(Program and Testing)
grades = [8, 7, 9, 5, 6]
| i grades[i] |     | sum |
| ----------- | --- | --- |
sum = 0 0
| 0   | 8   | 8   |
| --- | --- | --- |
for i in range(len(grades)):
| 1   | 7   | 15  |
| --- | --- | --- |
sum = sum + grades[i]
| 2   | 9   | 24  |
| --- | --- | --- |
| 3   | 5   | 29  |
avg = sum / len(grades)
| 4   | 6   | 35  |
| --- | --- | --- |
print(‘Sum’, sum)
print(‘Average’, avg)
Sum 35
Average 7

Calculate Sum & Average of Students’ Grades
(Program and Testing)
grades = [8, 7, 9, 5, 6]
g sum
sum = 0 0
8 8
for g in grades:
7 15
sum = sum + g
9 24
5 29
avg = sum / len(grades)
6 35
print(‘Sum’, sum)
print(‘Average’, avg)
Sum 35
Average 7

Calculate Sum & Average of Students’ Grades
(Program and Testing)
grades = input(‘Enter student grades: ’)
grades=‘8 7 9 5 6’
|     | g   | sum |
| --- | --- | --- |
sum = 0
0
for g in grades.split():
| g=‘8’, g=‘7’, g=‘9’, g=‘5’, g=‘6’ | ‘8’ | 8   |
| --------------------------------- | --- | --- |
|                                   | ‘7’ | 15  |
sum = sum + int(g)
|     | ‘9’ | 24  |
| --- | --- | --- |
avg = sum / len(grades)
|     | ‘5’ | 29  |
| --- | --- | --- |
print(‘Sum’, sum)
|     | ‘6’ | 35  |
| --- | --- | --- |
print(‘Average’, avg)
Enter student grades: 8     7     9    5    6
Sum 35
Average 7

Calculate Sum & Average of Students’ Grades
grades = input(‘Enter student grades: ’).split() grades=[‘8’,‘7’,’9’,’5’,’6’]
grades_i = []
for g in grades: # Convert each grade from string to integer
grades_i.append(int(g))
sum = 0
for g in grades_i: # Sum the integers
sum = sum + g
avg = sum / len(grades)
print(‘Sum’, sum)
print(‘Average’, avg)
Enter student grades: 8 7 9 5 6
Sum 35
Average 7

Finding Maximum Value of an Array
(Problem & Algorithm)
▪ Given N numbers, find their maximum value.
[3 5 -2 7 1] has a maximum value 7
Algorithm
1. Get the array of numbers.
2. Assume max value equals smallest integer possible (−∞) or the
first number in the array. (can I use 0?)
3. Loop through the elements:
I. if x is greater than my max, then replace my max.
4. Print my max.

Finding Maximum Value of an Array (Program)
| x_arr | = input(‘Enter elements: ’).split()  |     |     |     |     |
| ----- | ------------------------------------ | --- | --- | --- | --- |
x_arr=[‘3’, ‘5’, ‘-2’, ‘7’, ‘1’]
max = int(x_arr[0])
max=int(‘3’)=3
|     |     |     |     | x_i | max |
| --- | --- | --- | --- | --- | --- |
for x in x_arr:
x=‘3’, x=‘5’, x=‘-2’, x=‘7’, x=‘1’
3
|     |     |          |                                    | 3   | 3   |
| --- | --- | -------- | ---------------------------------- | --- | --- |
|     | x_i | = int(x) | x_i=3, x_i=5, x_i=-2, x_i=7, x_i=1 |     |     |
|     |     |          |                                    | 5   | 5   |
if x_i > max:
|     |     |     |     | -2  | 5   |
| --- | --- | --- | --- | --- | --- |
max = x_i
|                   |     |     |     | 7   | 7   |
| ----------------- | --- | --- | --- | --- | --- |
| print(‘Max’, max) |     |     |     | 1   | 7   |
Enter elements: 3     5     -2    7    1
Max 7

Finding Maximum Value and Index (Program)
x_arr = input(‘Enter elements: ’).split()  x_arr=[‘3’, ‘5’, ‘-2’, ‘7’, ‘1’]
max = int(x_arr[0])
max=int(‘3’)=3
|     |     | i x_i | max | maxi |
| --- | --- | ----- | --- | ---- |
maxi = 0
|       |                        |     | 3   | 0   |
| ----- | ---------------------- | --- | --- | --- |
| for i | in range(len(x_arr)):  | 0 3 | 3   | 0   |
i=0, i=1, i=2, i=3, i=4
|     |     | 1 5 | 5   | 1   |
| --- | --- | --- | --- | --- |
x_i = int(x_arr[i])
x_i=3, x_i=5, x_i=-2, x_i=7, x_i=1
|     |     | 2 -2 | 5   | 1   |
| --- | --- | ---- | --- | --- |
if x_i > max:
|     |     | 3 7 | 7   | 3   |
| --- | --- | --- | --- | --- |
|     |     | 4 1 | 7   | 3   |
max = x_i
maxi = i
Enter elements: 3     5     -2    7    1
print(‘Max‘, max)
Max 7
Index 3
print(‘Index’, maxi)

Counting Number of Zeroes I (Problem)
▪ Given a list of values, count how many zeroes is found in the list.
▪ Example 1:
▪ Input: 6 0 12 0 12
▪ Output: 2
▪ Example 2:
▪ Input: 6 5 12 14 10
▪ Output: 0

Counting Number of Zeroes I (Algorithm)
1. Get the array of elements.
2. Set count=0.
3. Loop through the elements:
I. If current element equals zero, then increment count.
4. Print count.

Counting Number of Zeroes I (Program)
x_arr = input(‘Enter elements: ’).split()
x_arr=[‘6’, ‘0’, ‘12’, ‘0’, ‘12’]
count = 0
x count
0
for x in x_arr:
x=‘6’, x=‘0’, x=‘12’, x=‘0’, x=‘12’
‘6’ 0
if int(x) == 0:
‘0’ 1
count = count + 1
’12’ 1
‘0’ 2
print(‘Count’, count)
’12’ 2
Enter elements: 6 0 12 0 12
Count 2

Counting Number of Zeroes II (Problem)
▪ Given a list of values, count how many zeroes is found in the list. If
not found then print “Not Found”.
▪ Example 1:
▪ Input: 6 0 12 0 12
▪ Output: 2
▪ Example 2:
▪ Input: 6 5 12 4 12
▪ Output: Not Found

Counting Number of Zeroes II (Algorithm)
1. Get the array of elements
2. Set count=0
3. Loop through the elements
I. If current element equals zero, then increment count.
4. If count > 0 then print count,
otherwise print ‘Not found’.

Counting Number of Zeroes II (Program)
x_arr = input(‘Enter elements: ’).split()
x_arr=[‘6’, ‘0’, ‘12’, ‘0’, ‘12’]
count = 0
x count
0
for x in x_arr:
x=‘6’, x=‘0’, x=‘12’, x=‘0’, x=‘12’
‘6’ 0
if int(x) == 0:
‘0’ 1
count = count + 1
’12’ 1
‘0’ 2
if count > 0:
’12’ 2
print(‘Count’, count)
else:
print(‘Not found’)
Enter elements: 6 0 12 0 12
Count 2

Counting Number of Zeroes II (Program)
x_arr = input(‘Enter elements: ’).split()
x_arr=[‘6’, ‘5’, ‘12’, ‘4’, ‘12’]
count = 0
x count
0
for x in x_arr:
x=‘6’, x=‘5’, x=‘12’, x=‘4’, x=‘12’
‘6’ 0
if int(x) == 0:
‘5’ 0
count = count + 1
‘12’ 0
‘4’ 0
if count > 0:
‘12’ 0
print(‘Count’, count)
else:
print(‘Not found’)
Enter elements: 6 5 12 4 12
Not found

Counting Number of Occurrences (Problem)
▪ Given a list of values and a key, count how many times the key is
found in the list. If not found then print “Not Found”.
▪ Example 1:
▪ Input: 6 5 12 4 12 and key=12
▪ Output: 2
▪ Example 2:
▪ Input: 6 5 12 4 12 and key=7
▪ Output: Not Found

Counting Number of Occurrences (Algorithm)
1. Get the array of elements.
2. Get the key.
3. Set count=0.
4. Loop through the elements:
I. If current element equals the key, then increment count.
5. If count > 0 then print count,
otherwise print ‘Not found’.

Counting Number of Occurrences (Program)
x_arr = input(‘Enter elements: ’).split() x_arr=[‘6’, ‘5’, ‘12’, ‘4’, ‘12’]
key = int(input(‘Enter key: ‘)) # key=12
|     | x   | count |
| --- | --- | ----- |
count = 0
0
| for x in x_arr: | ‘6’ | 0   |
| --------------- | --- | --- |
x=‘6’, x=‘5’, x=‘12’, x=‘4’, x=‘12’
|     | ‘5’ | 0   |
| --- | --- | --- |
if int(x) == key:
|     | ’12’ | 1   |
| --- | ---- | --- |
count = count + 1
|     | ‘4’ | 1   |
| --- | --- | --- |
if count > 0:
|     | ’12’ | 2   |
| --- | ---- | --- |
print(‘Count’, count)
else:
Enter elements: 6     5     12    4    12
print(‘Not found’)
Key: 12
Count 2

Counting Number of Occurrences (Program)
x_arr = input(‘Enter elements: ’).split() x_arr=[‘6’, ‘5’, ‘12’, ‘4’, ‘12’]
key = int(input(‘Enter key: ‘)) # key=7
|     | x   | count |
| --- | --- | ----- |
count = 0
0
| for x in x_arr: | ‘6’ | 0   |
| --------------- | --- | --- |
x=‘6’, x=‘5’, x=‘12’, x=‘4’, x=‘12’
|     | ‘5’ | 0   |
| --- | --- | --- |
if int(x) == key:
|     | ’12’ | 0   |
| --- | ---- | --- |
count = count + 1
|     | ‘4’ | 0   |
| --- | --- | --- |
if count > 0:
|     | ’12’ | 0   |
| --- | ---- | --- |
print(‘Count’, count)
else:
Enter elements: 6     5     12    4    12
print(‘Not found’)
Key: 7
Not found

Finding the Matched Elements (Problem)
▪ Given a list of values and a key, search for the key in the list and print the
locations of these matches. If not found then print “Not Found”.
▪ Example 1:
▪ Input: 6 5 12 4 12 and key=12
▪ Output: 2
4
▪ Example 2:
▪ Input: 6 5 12 4 12 and key=7
▪ Output: Not Found

Finding the Matched Elements(Algorithm)
1. Get the array of elements.
2. Get the key.
3. Set count=0.
4. Loop through the elements:
I. If current element equals the key, then display the index (location in array).
5. If the key is not found, then print ‘Not found’.

Finding the Matched Elements(Program)
x_arr = input(‘Enter elements: ’).split()
x_arr=[‘6’, ‘5’, ‘12’, ‘4’, ‘12’]
| key = int(input(‘Enter key: ‘)) | # key=12 | i   | x_arr[i] | count |
| ------------------------------- | -------- | --- | -------- | ----- |
0
count = 0
|     |     | 0   | ‘6’ | 0   |
| --- | --- | --- | --- | --- |
for i in range(len(x_arr)):
|     |     | 1   | ‘5’ | 0   |
| --- | --- | --- | --- | --- |
if int(x_arr[i]) == key:
|     |     | 2   | ’12’ | 1   |
| --- | --- | --- | ---- | --- |
|     |     | 3   | ‘4’  | 1   |
print(‘Found at’, i)
|     |     | 4   | ’12’ | 2   |
| --- | --- | --- | ---- | --- |
count = count + 1
Enter elements: 6     5     12    4    12
if count == 0:
Key: 12
print(‘Not found’)
Found at 2
Found at 4

Finding the Matched Elements(Program)
x_arr = input(‘Enter elements: ’).split()
x_arr=[‘6’, ‘5’, ‘12’, ‘4’, ‘12’]
key = int(input(‘Enter key: ‘)) # key=7
|     | i   | x_arr[i] | count |
| --- | --- | -------- | ----- |
count = 0
0
|     | 0   | ‘6’ | 0   |
| --- | --- | --- | --- |
for i in range(len(x_arr)):
|     | 1   | ‘5’ | 0   |
| --- | --- | --- | --- |
if int(x_arr[i]) == key:
|     | 2   | ‘12’ | 0   |
| --- | --- | ---- | --- |
print(‘Found at’, i)
|                   | 3   | ‘4’  | 0   |
| ----------------- | --- | ---- | --- |
| count = count + 1 | 4   | ‘12’ | 0   |
if count == 0:
Enter elements: 6     5     12    4    12
print(‘Not found’) Key: 7
Not found