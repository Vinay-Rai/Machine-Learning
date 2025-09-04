import pandas as pd

data = {
    "Name":["ram","shyam","ghanshyam","dhanshyam","aditi","jagdish","Raj","Simran"],
    "Age":[28,34,33,30,29,40,25,32],
    "Salary":[50000,60000,45000,52000,49000,70000,48000,58000],
    "Performance Score":[85,90,78,92,88,95,80,89]
}

df =pd.DataFrame(data)

#Adding data
# df["Column Name"] = some_data
print(df)
df["bonus"] = df["Salary"]*0.1

print(df)

#using insert() method company me yahi chalta hai
#df.insert(index no.,"column name", somedata)