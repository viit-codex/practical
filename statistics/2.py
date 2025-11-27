'''
2. Perform the following operations using Python on the Telecom_Churn
dataset. Compute and display summary statistics for each feature available
in the dataset using separate commands for each statistic. (e.g. minimum
value, maximum value, mean, range, standard deviation, variance and
percentiles).
'''

import pandas as pd

df = pd.read_csv("Telecom Churn.csv")

numeric_df = df.select_dtypes(include=['int64', 'float64'])

print("Minimum values: ")
print(numeric_df.min())
print("\n")
print("Maximum values: ")
print(numeric_df.max())
print("\n")
print("Mean values: ")
print(numeric_df.mean())
print("\n")
print("Range values: ")
print(numeric_df.max() - numeric_df.min())
print("\n")
print("std deviation: ")
print(numeric_df.std())
print("\n")
print("variance: ")
print(numeric_df.var())
print("\n")
print("percentiles: ")
print(numeric_df.quantile([0.25, 0.50, 0.75]))
