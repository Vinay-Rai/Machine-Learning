import numpy as np
# np.insert(array,index,value,axis = None)
#array -- original array
#axis none means it is inserted into flatend array
#axis = 0 ,row-wise data ko insert karna hai
#1 means column wise


arr = np.array([1,2,3,5,6,4])
new_Arr = np.insert(arr,2,100)
print(arr)
print(new_Arr)


# insert in 2d array
mat = np.array([[1,2,3],[5,6,4]])
#insert in new row at index 1
newmat = np.insert(mat,1,[7,8,9],axis=0)
print(mat)
print(newmat)

#columnwise
newmat = np.insert(mat,1,[7,8],axis=1)#each row ke first index par
print(mat)
print(newmat)

#ye array ko flat karke usme fill kar dega
newmat = np.insert(mat,1,[7,8],axis=None)#each row ke first index par
print(mat)
print(newmat)


#append
newar = np.append(arr,[10,20])
print(newar)


#join and concatenate array
#np.concatenate((arr1,arr2),axis= 0)


arr1 = np.array([1,2,3])
arr2 = np.array([4,5,6])

conc_array = np.concatenate((arr1,arr2),axis=0)
print(conc_array)



#removing element
#np.delete(array,index,axis=None)
print(np.delete(arr,1,axis=None))


#removing in 2d aray

mat = np.array([[1,2,3],[5,6,4]])
print(np.delete(mat,0,axis=0))#first row hata do



#stacking and spliting
#stacking two types
#vertically
# horizonatally

# vstack() rowwise
# hstack() colwise


arr1 = np.array([1,2,3])
arr2 = np.array([4,5,6]) 

print(np.vstack((arr1,arr2)))
print(np.hstack((arr1,arr2)))



#splitting
np.split()
# divides in equal parts

# np.hsplit()
# np.vsplit()

arr1 = np.array([1, 2, 3, 4])
# spliarr = np.split(arr1, 2)  not woeking now
# print(spliarr)  #2 equal part me divide karega agar possible hai to 