import pandas as pd
df=pd.read_csv("data.csv")

#print(df.shape)
#print(df.head())
#print(df.tail())
#print(df.info())
#print(df.describe())

#print(df[["student_id","age"]])

#print(df[df["age"]>18])

#print(df.isnull())

print(df.isnull().sum())