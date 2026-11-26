CSCI 101: Introduction to Computer Science
Lecture 08: Functions

User-Defined vs Built-in Functions
Programmer-defined
Python's Built-in
fx = fact(x)
Y = math.sqrt(x)
What is in red called:
• Function input(s)
• Input(s) to function
rad = degree2rad(deg)
Y = math.ceil(x)
What is in black called:
• Function return(s)
• Function output(s)
deg = rad2degree(rad)
Y = math.exp(x)
d = dist(x1, y1, x2, y2)
Y = math.log(x, 10)

Why user/programmer-defined functions?
Using functions
# Calculate x!/y!
# Calculate x!/y!
fx = 1
fx = fact(x)
for i in range(1,x+1):
fy = fact(y)
fx = fx * i
Z = fx / fy
fy = 1
print(Z)
for i in range(1,y+1):
• Less errors
fy = fy * i
• Better code organization
• More readable code
• Reuse of my functions
Z = fx / fy
• Facilitate writing
print(Z)
powerful/longer programs

Simple Custom Functions
Definition: fact calculates the factorial of a number
Input: a number (x) Script
Output: factorial of x (fx)
fx = 1
Function body: for i in range(1, x+1):
fx = fx * i
Function
def fact(x):
# calculates the factorial of a number
fx = 1
for i in range(1, x+1):
fx = fx * i
return fx
What gets returned in place of the function call

How to call custom functions?
▪ Call from inside the same file
▪ Call from outside the file

How to call custom functions?
▪ Call from inside the same file
def fact(x):
fx = 1
for i in range(1, x+1):
fx = fx * i
return fx
N = int(input('Enter N'))
Step 1
print(fact(N))
Step 3 Step 2: Go execute the whole function and the return value
replaces the function call to print it.

How to call custom functions?
▪ Call from outside the file (both in the same folder)
Function saved in myfact.py
# Inside any other file or
def fact(x):
even another function
fx = 1
import myfact
for i in range(1, x+1):
fx = fx * i
N = int(input('Enter N'))
return fx
print(myfact.fact(N))

How to call custom functions?
▪ Call from outside the file (both in the same folder) BUT myfact has a
script too
Function saved in myfact.py
▪ Check if the file is run as script:
def fact(x):
fx = 1
for i in range(1, x+1):
# Inside any other file #
fx = fx * I
or even another function
return fx
import myfact
if __name__ == “__main__”:
N = int(input('Enter N'))
N = int(input('Enter N'))
print(myfact.fact(N))
fact(N)

Importing functions in other files
Either:
1. Import the whole module and before each call of any function, use
module_name.function_name
import math
print(math.cos(math.pi))
2. Import the needed functions only from the module, then use the
function name directly
from math import cos, pi
print(cos(pi))

How to call custom functions?
▪ Call from outside the file (both in the same folder)
Function saved in myfact.py
# Inside any other file or
def fact(x):
even another function
fx = 1
from myfact import fact
for i in range(1, x+1):
fx = fx * i
N = int(input('Enter N'))
return fx
print(fact(N))

Simple Custom Functions
def degree2rad(deg):
# degree2rad converts the input degree into radians
from math import pi
rad = deg * pi / 180
return rad
def distance(x1, y1, x2, y2):
# distance calculates the distance between two points (x1,y1) and
# (x2, y2)
from math import sqrt
dist = sqrt((x2-x1)**2+(y2-y1)**2)
return dist

Error Check Inputs
def correct_input(msg, low, high):
# correct_input prompt the user using msg for an input and
# error check to make sure it is >= low and <= high
x = float(input(msg))
while x < low or x > high:
x = float(input('Error! ' + msg))
return x
correct_input.py
>>> from correct_input import correct_input
>>> x=correct_input('Enter num:',0,10)
Enter num:-5
Error! Enter num:11 🡨 Terminal
Error! Enter num:4 (PyCharm)
>>> x
4.0

Custom Function with No Return
def draw_line(n, ch):
# draw line of length n using the character ch
if ch == '' or n == 0:
return # used to exit function
for i in range(n):
print(ch, end='')
print('')
draw_line.py
>>> from draw_line import draw_line
>>> draw_line (5, '*')
*****
>>> draw_line(5, '-x-')
🡨
-x--x--x--x--x-
Terminal
>>> draw_line (0, 'X')
>>>

Custom Function with no input
def get_positive_number():
# read positive number from the user
x = int(input('Enter positive number:'))
while x < 0:
x = int(input('Error!! Enter positive number:'))
return x
get_positive_number.py
>>> from get_positive_number import get_positive_number
>>> x = get_positive_number()
Enter positive number:-3
Error! Enter positive number:-5
🡨
Error! Enter positive number:5
Terminal
>>> x
5

Custom Function with more returns
def sort2(x, y):
# sort2 in descending order compares the two inputs and
# returns them sorted, larger first.
if x >= y:
large = x
small = y
else:
large = y
small = x
sort2.py
return large, small
>>> from sort2 import sort2 >>> from sort2 import sort2
>>> l, s = sort2(5,10) >>> a = sort2(5,10)
>>> l >>> a[0]
10 10
>>> s >>> a[1]
5 5

Custom (User-Defined) Functions
def fname(in_arg1, in_arg2, …):
▪ The word def is a keyword for define.
| fname is the name of the function |     |     |     |
| --------------------------------- | --- | --- | --- |
▪
| ▪ (in_arg1, in_arg2, …) |                                | is the input | argument list |
| ----------------------- | ------------------------------ | ------------ | ------------- |
| ▪ Outputs               | must be returned by the return |              | keyword       |
▪ return can be used to return at any point of time in the code
▪ break stops the execution of the for/while loop it is inside
| ▪ return | stops the execution of the function it is inside |     |     |
| -------- | ------------------------------------------------ | --- | --- |

Local Workspace
Function
Script
def fact(x):
w = int(input('Enter a number:'))
fx = 1
y = fact(w)
for i in range(1, x+1):
print(y)
fx = fx * i
return fx
Inside the script, fx, x, and i are not
Function workspace contains fx, x,
known here
and i
When a function reaches the end of execution (and returns the
output argument), the function space— local space—is deleted.

Script vs. Function
Script Function
▪ A script is executed line- ▪ A function has its own private
(local) function workspace that
byline just as if you are typing
does not interact with the
it into the Terminal
workspace of other functions
▪ The value of a variable in a
▪ If function arguments get
script is global which can be
changed inside the function:
seen inside the script as well
▪ Lists: if changed inside the
as any function. However,
function, get changed outside too
don't rely on that to skip
▪ Int/float/string: if changed inside
passing arguments.
the function, don't get changed
outside.

Lists as Function Arguments
def l_app(x):
x.append(3)
l = [1, 2]
l_app(l)
print(l) test_app.py
[1, 2, 3] 🡨 After running the file

Modular Programming
Write program that takes the student grade (out of 100) in Math, Science, and English and
prints 'Excellent' if greater than or equal 90%, 'Very Good' if greater than or equal 80%
and smaller than 90%, 'Good' if greater than or equal 70 and smaller than 80%, 'Fair' if
greater than or equal 60% and smaller than 70%,'Fail' if lower than 60%.
Sample Input/Output:
Enter Math grade from 0 to 100: 94
Enter Science grade from 0 to 100: 87
Enter English grade from 0 to 100: 77
You got Excellent in Math
You got Very Good in Science
You got Good in English

Modular Programming
Write program that takes the student grade (out of 100) in Math, Science, and English
m = correct_input('Enter math grade from 0 to 100: ',0,100)
s = correct_input('Enter science grade from 0 to 100: ',0,100)
e = correct_input('Enter english grade from 0 to 100: ',0,100)
and prints 'Excellent' if greater than or equal 90%, 'Very Good' if greater than or equal 80% and smaller than 90%,
'Good' if greater than or equal 70 and smaller than 80%, 'Fair' if greater than or equal 60% and smaller than
70%,'Fail' if lower than 60%.
mr = grade2rank(m)
#A function to convert grade numeric to alphanumeric
sr = grade2rank(s)
er = grade2rank(e)
print(f'You got {mr} in Math')
print(f'You got {sr} in Science')
print(f'You got {er} in English')

Function: grade2rank
def grade2rank(x):
# calculate the corresponding rank of the grade x
if x >= 90:
r = 'Excellent'
elif x >= 80:
r = 'Very Good'
elif x >= 70:
r = 'Good'
elif x >= 60:
r = 'Fair'
else:
r = 'Fail'
return r

Use Functions for Clean and Organized Code (Modular Programs)
from correct_input import correct_input
from grade2rank import grade2rank
m=correct_input('Enter math grade from 0 to 100: ',0,100)
s=correct_input('Enter science grade from 0 to 100: ',0,100)
e=correct_input('Enter english grade from 0 to 100: ',0,100)
Main
program
mr = grade2rank(m)
sr = grade2rank(s)
er = grade2rank(e)
correct_input grade2rank
print(f'You got {mr} in Math')
print(f'You got {sr} in Science')
print(f'You got {er} in English')
print

Modularity
▪ How do you solve a big/complex problem?
▪ Divide it into small tasks and solve each task.
▪ Then combine these solutions.
Main
T2
T1
T2b
T2a
T1a T1b
Divide and Conquer
T2b1 T2b2
25

Best Practice
▪ A module should be dedicated to one task
▪ Flexibility is provided by input/output parameters
▪ General purpose modules need:
▪ Description of input/output parameters
▪ Meaningful error messages so that user understands the problem
▪ Organization takes experience
▪ Goal is not to maximize the number of python-files
▪ Organization will evolve on complex projects