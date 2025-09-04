import numpy as np

temp = np.array([32.5,31.8,33.0,35.2,36.6])
matrix = np.array([[1,2,3],[5,6,4]])

temp= temp.astype(int)
print(np.sum(temp))
print(np.mean(temp))
print(np.min(temp))
print(np.max(temp))
print(np.std(temp))
print(np.var(temp))

#fancy indexing selecting multiple elements of array
print(temp[[1,3,4]])


#boolean indexing and boolean mask

array1 = np.array([12, 24, 16, 21, 32, 29, 7, 15])

boolean_mask = array1 > 20  #boolean mask

print(boolean_mask)

#boolean indexing
#used for filtering it is 10 times faster than for loop
print(array1[boolean_mask])
print(array1[array1>20])




#normal indexing and negative indexing
array1[0]
array1[-1]

#2d array indexing

matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(matrix[1, 2]) # Output: 6 (row 1, column 2)