'''
3. Perform the following operations using Python on the data set
House_Price Prediction dataset. Compute standard deviation, variance and
percentiles using separate commands, for each feature. Create a histogram
for each feature in the dataset to illustrate the feature distributions.
'''

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("House Data.csv")

print("Standard Deviation:")
print(df.std(numeric_only=True), "\n")

print("Variance:")
print(df.var(numeric_only=True), "\n")

print("25th Percentile:")
print(df.quantile(0.25, numeric_only=True), "\n")

print("50th Percentile:")
print(df.quantile(0.50, numeric_only=True), "\n")

print("75th Percentile:")
print(df.quantile(0.75, numeric_only=True), "\n")

for col in df.select_dtypes(include='number').columns:
    plt.figure()
    plt.hist(df[col].dropna())
    plt.title(f"Histogram of {col}")
    plt.xlabel(col)
    plt.ylabel("Frequency")
    plt.show()
