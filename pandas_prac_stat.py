import pandas as pd

df=pd.read_csv("students.csv")

df["Marks"] = pd.to_numeric(df["Marks"], errors="coerce")

print(df["Marks"].mean())
print(df["Marks"].max())
print(df["Marks"].min())
print(df["Marks"].describe())