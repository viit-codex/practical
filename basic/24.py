'''24. Perform the following operations using Python on a suitable data set,
counting unique values of data, format of each column, converting variable
data type (e.g. from long to short, vice versa), identifying missing values
and filling in the missing values.'''

import pandas as pd

df = pd.read_csv("Titanic.csv")

print("=== Unique value count in each column ===")
print(df.nunique(), "\n")

print("=== Format / Data type of each column ===")
print(df.dtypes, "\n")

df["Survived"] = df["Survived"].astype("int16")
df["Pclass"] = df["Pclass"].astype("int8")
df["Fare"] = df["Fare"].astype("float32")

print("=== Updated Data Types ===")
print(df.dtypes, "\n")

print("=== Missing Values in Each Column ===")
print(df.isna().sum(), "\n")

df["Age"] = df["Age"].fillna(df["Age"].mean())
df = df.fillna(method="ffill")

print("=== Missing Values After Filling ===")
print(df.isna().sum())
 