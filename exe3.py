'''

--- Practice Set 3: Indexing, Slicing, Broadcasting ---

# Indexing & Slicing
1.	Given arr = np.arange(10), extract elements at indices 2, 4, 6, 8.
Use: fancy indexing.

2. Create a 1D array of 1000 random values drawn from a normal distribution with mean 5 and standard deviation; Plot a histogram (optional) and compute its mean/std.

3.	Given a 2D array arr = np.arange(12).reshape(3,4), extract the second row and third column separately.
Expected: row = [4,5,6,7], column = [2,6,10].

4.	From the same arr, extract a sub matrix consisting of the first two rows and last two columns.

5.	Using boolean indexing, given arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]), select all elements greater than 5 and less than 9.

6.	Create a 2D array arr = np.random.randint(0, 100, (5,5)). Set all elements in the last row to 0 using slicing.

7.	Given arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]), replace all odd numbers with -1 (use boolean indexing).

# Reshaping & Joining
8.	Convert a 1D array of 12 elements into a 3×4 matrix using reshape. Then flatten it back to 1D using ravel and flatten – note the difference.

9.	Stack two 1D arrays a = np.array([1,2,3]) and b = np.array([4,5,6]) vertically and horizontally.
Expected vertical: 2×3 array, horizontal: 1×6 array.

10. Given three 2×2 arrays, concatenate them along axis 0 (rows) and axis 1 (columns).

11.	Split a 6×6 array into three equal parts along rows (i.e., three 2×6 arrays).
Use: np.split or np.vsplit.

# Broadcasting
12.	Add a 1D array of shape (5,) to a 2D array of shape (3,5) – explain how broadcasting works.

13.	Multiply a 3×3 array by a scalar 2.5 (broadcasting).

14.	Given arr = np.arange(12).reshape(3,4), subtract the mean of each column from all elements in that column (broadcast the column means).

15.	Create a 5×5 array of random integers. Add a 1D array of shape (5,) representing row offsets to each row (broadcasting).

'''

import numpy as np
import math

# Indexing & Slicing

#q1 basic indexing
arr = np.arange(10)
print('Q1 element 2, 4, 6, 8: ', arr[[2, 4, 6, 8]], '\n') # notice the array[[1, 2]] structure

#q2
#####

#q3 extract view of array
arr = np.arange(12).reshape(3,4)
print('Q3 original array: ', arr, '\n')
print('extracted array: ', arr[1, :], arr[:, 2], '\n') # start counting from 0, in [:n] n is not included

#q4 extract view of array
arr = np.arange(12).reshape(3,4)
print('Q4 original array: ', arr, '\n')
print('extracted array: ', arr[:2, -2:], '\n') # select the 'last ... row/column' -> -n

#5 revalue
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print('Q5 original array: ', arr, '\n')
print('selected element array: ', arr[(arr > 5) & (arr < 9)], '\n') # use '&' instead of 'and' for each element

#6 revalue
arr = np.random.randint(0, 100, (5,5)) # np.random.randit produces integers in a specific range
print('Q6 original array: ', arr, '\n')
arr[-1, :] = 0
print('revalued array: ', arr, '\n')

#7 revalue on conditions
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print('Q7 original array: ', arr, '\n')
arr[arr % 2 == 1] = -1 # notice the array[condition] structure and value assigning
print('revalued array: ', arr, '\n')

### Reshaping & Joining ###

#8 reshape
arr = np.arange(12)
print('Q8 original array: ', arr, arr.shape, '\n')
arr = arr.reshape(3,4) # array.reshape is not an active action and requires assigning values
print('reshaped array: ', arr, arr.shape, '\n')

#9 stack
a = np.array([1,2,3])
b = np.array([4,5,6])
print('Q9 original array: ', a, b, a.shape, b.shape, '\n')
c = np.vstack((a, b)) # beaware of the ((a, b)) format
d = np.hstack((a, b))
print('vertically stacked array: ', c, c.shape, '\n')
print('horizontally stacked array: ', d, d.shape, '\n')

#10 concatenate
arr1 = np.full((2,2), 1)
arr2 = np.full((2,2), 2)
arr3 = np.full((2,2), 3)
print('Q10 original array: ', arr1, arr2, arr3, '\n')
arr = np.concatenate((arr1, arr2, arr3),axis=1)
print('concatenated array: ', arr, arr.shape, '\n')
print('compared with h-stacking: ', np.hstack((arr1, arr2, arr3)), '\n')

#11 split
arr1 = np.full((6,2), 1)
arr2 = np.full((6,2), 2)
arr3 = np.full((6,2), 3)
arr = np.hstack((arr1, arr2, arr3))
print('Q11 original array: ', arr, '\n')
arrs = np.split(arr, 3, axis = 0)
print('split arrays are: ')
for arr in arrs:
    print(arr, 'and\n')

# Broadcasting

#12 
a = np.arange(5).reshape(1, 5)
b = np.ones((3, 5))
print('Q12 original array: ', 'a', a, '\n', 'b', b, a.shape, b.shape, '\n')
try:
    c = a + b
    print('broadcasted matrix: ', c, c.shape, '\n')
except ValueError:
    print('Dimension not matched to broadcast!')

#13
arr = np.random.randint(0, 10, (3, 3))
arr2 = arr *2.5
print('Q13 original array = ', arr, '\nscaled array = ', arr2)

#14
arr = np.arange(12).reshape(3,4)
arr_mean = np.mean(arr, axis=1, keepdims=True)
arr2 = arr - arr_mean
print('Q14 original array = ', arr, '\nscaled array = ', arr2)

#15
a = np.random.randint(0, 5, (5, 5))
b = np.arange(5).reshape((5, 1))
c = a - b
print('Q15 original array = ', a, '\n', b,  '\n')
print('broadcasted array = ', c)

