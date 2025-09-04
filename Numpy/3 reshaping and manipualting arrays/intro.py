import numpy as np
#reshaped array copy create nahi karta it returns a view
#reshaping tabhi possible ho sakti hai if dimensions possible hon
arr = np.array([1,2,3,5,6,4])

reshaped_Arr = arr.reshape(2,3)#row ,col 
# reshaped_Arr = arr.reshape(2,2) also give error because 6 element ki 4 me kaise convert karoge
# reshaped_Arr = arr.reshape(2,4) #give error because 2*4 = 8 element to hain hi nahi 

print(reshaped_Arr)
print(arr)


#flattening array
#flatten original array ko change nahi karega it returns a copy .flatten()
#.ravel() view return karega
#dono ka output same rahega 

ar = np.array([[1,2,3],[5,6,4]])
print(ar.flatten())
print(ar.ravel())
print(ar)

