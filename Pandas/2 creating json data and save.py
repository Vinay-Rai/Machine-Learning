import pandas as pd

#creating data
data = {
    "Name":["Ram","Shyam","ghanshyam"],
    "age":[10,20,30],
    "city":["nagpur","mumbai","delhi"]
}

#data frame banane ke liye
df = pd.DataFrame(data)
print(df)

#index = false taki index na aayan file me
# df.to_csv("outer.csv",index=False)

# df.to_excel("output.xlsx",index=False)
df.to_json("output.json",index=False)
print(df)