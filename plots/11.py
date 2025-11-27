'''11. Use Iris flower dataset and perform following :
1. List down the features and their types (e.g., numeric, nominal)
available in the dataset. 2. Create a histogram for each feature in the
dataset to illustrate the feature distributions.'''

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("IRIS.csv")

print("Features and their types:\n")
for col in df.columns:
    dtype = df[col].dtype
    if dtype == "object":
        print(col, ": Nominal")
    else:
        print(col, ": Numeric")

num_cols = df.select_dtypes(include="number").columns

for col in num_cols:
    plt.figure()
    plt.hist(df[col], bins=10)
    plt.title(f"Histogram of {col}")
    plt.xlabel(col)
    plt.ylabel("Frequency")
    plt.show()
 