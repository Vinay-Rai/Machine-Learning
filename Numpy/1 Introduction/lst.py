temperatures = [32.5,31.8,33.0,35.2,36.6]

total = 0
for temp in temperatures:
    total+=temp

#agar data bahut bada hoga to loop bahut time lega run hone me
# 
#travis oliphant ne numpy banaya 
# inhone fast array banaya 
avg = total/len(temperatures)
print(avg)