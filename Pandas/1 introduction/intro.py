import pandas as pd

#read data from csv file into a dataframe

#df is a object
# df = pd.read_csv("F:\ZVINAY\Machine Learning\Pandas\sales_data_sample.csv",encoding="latin1") 
# df = pd.read_excel("SampleSuperstore.xlsx") 
df = pd.read_json('sample_Data.json')

print(df)