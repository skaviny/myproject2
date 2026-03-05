import numpy as np
import pandas as pd

np.random.seed(42)
marks = np.random.randint(50, 100, 5)
age=[19,20,np.nan,21,np.nan]

df = pd.DataFrame({"Student_ID": range(1, 6),"Marks": marks,"Age":age})

#print(df)

total = np.sum(df["Marks"])
#print("Total Marks:", total)

avg = np.mean(df["Marks"])
#print("Average Marks:", avg)

std = np.std(df["Marks"], ddof=1)
#print("Standard Deviation:", std)

max_marks = np.max(df["Marks"])
#print("Maximum Marks:", max_marks)

min_marks = np.min(df["Marks"])
#print("Minimum Marks:", min_marks)

#print(df.isnull())
#print(df.isnull().sum())

#print(df.dropna())

#print(df.fillna(0,inplace=True))

#print(df.fillna(1,inplace=True))

df["Age"]=df["Age"].fillna(df["Age"].mean())

#df.rename(columns={"Age":"StudentAge"}, inplace=True)

#df.rename(columns={"Marks":"StudentMarks"}, inplace=True)

#df.sort_values(by="Marks", ascending=True,inplace=True)

#df.sort_values(by="Age", ascending=True,inplace=True)

#print(df.duplicated())

#print(df[df["Marks"].duplicated()])

df.sort_values(by=["Marks","Age"],inplace=True)
print(df)


