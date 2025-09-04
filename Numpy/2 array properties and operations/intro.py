# how to find shape size and type of array
#attribbutes
import numpy as np

temp = np.array([32.5,31.8,33.0,35.2,36.6])
matrix = np.array([[1,2,3],[5,6,4]])
print(matrix.shape)   #shape attributes  two know dimensions like rows and coumns


#size --> no of elements in an array
# which is row * col if array is 2d
print(matrix.size)  #6 here

#ndim --->no of dimensions  1d 2d 3d array
print(matrix.ndim)

#dtype ---> data type
print(matrix.dtype)


#.astype() method to change data type 
int_arr = temp.astype(int)
print(int_arr,int_arr.dtype)




#operations on array

arr = np.array([1,2,3])
print(arr + 3)
print(arr * 2)
