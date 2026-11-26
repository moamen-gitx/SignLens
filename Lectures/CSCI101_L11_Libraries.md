CSCI 101: Introduction to Computer Science
Lecture 11: Libraries
NumPy, Pandas, and Matplot

Agenda
▪
Introduction: The importance of Python libraries
▪
NumPy
▪
Pandas
▪
Matplot
▪
How they work together ?

Introduction
▪
Python is a powerful language for data science, artificial intelligence, and scientific
computing, thanks to its rich ecosystem of libraries.
▪
Three of the most important libraries are:
➢
NumPy: For numerical computing and handling arrays of data (lists).
➢
Pandas: For data manipulation and analysis, especially with tabular data.
➢
Matplotlib: For data visualization and plotting.
▪
Together, these libraries form the core of the Python data science stack.
Data science: is the field that uses algorithms, procedures, and processes to analysis large amounts of data to uncover hidden patterns, generate insights,
and direct decision-making.
Scientific Computing: is the collection of tools, techniques, and theories required to solve on a computer
mathematical models of problems

NumPy
▪
| NumPy | (Numerical |     | Python): |
| ----- | ---------- | --- | -------- |
▪ is a powerful library for working with arrays (lists) and performing mathematical operations
efficiently.
▪
It is the foundation for many other scientific computing libraries in Python.
▪
| Why | Use | NumPy? |     |
| --- | --- | ------ | --- |
➢
Fast and memory-efficient arrays (much faster than separated Python lists).
➢ Built-in mathematical functions (e.g. statistical, trigonometric).
➢
Supports multi-dimensional arrays (vectors, matrices, tensors).
| ➢   | Enables vectorized operations (no need for loops). |     |     |
| --- | -------------------------------------------------- | --- | --- |

NumPy Creation Functions
▪
The core data object in NumPy is the ndarray (n-dimensional array):
import numpy as np       # Importing numpy library with name np for facilitating its use and call to create arrays
| python_list | = [1, 2, | 3, 4, | 5]  |     |     |
| ----------- | -------- | ----- | --- | --- | --- |
# Creating an array with the ordinary method in Python
| numpy_array | = np.array([1, |     | 2,     | 3, 4,  | 5]) # 1D Array |
| ----------- | -------------- | --- | ------ | ------ | -------------- |
| matrix_2d = | np.array([[1,  |     | 2, 3], | [4, 5, | 6]])           |
# 2D Array
print("Python list:", python_list * 2) # Output: [1, 2, 3, 4, 5, 1, 2, 3, 4, 5]
print("NumPy array:", numpy_array * 2) # Output: [ 2, 4, 6, 8, 10]
np.zeros(5)           # Output: [0, 0, 0, 0, 0] (create 1D array 5 elements with zeros)
np.ones((2, 3))       # 2x3 matrix of ones
➢ It is noticed that NumPy works as element-wise operation!
➢ Operations applied to entire arrays without explicit loops (much faster).

NumPy Array Operations
# Array creation and properties
arr = np.arange(10)
# This line creates a 1-dimensional NumPy array containing integers from 0 to 9 (inclusive of 0, exclusive of 10)
#and assigns it to the variable arr. returns an array: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
| arr_1 = np.arange(0, 10, 2)   # Output: [0, 2, 4, 6, 8]           |            |     |
| ----------------------------------------------------------------- | ---------- | --- |
| arr_2 = np.linspace(0, 1, 5)   # Output: [0, 0.25, 0.5, 0.75, 1]  |            |     |
| print("Shape:",                                                   | arr.shape) |     |
# It returns a tuple indicating the size of the array along each dimension.
# arr is a 1-D array with 10 elements, its shape is (10,) — a tuple with one element.
| print("Data | type:", | arr.dtype) |
| ----------- | ------- | ---------- |
Shape: (10,)
Data type: int64

NumPy Array Operations
arr.dtype
▪ Every NumPy array has a .dtype attribute (short for data type).
▪
It tells you how the array’s elements are stored in memory—e.g., as integers, floating-point
| numbers, |     | Booleans, | etc. |     |
| -------- | --- | --------- | ---- | --- |
▪
Unlike Python lists, NumPy arrays are homogeneous: all elements must be of the same data
| type, | which | enables | efficient | computation. |
| ----- | ----- | ------- | --------- | ------------ |
▪
| Why | int64?  |          |              |     |
| --- | ------- | -------- | ------------ | --- |
| ❑   | Creates | an array | of integers. |     |
❑
By default, NumPy uses the platform’s default integer type, which is usually int64 on 64-bit systems
| and | int32 | on 32-bit | systems. |     |
| --- | ----- | --------- | -------- | --- |

NumPy Array Operations
# Mathematical operations
print("Mean:", arr.mean())
print("Max:", arr.max())
print("Sin of elements:", np.sin(arr))
Mean: 4.5
Max: 9
Sin of elements: [ 0. 0.84147098 0.90929743 0.14112001 -0.7568025 -0.95892427
-0.2794155 0.6569866 0.98935825 0.41211849]

NumPy Array Operations
# Mathematical operations
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print(a + b) # Output: [5, 7, 9]
print(a * b) # Output: [4, 10, 18]
print(a * 2) # Output: [1, 4, 9]
print(a + 10) # Output: [11, 12, 13]
# Universal functions (ufuncs)
print(np.sqrt(a)) # Output: [1, 1.414, 1.732]
print(np.sin(a)) # Output: [0.017, 0.034, 0.052]

NumPy Indexing and Slicing
# Array creation
arr = np.array([10, 20, 30, 40, 50])
# Array Indexing and Slicing
print(arr[1:4]) # Output: [20, 30, 40]
print(arr[::-1]) # Output: [50, 40, 30, 20, 10]
print("First element:", arr[0]) # Output: First element: [10]
print("First 3 elements:", arr[:3]) # Output: First 3 elements: [10, 20, 30]
[20, 30, 40]
[50, 40, 30, 20, 10]
First element: [10]
First 3 elements: [10, 20, 30]

Pandas
▪
Pandas: is a library designed for data manipulation and analysis. It provides two primary
| data | structures: |     | Series | and DataFrame. |
| ---- | ----------- | --- | ------ | -------------- |
▪
Series: A one-dimensional labeled array (a single column of data).
▪
DataFrame: A two-dimensional labeled data structure with labeled axes (rows and columns). In
| addition |     | to a | tabular | data structure. |
| -------- | --- | ---- | ------- | --------------- |

Pandas
▪
Why Use Pandas?
➢
Built on top of NumPy, pandas provides high-level data structures optimized for structured
(tabular) data.
➢
Handle structured data (like Excel tables or SQL tables).
➢
Easy data cleaning, filtering, grouping, and transformation.
➢
Excellent support for missing data.
➢
Reading/writing data: Supports a wide variety of file formats (CSV, Excel, SQL, etc.)
➢
Integrates well with other libraries (NumPy, Matplotlib).

Pandas Series Structure
import pandas as pd # Importing pandas' library with name pd for facilitating its use and call
s = pd.Series([1, 3, 5, np.nan, 6]) #This line creates a pandas Series (a 1-dimensional labeled array) containing
#the values [1, 3, 5, NaN, 6], and assigns it to the variable s.
print(s)
0 1.0
1 3.0
2 5.0
3 NaN
4 6.0
dtype: float64

Pandas Series Structure
Component Explanation
| Index |     | labels | (row |     | identifiers). |     |     | By default, |     | pandas |     | uses |
| ----- | --- | ------ | ---- | --- | ------------- | --- | --- | ----------- | --- | ------ | --- | ---- |
0, 1, 2, 3, 4
| integers |         | starting |      | at  | 0.   |            |     |       |     |           |     |     |
| -------- | ------- | -------- | ---- | --- | ---- | ---------- | --- | ----- | --- | --------- | --- | --- |
| Data     | values. |          | Note |     | they | are floats |     | (even | the | integers) |     | due |
1.0, 3.0, 5.0, NaN, 6.0
| to the | presence |         |     | of  | NaN.   |     |                |     |     |     |        |     |
| ------ | -------- | ------- | --- | --- | ------ | --- | -------------- | --- | --- | --- | ------ | --- |
| Stands |          | for Not |     | a   | Number | and | pandas/NumPy’s |     |     |     | marker | for |
NaN
| missing |      | data. |     |     |     |        |         |     |         |     |     |      |
| ------- | ---- | ----- | --- | --- | --- | ------ | ------- | --- | ------- | --- | --- | ---- |
| The     | data | type  |     | of  | the | entire | Series. |     | Because |     | NaN | is a |
dtype: float64 floating-point concept, pandas promotes all values to
float64.

Pandas DataFrame Structure
▪
A two-dimensional labeled data structure (like a spreadsheet).
# Creating a variable called data as dictionary data type
data = {
'Name': ['Alice', 'Bob', 'Charlie'],
'Age': [25, 30, 35],
'City': ['New York', 'London', 'Paris']
}
Print(data)
'Name': ['Alice', 'Bob', 'Charlie’], 'Age': [25, 30, 35], 'City': ['New York', 'London', 'Paris']

Pandas DataFrame Structure
▪
A two-dimensional labeled data structure (like a spreadsheet).
import pandas as pd
#Defining a Python dictionary that will be used to create a pandas DataFrame (which a core structure for tabular data analysis.
data = {
Name Age City
'Name': ['Alice', 'Bob', 'Charlie’],
0 Alice 25 New York
1 Bob 30 London
'Age': [25, 30, 35],
2 Charlie 35 Paris
'City': ['New York', 'London', 'Paris’]
}
Name Age City Salary
df = pd.DataFrame(data)
0 Alice 25 New York 50000
print(df)
1 Bob 30 London 70000
2 Charlie 35 Paris 80000
df['Salary'] = [50000, 70000, 80000] # Adding a new column
print(df)

Pandas Reading and Writing Data
|     |     |     |     |     | ➢ Read | a CSV | file named |     | data.csv | from | the | current |
| --- | --- | --- | --- | --- | ------ | ----- | ---------- | --- | -------- | ---- | --- | ------- |
# Read from CSV file
|     |     |     |     |     | working | directory |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | ------- | --------- | --- | --- | --- | --- | --- | --- |
df = pd.read_csv('data.csv')
|     |     |     |     |     | ➢ Takes | its contents |     | into | a DataFrame |     | (a 2D | labeled |
| --- | --- | --- | --- | --- | ------- | ------------ | --- | ---- | ----------- | --- | ----- | ------- |
table)
# Write to CSV
➢
|                         |     |              |     |     | Assign | that | DataFrame |     | to the | variable | df  |     |
| ----------------------- | --- | ------------ | --- | --- | ------ | ---- | --------- | --- | ------ | -------- | --- | --- |
| df.to_csv('output.csv', |     | index=False) |     |     |        |      |           |     |        |          |     |     |
➢
Saves the pandas DataFrame df to a CSV file named output.csv in the current
| working | directory, | without | writing | the row | index. |     |     |     |     |     |     |     |
| ------- | ---------- | ------- | ------- | ------- | ------ | --- | --- | --- | --- | --- | --- | --- |
➢
The filename (and optionally its path) where the data will be saved.
✓ Example: 'results/output.csv' saves it in a subfolder named results.
| ➢ index=False | (without | writing | the | row index) |     |     |     |     |     |     |     |     |
| ------------- | -------- | ------- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- |

Pandas Data Selection and Filtering
# Select column
The Output (df gataframe):
Name Age City Salary
print(df['Name’]) # Select a column (returns a Series)
0 Alice 25 New York 50000
# Select row by index
1 Bob 30 London 70000
2 Charlie 35 Paris 80000
print(df.iloc[0])
# Filter rows
0 Alice
Print(adults = df[df['Age'] > 25]) # Filter rows where Age > 28 1 Bob
2 Charlie
Name Alice Name: Name, dtype: object
Age 25
City New York
•Index: 0, 1, 2
•Values: 'Alice', 'Bob', 'Charlie'
Name: 0, dtype: object
•dtype: object (pandas’ default for strings)
0 False
1 True
2 True
Name: Age, dtype: bool

Pandas Handling Missing Data
▪
How Pandas dealing with missing data:
import pandas as pd # Importing pandas library with name pd for facilitating its use and call
s = pd.Series([1, 3, 5, np.nan, 6]) #This line creates a pandas Series (a 1-dimensional labeled array) containing
#the values [1, 3, 5, NaN, 6], and assigns it to the variable s.
print(s)
0 1.0
1 3.0
df.dropna() # Remove rows with missing values 2 5.0
3 NaN
df.fillna(0) # Fill missing values with 0
4 6.0
dtype: float64

Pandas Grouping and Aggregation
City
# Group by city and compute average age
London       30.0
df.groupby('City')['Age'].mean() New York    25.0
Paris           35.0
Name: Age, dtype: float64
▪
| Other | Pandas | Common | Operations: |
| ----- | ------ | ------ | ----------- |
➢
| df.head(), df.tail() – |     | view top/bottom rows |     |
| ---------------------- | --- | -------------------- | --- |
➢
| df.info() | –   | summary of data types and missing values |     |
| --------- | --- | ---------------------------------------- | --- |
➢
| df.describe() |     | – statistical summary |     |
| ------------- | --- | --------------------- | --- |
➢
| df.isnull() – |     | detect missing values |     |
| ------------- | --- | --------------------- | --- |

Matplot
▪
Matplotlib: is the standard Python library for creating static, animated, and
| interactive |     | visualizations. |     |     |     |     |
| ----------- | --- | --------------- | --- | --- | --- | --- |
▪
| Used | to create |     | publication-quality | plots | and | charts. |
| ---- | --------- | --- | ------------------- | ----- | --- | ------- |
▪
| Why | Use | Matplot? |     |     |     |     |
| --- | --- | -------- | --- | --- | --- | --- |
➢
Flexible plotting: line plots, bar charts, scatter plots, histograms, etc.-
| ➢   | Customization: Titles, labels, legends, colors, etc. |     |     |     |     |     |
| --- | ---------------------------------------------------- | --- | --- | --- | --- | --- |
➢
Integration: Works well with NumPy and Pandas data structures.

Basic Plotting
▪
The Core Concept: The plt for Interfacing
import matplotlib.pyplot as plt
# The simplest plot: line plot
x = np.linspace(0, 10, 100) # 100 points from 0 to 10 (uses NumPy!)
y = np.sin(x)
plt.figure(figsize=(10, 5)) # Create a figure of specific size from figsize=(width, height)

Basic Plotting
▪
The Core Concept: The plt for Interfacing
plt.plot(x, y, label='sin(x)', color='blue', linestyle='--') # Create the plot
plt.title('A Simple Sine Wave’) # Add a title
plt.xlabel('X axis’) # Add X label
plt.ylabel('Y axis’) # Add Y label
plt.grid(True) # Add a grid
plt.show() # Display the plot

Common Plot Types
# 2. Bar Plot (for comparisons) City
London 30.0
cities = df.groupby('City')['Salary'].mean() New York 25.0
Paris 35.0
Name: Age, dtype: float64
plt.bar(cities.index, cities.values)
plt.title('Average Salary by City’)
# 3. Scatter Plot (for relationships)
plt.scatter(df['Age'], df['Salary’])
plt.xlabel('Age’)
plt.ylabel('Salary’)
plt.title('Age vs. Salary’)

How they work together ?
▪
These three libraries are often used together in a typical data analysis workflow:
➢
NumPy: Handle numerical computations and array operations.
➢
Pandas: Load, clean, and manipulate structured data (Pandas uses NumPy under the
hood).
➢
Matplotlib: Visualize the results (Pandas DataFrames can be plotted directly using
Matplotlib).

🔄 Example of Workflow
import numpy as np
import pandas as pd
import matplotlib.pyplotas plt
# 1. Generate data with NumPy
x = np.linspace(0, 10, 100)
y = x ** 2 + np.random.randn(100) * 10
# 2. Store in Pandas DataFrame
df = pd.DataFrame({'X': x, 'Y': y})
# 3. Analyze with Pandas
print(‘Mean Y:’, df['Y'].mean())
# 4. Visualize with Matplotlib
plt.scatter(df['X'], df['Y'], alpha=0.6)
plt.plot(x, x**2, color='red', label='True trend’)
plt.title("Quadratic Data with Noise")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.show()

🧠 Best Practices
▪
Use vectorized operations in NumPy instead of loops.
▪
Use Pandas for structured data — avoid raw lists/dicts.
▪
Label your plots clearly (title, axes, legend).
▪
Use Jupyter Notebooks for interactive exploration.
▪
Combine with Seaborn or Plotly for more advanced visualizations.