import numpy as np
import pandas as pd

np.random.seed(42)
marks = np.random.randint(50, 100, 5)
age=

df = pd.DataFrame({"Student_ID": range(1, 6),"Marks": marks})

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