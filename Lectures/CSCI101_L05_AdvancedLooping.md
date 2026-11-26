CSCI 101: Introduction to Computer Science
Lecture 05: Advanced Looping

Agenda
▪ Review on for loop
▪ while loop
▪ Nested loops

Review: for loop
Iteration counter Last counter value to stop before
First counter value
Step value
(optional)
for i in range(1, 6, 1):
X=int(input('Enter num1: '))
Y=int(input('Enter num2: '))
if X > Y:
print(X)
else:
print(Y)

while Loop
▪ While loops have the following form:
while expression:
...
Code Block
...
...
▪ As long as expression evaluates to true, the Code Block is re-executed
▪ If expression evaluates to false, execution continues after the while loop (Code Block is not re-
executed)
▪ Similar to if-statement but keeps iterating till the expression is false.

while Loop Example
x = int(input('Enter grade: '))
while x < 0 or x > 100:
x = int(input('Error! enter grade: '))
print('Finally, you entered a valid grade. Thank you')
Enter grade: -7
Error! enter grade: 110
Error! enter grade: 70
Finally, you entered a valid grade. Thank You

What do these programs do?
N = int(input('Enter a number:')) f = 1
f = 1 i = 1
i = 1 while f < 10000:
while i < N: i = i + 1
i = i + 1 f = f * i
f = f * i print(i-1)
print(f)

Repeating a program unknown number of times
F = 'y'
# initialize F so the loop condition is true in the first time
while F == 'y':
X = int(input('Enter num1:'))
Y = int(input('Enter num2:'))
if X > Y:
print(X)
else:
print(Y)
F = input('do you want to continue (y/n)?')

Nested Loop Example
for i in range(1, 3): i = 1
#i=1,2
j = 1
print('i =', i)
j = 2
j = 3
for j in range(1, 4):
#j=1,2,3
------
print('j =', j)
i = 2
j = 1
print('------') j = 2
j = 3
------

What is the output of this program?
Enter a number: 3
N = int(input('Enter a number: '))
i = 1
j = 1
for i in range(1, N+1):
#i=1,..,N
j = 2
print('i =', i)
j = 3
----
for j in range(i, N+1):
#j=i,..,N
i = 2
print('j =', j)
j = 2
j = 3
print('------')
----
i = 3
j = 3
----

Nested Loops
for i in range(L):
#i=0,..,L-1
for j in range(M):
#j=0,..,M-1
for k in range(N):
#k=0,..,N-1
…
# statements here will be executed L*M*N times

Nested Loop Example
for i in range(1, 5):
j=1   2    3   4
for j in range(1, 5):
| i=1 | * * | * * | 1   |
| --- | --- | --- | --- |
print('*', end='')
2
|     | * * | * * | 2   |
| --- | --- | --- | --- |
3
|     | * * | * * | 3   |
| --- | --- | --- | --- |
print(i)
4
|     | * * | * * | 4   |
| --- | --- | --- | --- |
Tells print function to end with empty string '' instead of newline, you can pass whatever you want here.

break
▪ In some cases, it might be needed to break and exit from a while/for
loop.
▪ Typically, there is an if statement that tests a condition whether
we are done with the loop or not yet. When the condition is true, the
loop is stopped.
N = int(input('Enter number to find its square root: '))
for i in range(1, N):
if i**2 == N:
print('Square root of', N, 'is', i)
break

Counting Duplicate Elements
X = input('Enter an array:').split()
for i in range(len(X)):
X[i] = int(X[i]) # convert every element in X to int
c = 0
for i in range(len(X)):
for j in range(i+1, len(X)):
if X[i] == X[j]: # compare elements with each other
c = c + 1
break # exit inner most loop
if c > 0:
1 2 4 1 2
print(c)
else:
print('No duplicates')
Enter an array: 1 2 4 1 2
2

Removing Duplicate Elements
X = input('Enter an array:').split()
for i in range(len(X)):
X[i] = int(X[i]) # convert every element in X to int
Y = [] # index for the array Y
for i in range(len(X)):
c = 0
for j in range(i+1, len(X)):
if X[i] == X[j]: # compare each element and the next one
c = c + 1
break # exit inner most loop
if c == 0: # if no duplicate, then store it in Y
Y.append(X[i]) # Append to array Y
print(Y)
Enter an array: 1 2 4 1 2
[4, 1, 2]

Removing Duplicate Elements
X = input('Enter an array:').split()
for i in range(len(X)):
X[i] = int(X[i]) # convert every element in X to int
Y = [] # index for the array Y
for a in X:
if a not in Y:
Y.append(a)
print(Y)
Enter an array: 1 2 4 1 2
[1, 2, 4]