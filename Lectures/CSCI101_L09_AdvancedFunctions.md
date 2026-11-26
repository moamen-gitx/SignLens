CSCI 101: Introduction to Computer Science

Lecture 10: Advanced Functions

Agenda

▪ Recall: User-defined functions

▪ Function calling others

▪ Recursion

▪ More built-in functions

Simple Custom Functions

Definition: fact calculates the factorial of a number

Input: a number (x)

Output: factorial of x (fx)

Function body:

Function

def fact(x):

Script

fx = 1
for i in range(1, x+1):

fx = fx * i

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

N = int(input(‘Enter N’))
print(fact(N))

Step 1

Step 3

Step 2: Go execute the whole function and the return value
replaces the function call to print it.

How to call custom functions?

▪ Call from outside the file (both in same folder) BUT myfact has a

script too

Function saved in myfact.py

▪ Check if the file is run as script: def fact(x):

# Inside any other file #
or even another function
import myfact

N = int(input(‘Enter N’))
print(myfact.fact(N))

fx = 1
for i in range(1, x+1):

fx = fx * I

return fx

if __name__ == “__main__”:

N = int(input(‘Enter N’))
fact(N)

Functions Calling Others

def foo(x):

print(x)

N = 4
foo(N)

Step 3: Start foo(4), x=4
Step 4: print(4)

Step 1: N=4

Step 2: Call foo(4)

Functions Calling Others

def foo(x):
bar(x)
print(x)

def bar(y):
y += 1
print(y)

N = 4
foo(N)

Step 3: Start foo(4), x=4
Step 4: bar(4)
Step 8: print(4)

Step 5: Start bar(4), y=4
Step 6: y=5
Step 7: print(5)

Step 1: N=4

Step 2: Call foo(4)

Recursion

▪ What will happen with the following?

def foo(x):

print(x)
foo(x+1)

N = 1
foo(N)

foo(1): print(1), foo(2)
foo(2): print(2), foo(3)
foo(3): print(3), foo(4)
…

Somethings must stop it!!

foo(10): Oh I reached 10, enough!! Let’s go back.

▪ A function calling itself is called recursion

Recursion

▪ What will happen with the following?

def foo(x):

if x == 10:
return

print(x)
foo(x+1)

N = 1
foo(N)

foo(1): print(1), foo(2)
foo(2): print(2), foo(3)
foo(3): print(3), foo(4)
…

Somethings must stop it!!

Output:
1
2
3
4
5
6
7
8
9

foo(10): Oh I reached 10, enough!! Let’s go back.

▪ A function calling itself is called recursion

Recursion: Factorial

▪ 3! = 3 × 2! = 3 × 2 × 1! = 3 × 2 × 1

▪ fact(3) = 3 * fact(2) = 3 * 2 * fact(1) = 3 * 2 * 1

def fact(N):

if N == 1:

return 1
return N*fact(N-1)

fact(3)

Factorial: Step-by-Step

def fact(3):

if 3 == 1:  (X)

…

return 3*fact(2)

def fact(3):

if 3 == 1:  (X)

…
return 3*2

def fact(2):

def fact(2):

if 2 == 1:  (X)

…

return 2*fact(1)

if 2 == 1:  (X)

…
return 2*1

def fact(1):

if 1 == 1:  (True)
return 1

More Built-in Functions

>>> abs(-3)

3

>>> sum([1, 2, 3])

6

>>> min([1, 2, 3])

1

>>> max([1, 2, 3])

3

More Built-in Functions

>>> all([True, True, True])

True

>>> all([1, 1, 1])

True

>>> all([1, 0, 1])

False

>>> any([1, 0, 0])

True

>>> any([0, 0, 0])

False

Hints

>>> x = [1, -1, 2, -2, 3, -3]

>>> print(x[0:2])

[1, -1]

>>> print(x[0:4:2])

[1, 2]

>>> print([a > 0 for a in x])

[True, False, True, False, True, False]

>>> print([a*(a > 0) for a in x])

[1, 0, 2, 0, 3, 0]

Hints

>>> x = [1, -1, 2, -2, 3, -3]

Sum positive numbers?

>>> sum([a*(a > 0) for a in x])

6

Is there any negative number?

>>> any([a < 0 for a in x])

True

Check for Valid List

def get_positive_list():

lt = input('Enter list: ').split()

lt = [int(x) for x in lt]

while any([x < 0 for x in lt]):

lt = input('Enter list: ').split()

lt = [int(x) for x in lt]

return lt

Check for Valid List

def input_int_list():

lt = input('Enter list: ').split()

lt = [int(x) for x in lt]

return lt

def get_positive_list():

lt = input_int_list()

while any([x < 0 for x in lt]):

lt = input_int_list()

return lt

