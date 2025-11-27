'''14. Use the covid_vaccine_statewise.csv dataset and perform the following
analytics.
A. Describe the dataset.
B. Number of Males vaccinated
C.. Number of females vaccinated'''
 
import pandas as pd

df = pd.read_csv("Covid Vaccine Statewise.csv")

print("=== A. Describe the Dataset ===")
print(df.describe(include="all"))

print("\n=== B. Total Number of Males Vaccinated ===")
total_males = df["Male(Individuals Vaccinated)"].sum()
print(total_males)

print("\n=== C. Total Number of Females Vaccinated ===")
total_females = df["Female(Individuals Vaccinated)"].sum()
print(total_females)
 