import numpy as np

#without broadcasting
#loops are slow 

prices = [100,200,300]
discount = 10 #10%

final_prices = []
for price in prices:
    final_price = price - (price*discount/100) 
    final_prices.append(final_price)

print(final_prices)



#with broadcasting
#bina loop ke karna 
#fast hai by automated way


prices = np.array([100,200,300])
discount = 10 #scaler single value

final_prices = prices - (prices*discount/100)
print(final_prices)


# ye bhi broadcasting hai

# 1. matching dimensions
prices1 = np.array([100,200,300])
prices2 = np.array([101,201,301])
print(prices1+prices2)

#2.expanding single elemenet
print(prices*2)

#2
#1d to 2d broadcasting
matrix = np.array([[1,2,3],[5,6,4]])
arr = np.array([101,201,301])
print(matrix+arr)



#3. incompatible shapes
# prices1 = np.array([100,200,300])
# prices2 = np.array([101,201])
# print(prices1+prices2)
#error ayega





#vectorization
#entire array ko ek bar me operation apply karna without loop

l1 = [1,2,3]
l2  = [5,6,4]

#normal python way  it slow compared to vectorization
result = [x+y for x,y in zip(l1,l2)]
print(result)

#vectorization
# fast hai

prices1 = np.array([100,200,300])
prices2 = np.array([101,201,301])

result = prices1 + prices2
mul = prices1 * prices2
print(result,mul)