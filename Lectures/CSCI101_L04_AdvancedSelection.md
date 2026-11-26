CSCI 101: Introduction to Computer Science
Lecture 04: Advanced Selection

Agenda
▪ Flowchart
▪ If-else statement
▪ Nested if-else statements
▪ If-elif-else statement
▪ Operators precedence

Flowchart: Control Structures
▪ The algorithm and flowchart, classified to the three types of control
structures:
▪ Sequence: sequence of statements place one after the other the one
above or before another gets executed first.
▪ Branching (Selection): a binary decision based on some condition.
▪ If the condition is true, one of the two branches is explored;
▪ If the condition is false, the other alternative is taken. IF-Then
▪ Looping (Repetition): allows a statement or a sequence of statements to
be repeatedly executed based on some loop condition. While, For loops
▪ You must ensure that the condition for the termination of the looping must be
satisfied after some finite number of iterations, otherwise it ends up as an infinite
loop.

Flowchart: Control Structures
Flowcharts Symbols:
▪ Sequence: sequence of statements is usually contained in the
rectangular process box.
▪ Branching (Selection): the diamond-shaped decision box.
▪ A back arrow hints the presence of a loop.

Flowchart Symbols
Symbol Name Function
Process Indicates any type of internal operation inside the processor or memory
Used for any input/output (I/O) operation. Indicates the computer is to obtain data or
Input/output
output result
Decision Used to ask a question that can be answered in a binary format (Yes/No, True/False
Allows the flowchart to be drawn without intersecting lines or without a reverse flow.
Connector
They are a usually labeled with capital letters (A, B, AA) to show matching jump points.
Predefined
Used to invoke a subroutine or an interrupt program
Process
Terminal Indicates the starting or ending or a program.
Flow Lines Shows the direction of flow

General Rules for Flowcharts
▪ All boxes of the flowchart are connected with arrows.(Not lines)
▪ Flowchart symbols have one entry point on the top of the symbol ONLY. The exit point for
all flowchart symbols is on the bottom except for the Decision symbol.
▪ The decision symbol has two exit points.
▪ Connectors are used to connect breaks in the flowchart.
▪ Subroutines and interrupt programs have their own and independent flowcharts.
▪ All flow charts start with a terminal or predefined process (for interrupt programs or
subroutines) symbol.
▪ All flowcharts end with a terminal.

Flowcharts: Example
▪ Write an algorithm using flowcharts to compute the area of a circle.
Start
Read R
Area = 3.14 * R * R
Print Area
End

Branching and Looping: Example
▪ Write an algorithm using flowcharts to print even numbers between 0
and less than 100.
Start
1. Start
2. Set I = 0
3. Print I
4. Set I = I + 2
5. If (I <= 98) then go to line 3
Write I
6. End
Yes
End

Branching and Looping: Example
▪ Write an algorithm using flowcharts to find the sum of the first 50
counting numbers.
Start
SUM = 0
N = 0
N=N+1
SUM = SUM +N
Is N=50
Yes
Print SUM
End

If-Else Statement
if condition:
# do this part if condition is True
else:
# do this part if the condition is False
Condition (use relational operators):
>, <, >=, <=, ==, !=, <>
Logical operators:
and, or, not

Python Specific Conditions
▪ Some languages can have extra support for advanced conditions
▪ Check if an element exists inside a sequence
x = 3
l = [1, 2, 3]
if x in l:
print(‘Found x’)
if 4 not in [1, 2]:
print(‘4 not inside list’)
c = ‘a’
if c in ‘aeiou’:
print(‘Found a vowel’)

Print How Two Numbers are Sorted (Asc or Desc)
X = int(input(‘Enter num1: ’)) What about three cases:
Asc
Y = int(input(‘Enter num2: ’))
Desc
if X > Y:
Equal
print(‘Desc’)
I will need to add one more
else:
if statement
print(‘Asc’)

Print How Two Numbers are Sorted (Asc, Desc or Equal)
X = int(input(‘Enter num1: ’))
Y = int(input(‘Enter num2: ’)) ? Try
• 1, 2
if X > Y:
• 3, 2
print(‘Desc’)
• 2, 2
else:
if X < Y:
print(‘Asc’)
else:
print(‘Equal’)

Nested If-Else Statement
if condition1:
# do this part if condition1 is true
if condition2:
# do this part if both conditions are true
else:
# do this part if condition1 is true but condition2 is false
else:
# do this part if the condition1 is false
if condition3:
# do this part if condition1 is false but condition3 is true
else:
# do this part if both conditions are false

Branching Example
If
True
Condition1
False
If
If
Condition2
Condition3
True True
False
False
Statement4 Statement3 Statement2 Statement1
endif3 endif2
endif1

Print How Three Numbers are Sorted (Algorithm)
Given X, Y, Z print if they are sorted Ascending, descending or not sorted:
▪ 1, 2, 3 are sorted Asc
▪ 3, 2, 1 Desc
▪ 2,1,3 not sorted
1. Get number1 as X
2. Get number2 as Y
3. Get number3 as Z
4. If X > Y > Z
Print ‘Desc’
Otherwise
if X<Y<Z
Print ‘Asc’
Otherwise
Print ‘Not Sorted’

Print How Three Numbers are Sorted
(Problem & Algorithm)
| 1. Get number1 as X | →   | X = int(input(‘Enter num1:’)) |
| ------------------- | --- | ----------------------------- |
| 2. Get number2 as Y | →   | Y = int(input(‘Enter num2:’)) |
| 3. Get number3 as Z | →   | Z = int(input(‘Enter num3:’)) |
| 4. If X > Y > Z     | →   | if X > Y and Y > Z:           |
Print ‘Desc’ print(‘Desc’)
Otherwise  else:
If X < Y < Z if X < Y and Y < Z:
Print ‘Asc’ print(‘Asc’)
Otherwise else:
Print ‘Not Sorted’ print(‘Not sorted’)

Print How Three Numbers are Sorted
(Program and Testing)
X = int(input(‘Enter num1:’))
?
Y = int(input(‘Enter num2:’)) Try
Z = int(input(‘Enter num3:’))
• 1, 2, 3
• 3, 2, 1
if X > Y and Y > Z:
• 2, 1, 3
print(‘Desc’)
else:
if X < Y and Y < Z:
print(‘Asc’)
else:
print(‘Not sorted’)

Special Nested If statement
if cond1:
# do this part if cond1=true
else:
if cond2:
# do this part if cond1=false but cond2=true
else:
if cond3:
# do this part if cond1=false, cond2=false but cond3=true
else:
# do this part if all conditions are false

If-Elif-Else statement
if cond1:
# do this part if cond1=true
elif cond2:
# do this part if cond1=false but cond2=true
elif cond3:
# do this part if cond1=false, cond2=false but cond3=true
else:
# do this part if all conditions are false

Print How Three Numbers are Sorted
(Using If-Elif-Else)
1. Get number1 as X X = int(input(‘Enter num1:’))
2. Get number2 as Y Y = int(input(‘Enter num2:’))
3. Get number3 as Z
Z = int(input(‘Enter num3:’))
4. If X > Y > Z ? What about:
if X > Y and Y > Z:
Print ‘Desc’
• 2, 2, 1
print(‘Desc’)
Otherwise
elif X < Y and Y < Z: • 2, 1, 1
If X < Y < Z
print(‘Asc’) • 1, 2, 2
Print ‘Asc’
else:
Otherwise • 1, 1, 2
Print ‘Not Sorted’ print(‘Not sorted’)
• 2, 2, 2

Print How Three Numbers are Sorted
(Extended Case)
X = int(input(‘Enter num1:’))
? What about:
Y = int(input(‘Enter num2:’))
• 2, 2, 1
Z = int(input(‘Enter num3:’))
• 2, 1, 1
if (X >= Y and Y > Z) or (X > Y and Y >= Z): • 1, 2, 2
print(‘Desc’)
• 1, 1, 2
elif (X < Y and Y <= Z) or (X <= Y and Y < Z):
• 2, 2, 2
print(‘Asc’)
else:
print(‘Not sorted’)

What does this program do?
import math
print(‘1.Square’)
print(‘2.Circle’)
s = int(input(‘Select a shape (1-2): ’))
if s == 1:
print(‘Calculating area of a square’)
l = int(input(‘Enter length: ’))
a = l**2
print(a)
elif s == 2:
print(‘Calculating area of a circle’)
r = int(input(‘Enter radius: ’))
a = math.pi*(r**2)
print(a)
else:
print(‘Select only from the range (1-2)‘)
- Add more shapes
?
- Make the program to repeat itself N times

Operators Precedence
1. ( ) Parentheses (inner to outermost)
2. ** Exponentiation
3. - Negation (Example: -2)
4. *, /, //, % Multiplication, division, floor division and modulus
5. +, - Addition and subtraction
6. <, >, <=, >=, ==, !=, in, not in,
7. not Not (Example: not x > 4)
8. and And
9. or Or
10.= Assignment

Operators Precedence (Summary)
1. Parenthesis are evaluated inner to outermost
2. Unary Operators are evaluated (** then -)
▪ Try -2**2
3. Same operators or operators with same priority are evaluated from left
to right
▪ 2 + 2 + 3, order?
▪ 2 + 2 – 3, order?

Evaluating Arithmetic Operations Examples
What the results would be for the following expressions (do it by hand then
test it on Python):
1. a = 5 + 5 / 10 → = 5 + 0.5 = 5.5
2. a = ( 5 + 5 ) / 10 → = 10 / 10 = 1
3. a = 5 + 5 / 10 * 2 → = 5 + 0.5 * 2 = 5 + 1 = 6
4. a = 5 + 5 / (10 * 2) → = 5 + 5 / 20 = 5 + 0.25 = 5.25
5. a = ((5+5)/((3+2)*2)) → = ((5+5)/(5*2)) = (10/10) = 1
Etter/Ingber

Arithmetic/Logical Operations: Examples
Write the operations’ order of the following expressions:
1. Z = x + y * 3 / x**2 → **, *, /, +, =
2. Z = (x + y) * 3 / x**2 → +, **, *, /, =
3. Z = x + y * (3 / x)**2 → /, **, *, +, =
4. x – 2 > y + 3 and x * 2 < y**3 or x * y > 1
5. (x – 2 > y + 3 and x * 2 < y**3) or ( x * y < 1 or x < y)

Arithmetic Operations Examples
Write the Python expression to evaluate the following equations
| 2   |     | 2   |     |
| --- | --- | --- | --- |
| 𝑥   | + 𝑦 |     |     |
a = x**2 + y**2/3*z
𝑎 =
a = (x**2 + y**2)/3*z
3𝑧
a = (x**2 + y**2)/(3*z)
a = 3x + 4yz+5/x+y
| 3𝑥  | + 4𝑦𝑧 | + 5 |     |
| --- | ----- | --- | --- |
a = 3*x + 4*y*z+5/x+y
𝑎 =
|     | 𝑥 + | 𝑦   | a = (3*x + 4*y*z+5)/(x+y) |
| --- | --- | --- | ------------------------- |
2
| (2𝑥 | + 3𝑦) |     |     |
| --- | ----- | --- | --- |
𝑎 =
| 3𝑧  | +   | 5   |     |
| --- | --- | --- | --- |