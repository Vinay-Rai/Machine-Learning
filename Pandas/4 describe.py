import pandas as pd

data = {
    "Name":["ram","shyam","ghanshyam","dhanshyam","aditi","jagdish","Raj","Simran"],
    "Age":[28,34,33,30,29,40,25,32],
    "Salary":[50000,60000,45000,52000,49000,70000,48000,58000],
    "Performance Score":[85,90,78,92,88,95,80,89]
}

df =pd.DataFrame(data)
print("Sample Dataframe")

print(df)

print("descriptive Statistics")
#The describe() method in Pandas provides a statistical summary of data within a DataFrame or Series
#gives
# count: The number of non-null values.
# mean: The average value.
# std: The standard deviation, indicating the spread of data.
# min: The minimum value.
# 25%: The 25th percentile (first quartile).
# 50%: The 50th percentile (median).
# 75%: The 75th percentile (third quartile).
# max: The maximum value.

print(df.describe())  



#before analysing datasets we have to answer these questions
#1. How big your data set
#2. what are the name of columns and shape

print(f"Shape: {df.shape}")
print(f"Column Name: {df.columns }")



#selecting and filtering data or columns

name = df["Name"]
print(name)   #return series as we are selecting one column

subset = df[["Name","Salary"]]
print(subset)


# filtering
high_salary = df[df["Salary"]>50000]
print(high_salary)

#multiple conditions
filtered = df[(df["Age"]>30) & (df['Salary']>50000)]
filtered = df[(df["Age"]>35) | (df['Performance Score']>90)]

print(filtered)