'''
--- Practice Set 2: Math Operation ---

1 Given a = np.array([1,2,3,4]) and b = np.array([5,6,7,8]), compute element‑wise addition, subtraction, multiplication, and division.

2 Compute the square root, exponential, and natural log of each element in arr = np.array([1,4,9,16]).

3 Given a 2D array of random integers between 0 and 100, compute the mean, median, standard deviation, min, and max for the entire array and along each row/column.

4 Compute the dot product of two vectors v1 = np.array([1,2,3]) and v2 = np.array([4,5,6]) using both np.dot and the @ operator.

5 Multiply two matrices A = np.random.rand(3,4) and B = np.random.rand(4,2) using np.matmul or @. Verify the shape of the result.

'''

import numpy as np
import math

#Q1
a = np.array([1,2,3,4]) 
b = np.array([5,6,7,8])

print('Question 1\n')
print(f'a: {a}')
print(f'b: {b}')
print(a-b, a+b, a*b, a/b, '\n')

#Q2
print('Question 2\n')
arr = np.array([1,4,9,16])
sqr_root = np.sqrt(arr)
exp = np.exp(arr)
nat_log = np.log(arr)
print(sqr_root, exp, nat_log)

#Q3
print('Question 3\n')
data = np.random.randint(0, 100, size=(2,2))
print(data, '\n')
print('mean = ', np.mean(data))
print('median = ', np.median(data))
print('standard deviation = ', np.std(data))
print('max = ', np.max(data))
print('min = ', data.min()) 

#Q4
print('Question 4\n')
v1 = np.array([1,2,3]) 
v2 = np.array([4,5,6])
print('dot product of v1 and v2: ', v1@v2)

#Q5
print('Question 5\n')
A = np.random.rand(3,4)
B = np.random.rand(4,2)
print('the shape of A (3,4) dot multiple B (4,2): ', (A@B).shape)
print('the shape of A (3,4) dot multiple B (4,2): ', (np.matmul(A, B)).shape)
