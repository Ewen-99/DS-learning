'''
--- Practice Set 1: Array Creation ---

1 Create a 1D array of numbers from 0 to 9.
Expected: array([0,1,2,3,4,5,6,7,8,9])

2 Create a 3×3 array of all True values (boolean).
Hint: Use np.ones with dtype=bool.

3 Create a 2×5 array of random floats between 0 and 1.
Hint: np.random.rand or np.random.random.

4 Create a 4×4 identity matrix with integer 1 on the diagonal and 0 elsewhere.
Use: np.eye.

5 Create a 1D array of 10 evenly spaced numbers between 0 and 100 (inclusive).
Use: np.linspace.

6 Create a 2D array of shape (5,5) filled with the value 7.
Use: np.full.

Print the shape, size, dtype, and number of dimensions of any array you create.

7 Convert a Python list [1, 2, 3, 4, 5] into a NumPy array, then change its dtype to float32.
'''

import numpy as np
import math

a1 = np.arange(0, 10, 1)
print(f'Q1: {a1}')

a2 = np.ones((3, 3), dtype=bool) 
print(f'Q2 {a2} \n the data type is {a2.dtype} {a2.ndim} {a2.shape}')

a3 = np.random.rand(2, 5)
print(f'Q3 {a3} \n the data type is {a3.dtype} {a3.ndim} {a3.shape}')

a4 = np.eye(4)
print(f'Q4 {a4} \n the data type is {a4.dtype} {a4.ndim} {a4.shape}')

a5 = np.linspace(0, 100, 10)
print(f'Q5 {a5} \n the data type is {a5.dtype} {a5.ndim} {a5.shape}')

a6 = np.full((5, 5), 7, dtype=np.float32)
print(f'Q6 {a6} \n the data type is {a6.dtype} {a6.ndim} {a6.shape}')

a7 = np.array([1, 2, 3, 4, 5])
a7 = a7.astype(np.float32)
print(f'Q7 {a7} \n the data type is {a7.dtype} {a7.ndim} {a7.shape}')
