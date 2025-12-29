import pandas as pd

df=pd.read_csv("students.csv")

# converted string type variable into 

df["Marks"] = pd.to_numeric(df["Marks"], errors="coerce")

# filling  empty null values with mean of marks 

df["Marks"].fillna(df["Marks"].mean(), inplace=True)

# removes null 
df.dropna(inplace=True)

print(df.head)