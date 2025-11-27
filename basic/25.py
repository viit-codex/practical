'''25. Perform Data Cleaning, Data transformation using Python on any data
set.'''

import pandas as pd
from sklearn.preprocessing import StandardScaler

df = pd.read_csv("Titanic.csv")

print("Original shape:", df.shape)

print("\nMissing values before cleaning:")
print(df.isna().sum())

df["Age"].fillna(df["Age"].median(), inplace=True)
df["Embarked"].fillna(df["Embarked"].mode()[0], inplace=True)

if "Cabin" in df.columns:
    df.drop(columns=["Cabin"], inplace=True)

df.drop_duplicates(inplace=True)

print("\nMissing values after cleaning:")
print(df.isna().sum())

df["Pclass"] = df["Pclass"].astype("category")
df["Sex"] = df["Sex"].astype("category")
df["Embarked"] = df["Embarked"].astype("category")

df["FamilySize"] = df["SibSp"] + df["Parch"] + 1
df["IsAlone"] = (df["FamilySize"] == 1).astype(int)

categorical_cols = ["Pclass", "Sex", "Embarked"]
df_transformed = pd.get_dummies(df, columns=categorical_cols, drop_first=True)

scaler = StandardScaler()
numeric_cols = ["Age", "Fare", "FamilySize"]
df_transformed[numeric_cols] = scaler.fit_transform(df_transformed[numeric_cols])

print("\nFinal transformed data (first 5 rows):")
print(df_transformed.head())
 