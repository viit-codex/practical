'''13. Use the covid_vaccine_statewise.csv dataset and perform the following
analytics.
a. Describe the dataset
b. Number of persons state wise vaccinated for first dose in India
c. Number of persons state wise vaccinated for second dose in India'''

import pandas as pd

df = pd.read_csv("Covid Vaccine Statewise.csv")

print("=== (a) Describe the Dataset ===")
print(df.describe(include="all"))

print("\n=== (b) State-wise First Dose Vaccinations ===")
first_dose = df.groupby("State")["First Dose Administered"].sum()
print(first_dose)

print("\n=== (c) State-wise Second Dose Vaccinations ===")
second_dose = df.groupby("State")["Second Dose Administered"].sum()
print(second_dose)


 