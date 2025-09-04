import numpy as np

arr = np.array([1,2,np.nan,4,np.nan,6])

print(np.isnan(arr))

# print(np.isnan == np.isnan)  #we cant compare two nan number  

# np.nan_to_num(array, nan=value)  default value= 0 

cleaned_arr = np.nan_to_num(arr,nan=10)
cleaned_arr1 = np.nan_to_num(arr
                             )

print(cleaned_arr,cleaned_arr1)


#to check infinity

arr = np.array([1,2,np.inf,4,-np.inf,6])
print(np.isinf(arr))

cleaned_arr = np.nan_to_num(arr,posinf=1000,neginf=-1000)

print(cleaned_arr)