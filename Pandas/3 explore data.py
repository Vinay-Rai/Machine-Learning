# understanding data sets shape size kind
# identify the problems
# plan next steps


#to see the some rows to understand the data like what is in it
# head() tail()
# agar n pass nahi karoge to tail last ki 5 and head starting ki 5 rows de dega

import pandas as pd
# df = pd.read_json("sample_Data.json")

# print("display first 10 rows")
# print(df.head(10))

# print("display 10 rows")
# print(df.tail(10))


# PROBLEMS  
# we donnt know
# 1 - no of colums , rows? in data
# 2 - type of data in colums
# 3- missing data in columns

# so we use info() method it gives brief summary about problems in the data 

#it gives 
# 1-no of rows and columns
# 2-column Name
# 3-int64 float64 object
# 4-non null counts
# 5-memory usage of the data frame


df = pd.read_json("sample_Data.json")

print("Displaying the info of data set")
print(df.info())


