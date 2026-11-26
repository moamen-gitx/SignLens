CSCI 101: Introduction to Computer Science
Lecture 02: Selection and Looping

Agenda
▪ Review
▪ Program control
▪ ‘if-else’ statement
▪ Relational and logical operators
▪ Logical expressions
▪ ‘for’ loop statement

How to write a software program?
1. Read the problem statement, and identify
▪ The input and its range
▪ The output
▪ The relationship between the input and the output (how to compute the
output) [Comprehend]
2. Write your thoughts as a sequence of steps. [Algorithm]
3. Convert these steps to Code. [Program]
4. Test your code and compare your program result against a human
result. [Testing]

Calculate Area of a Rectangle
(Problem to Algorithm)
▪ How a computer can solve this problem?
▪ I get the values of the height and the
→ Get height as h
width from you and I store them in my → Get width as w
memory.
▪ Then I multiply them in my brain and
→ Calculate area = h*w
store the result in my memory
▪ And inform you about the resultant value. → Print area

Program Control
▪ How to control the flow of the program?
▪ To executes some statements and not the others based on the input data.
▪ To make the program takes decision
▪ How to make some statements executed several times.

Print the Maximum of Two Numbers
(Algorithm → Program)
| 1. Get number1 as X       | →   | X = int(input(‘Enter num1: ’)) |
| ------------------------- | --- | ------------------------------ |
| 2. Get number2 as Y       | →   | Y = int(input(‘Enter num2: ’)) |
| 3. If X > Y               | →   | if X > Y:                      |
print X print(X)
Otherwise else:
print Y print(Y)

Print the Maximum of Two Numbers
(Program and Testing)
8
#printmax.py X
Inside Windows cmd or
Linux shell
X = int(input(‘Enter num1: ’)) 3
Y
>>python printmax.py
Y = int(input(‘Enter num2: ’))
Enter num1: 8
if X > Y:
Enter num2: 3
print(X)
8
else: 5
X
print(Y)
10
Y
>> python printmax.py
Enter num1: 5
Enter num2: 10
10

Print Two Numbers in Ascending Order
(Algorithm → Program)
| 1. Get number1 as X      | →   |     |
| ------------------------ | --- | --- |
X = int(input(‘Enter num1: ’))
| 2. Get number2 as Y | →   | Y = int(input(‘Enter num2: ’)) |
| ------------------- | --- | ------------------------------ |
| 3. If X < Y         | →   |                                |
if X < Y:
display X,Y print(X, Y)
Otherwise
else:
display Y, X print(Y, X)

Print Two Numbers in Ascending Order
(Program and Testing)
# order2.py
5
>>python order2 X
X = int(input(‘Enter num1: ’))
10
Y = int(input(‘Enter num2: ’)) Enter num1: 5 Y
if X < Y: Enter num2: 10
print(X, Y)
5 10
else:
print(Y, X)
>>python order2
X 8
Enter num1: 8
Y
3
Enter num2: 3
3 8

If-else Statement
if condition:
# do this part if condition is True
else:
# do this part if the condition is False
Condition (use relational operators):
>, <, >=, <=, ==, !=, <>
▪ Never forget the colon ‘:’ after if/else

What is the difference?
X = int(input(‘Enter num1: ’)) X = int(input(‘Enter num1: ’))
Y = int(input(‘Enter num2: ’)) Y = int(input(‘Enter num2: ’))
if X < Y: if X < Y:
print(X, Y) print(X, Y)
else: else:
print(Y, X) print(Y, X)
print(‘Done’) print(‘Done’)
Indentation is what differentiates between what is under if/else from what is
not

If-else Statement
if condition:
# do this part if condition is True
else:
# do this part if the condition is False
▪ Indentation (empty space):
▪ Can be either 1 tab or fixed-number of spaces
▪ Must be the same (either tabs or spaces) throughout the file
▪ Indentation is done for each level

Relational Operators
▪ Relational operators test the Relationship between two operands
(which can be expressions)
▪ They are a “Truth Statement”, and resolve to either True (1) or False
(0)
Operator Operation
== Equal to
!= or <> Not equal to
> Greater than
>= Greater than or equal to
< Less than
<= Less than or equal to

Logical Operators
▪ Relational operators are binary operators so they can have only two
operands
▪ To have a more complicated condition, we need to use logical operators
▪ Logical Operators can combine “truth statements” together in helpful ways.
(and, or, not)
|       | Inputs |       | and   |     | or     | not   |
| ----- | ------ | ----- | ----- | --- | ------ | ----- |
| A     |        | B     | A and | B   | A or B | not A |
| False |        | False | False |     | False  | True  |
| False |        | True  | False |     | True   | True  |
| True  |        | False | False |     | True   | False |
| True  |        | True  | True  |     | True   | False |

Logical Expressions Examples
Write the if condition for the following cases:
1. Check if x > y > z
→
if x > y and y > z:
2. Check if x is greater than y or less than or equals to z
→
if x > y or x <= z:
3. Check if x does not equal y but equals z
→ if x != y and x == z:
4. Check if x is even
→ if x % 2 == 0:

Repeat a Program N times
Iteration counter Last counter value to stop before
First counter value
Step value
(optional)
for i in range(1, 6, 1):
X=int(input(‘Enter num1: ’))
Y=int(input(‘Enter num2: ’))
if X > Y:
print(X)
else:
print(Y)

Try it in Python
for i in range(1, 6, 1):
i
X = int(input(‘Enter num1: ’))
X
Y = int(input(‘Enter num2: ’))
Y
if X > Y:
print(X)
else:
print(Y)
How many times these loops will run:
?
for i in range(1, 11, 2): for z in range(10, 21, 2):
for a in range(10, 0, -2): for x in range(1,11):

Calculate Sum from 1 to N (Program)
N = int(input(‘Enter a number:’))
| N   | i   | sum |
| --- | --- | --- |
| 5   |     | 0   |
sum = 0
|     | 1   | 1   |
| --- | --- | --- |
for i in range(1, N+1):
|     | 2   | 3   |
| --- | --- | --- |
|     | 3   | 6   |
sum = sum + i
|     | 4   | 10  |
| --- | --- | --- |
print(sum)
|     | 5   | 15  |
| --- | --- | --- |
?
How to sum only even numbers

Calculate Factorial of a Number N (Program)
| N = int(input(‘Enter a number:’)) | N   | i   | f   |
| --------------------------------- | --- | --- | --- |
|                                   | 5   |     | 1   |
f = 1
|     |     | 1   | 1   |
| --- | --- | --- | --- |
for i in range(1, N+1):
|     |     | 2   | 2   |
| --- | --- | --- | --- |
|     |     | 3   | 6   |
f = f * i
|     |     | 4   | 24  |
| --- | --- | --- | --- |
print(f)
|     |     | 5   | 120 |
| --- | --- | --- | --- |

What does this program do?
N = int(input(‘Enter a number:’))
| N   | i   | x   | sum |
| --- | --- | --- | --- |
| 5   |     |     | 0   |
sum = 0
|     | 1   | 3   | 3   |
| --- | --- | --- | --- |
for i in range(1, N+1):
|     | 2   | 5   | 8   |
| --- | --- | --- | --- |
|     | 3   | 0   | 8   |
x = int(input(‘Enter a value’))
|     | 4   | -2  | 6   |
| --- | --- | --- | --- |
sum = sum + x
|     | 5   | 1   | 7   |
| --- | --- | --- | --- |
print(sum)
?
How to compute the average of N numbers

Sum Only Positive Numbers?
N = int(input(‘Enter a number:’))
| N   | i   | x   | sum |
| --- | --- | --- | --- |
| 5   |     |     | 0   |
sum = 0
|     | 1   | 3   | 3   |
| --- | --- | --- | --- |
for i in range(1, N+1):
|     | 2   | 5   | 8   |
| --- | --- | --- | --- |
|     | 3   | -3  | 8   |
x = int(input(‘Enter a value’))
|     | 4   | -2  | 8   |
| --- | --- | --- | --- |
if x > 0:
|     | 5   | 1   | 9   |
| --- | --- | --- | --- |
sum = sum + x
print(sum)
▪ What is the output if 1 tab is inserted before print(sum)?
▪ What is the output if 2 tabs is inserted before print(sum)?

Sum and Average positive numbers?
N = int(input(‘Enter a number: ’))
|     | N i | x sum | c   |
| --- | --- | ----- | --- |
sum = 0
|       | 5   | 0   | 0   |
| ----- | --- | --- | --- |
| c = 0 | 1   | 3 3 | 1   |
|       | 2   | 5 8 | 2   |
for i in range(1, N+1):
|     | 3   | -3 8 | 2   |
| --- | --- | ---- | --- |
x = int(input(‘Enter a value: ’))
|     | 4   | -2 8 | 2   |
| --- | --- | ---- | --- |
|     | 5   | 1 9  | 3   |
if x > 0:
sum = sum + x
c = c + 1
avg = sum / c
c is used to count positive numbers
print(sum)
print(avg)

Sum and Average positive numbers?
N = int(input(‘Enter a number: ’))
|     | N i | x sum | c   |
| --- | --- | ----- | --- |
sum = 0
|       | 5   | 0   | 0   |
| ----- | --- | --- | --- |
| c = 0 | 0   | 3 3 | 1   |
|       | 1   | 5 8 | 2   |
for i in range(0, N):
|     | 2   | -3 8 | 2   |
| --- | --- | ---- | --- |
x = int(input(‘Enter a value: ’))
|     | 3   | -2 8 | 2   |
| --- | --- | ---- | --- |
|     | 4   | 1 9  | 3   |
if x > 0:
sum = sum + x
N-1
c = c + 1
avg = sum / c
print(sum)
print(avg)

Sum and Average positive numbers?
N = int(input(‘Enter a number: ’))
|     | N i | x sum | c   |
| --- | --- | ----- | --- |
sum = 0
|       | 5   | 0   | 0   |
| ----- | --- | --- | --- |
| c = 0 | 0   | 3 3 | 1   |
|       | 1   | 5 8 | 2   |
for i in range(N):
|     | 2   | -3 8 | 2   |
| --- | --- | ---- | --- |
x = int(input(‘Enter a value: ’))
|     | 3   | -2 8 | 2   |
| --- | --- | ---- | --- |
|     | 4   | 1 9  | 3   |
if x > 0:
sum = sum + x
N-1
c = c + 1
avg = sum / c
print(sum)
print(avg)