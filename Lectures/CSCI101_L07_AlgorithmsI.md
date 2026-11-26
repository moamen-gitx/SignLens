CSCI 101: Introduction to Computer Science
Lecture 07: Algorithms I

Agenda
▪ Multiplication table
▪ Sorting
▪ Practice problems

Displaying the Multiplication Table
for i in range(1, 6):
1 2 3 4 5
for j in range(1, 6):
2 4 6 8 10
print(‘%-8d’ % (i*j), end=‘’)
3 6 9 12 15
print(‘’)
4 8 12 16 20
5 10 15 20 25

Displaying a Modified Multiplication Table
for i in range(1, 6): 1 2 3 4 5
for j in range(i, 6): 4 6 8 10
9 12 15
print(‘%-8d’ % (i*j), end=‘’)
16 20
print(‘’)
25

What is the output of this program?
N = int(input(‘Enter a number:’))
Enter a number: 5
for i in range(N):
*
for j in range(i+1): **
***
print(‘*’, end=‘’)
****
print(‘’)
*****

Sorting
▪ Given a list of N integer values, sort them in an ascending order.
for i in range(1, N+1): 5
for j in range(i+1, N+1):
4
if A[i] > A[j]:
2
# Swap A[i] and A[j]
1
6

Array Sorting
| X = input(‘Enter an array:’).split() |     |     | i = 0 |     |     |     |
| ------------------------------------ | --- | --- | ----- | --- | --- | --- |
J =   1    2     3      4
X = [int(X[i]) for i in range(len(X))]
| for i in range(len(X)): |     |     | 5   | 4   | 2   | 1 1 |
| ----------------------- | --- | --- | --- | --- | --- | --- |
|                         |     |     | 4   | 5   | 5   | 5 5 |
for j in range(i+1, len(X)):
|     | if X[i] > X[j]: |     | 2   | 2   | 4   | 4 4 |
| --- | --------------- | --- | --- | --- | --- | --- |
|     |                 |     | 1   | 1   | 1   | 2 2 |
t = X[i]
|     |     | X[i] = X[j] | 6   | 6   | 6   | 6 6 |
| --- | --- | ----------- | --- | --- | --- | --- |
X[j] = t
Swapping values
print(X)
Enter an array: 5  4  2  1  6
[1, 2, 4, 5, 6]

Practice Problems

Problem 1
Write a program that reads a number N from the user and prints an
array containing the numbers (from 1 to N) that are multiples of 3 or 5
Also print their sum.
Input/Output Sample:
Enter number: 10
The array that has multiples of 3 or 5 = 3 5 6 9 10
The sum of the multiples of 3 or 5 = 33

Problem 2
N children at a party eat scoops of ice cream, write a program to calculate how many
scoops of ice cream do they eat altogether and who eats more, if the user enters a
negative number, the program asks the user to re-enter the number.
Input/Output Sample:
Enter the number of children: 4
Enter number of scoops/ child: 1
Enter number of scoops/ child: -2
Error! Enter Positive Number: 4
Enter number of scoops/ child: 5
Enter number of scoops/ child: 3
Number of ice cream scoops all children ate: 13
Child ate more ice scoops: 3

Problem 3
In train station, the price of ticket depends on the destination distance.
There is a 20% discount for prices > 160, 5% for prices < 100 and 10% for
any other prices.
Write a script to print final price for each station.
The program can be executed 3 times.
Input/Output Sample:
Enter tickets price/station: 150 210 50 75 80 170
Discounted prices are:
135.00 159.00 47.50 71.25 76.00 136.00

Problem 4
▪
| 5   | 4 9  | 6   | 3 2   |
| --- | ---- | --- | ----- |
| 5   | 9 14 | 11  | 8 7   |
| 4   | 13   | 10  | 7 6   |
| 9   |      | 15  | 12 11 |
| 6   |      |     | 9 8   |
| 3   |      |     | 5     |
2

Problem 5
Given a string containing letters and numbers. Find the longest consecutive
number inside the string S. Solve first using two nested loops, then using one
loop only.
Input / Output Sample:
Enter string: abc421mwe72811ko231
Longest number is: 72811