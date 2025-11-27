'''
1. Perform the following operations using Python on a data set : read data
from different formats(like csv, xls),indexing and selecting data, sort data,
describe attributes of data, checking data types of each column. (Use
Titanic Dataset).
'''

import pandas as pd

df_csv = pd.read_csv("Titanic.csv")
print("=== Data loaded from CSV ===")
print(df_csv.head(), "\n")

print("=== Column names ===")
print(df_csv.columns, "\n")

print("=== 'Survived' column ===")
print(df_csv["Survived"].head(), "\n")

print(df_csv[["PassengerId", "Pclass", "Survived", "Age"]].head(), "\n")

print(df_csv.loc[0:4, ["PassengerId", "Name", "Survived"]], "\n")

print(df_csv.iloc[0:5, 0:4], "\n")

survived = df_csv[df_csv["Survived"] == 1]
print(survived[["PassengerId", "Name", "Sex", "Age"]].head(), "\n")

female_first_class = df_csv[(df_csv["Sex"] == "female") & (df_csv["Pclass"] == 1)]
print(female_first_class[["PassengerId", "Name", "Pclass", "Sex", "Age"]].head(), "\n")

sorted_age = df_csv.sort_values(by="Age", ascending=True)
print(sorted_age[["PassengerId", "Name", "Age"]].head(10), "\n")

sorted_pclass_age = df_csv.sort_values(by=["Pclass", "Age"], ascending=[True, False])
print(sorted_pclass_age[["PassengerId", "Pclass", "Age"]].head(10), "\n")

print(df_csv.describe(), "\n")

print(df_csv.describe(include="all"), "\n")

print(df_csv.dtypes, "\n")

print(df_csv.info())
