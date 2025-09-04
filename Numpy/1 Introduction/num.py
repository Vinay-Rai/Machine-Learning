import numpy as np

temperatures = np.array([32.5,31.8,33.0,35.2,36.6])

avg = np.mean(temperatures)
print(avg) 
print(temperatures)

matrix = np.array([[1,2,3],[5,6,4]])
print(matrix)

#conversion of python list into array
arr = np.array([1,2,3])

#create array with defaults values
arr0 = np.zeros(3)   #shape = 3
arr1 = np.ones((2,3))
arr_specific_num = np.full((2,3),7)
print(arr0)
print(arr1)
print(arr_specific_num)




#creating sequence of numbers in numpy
#arange
#just like range function

arr_sequence = np.arange(1,10,2)
print(arr_sequence)


#creating identity matrix
#matrix with 1 at diagonal and other are zeroes


id_matrix = np.eye(3)  #shape  = 3
print(id_matrix)