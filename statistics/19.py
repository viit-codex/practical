'''19. Write a Python program to display some basic statistical details like
percentile, mean, standard deviation etc (Use python and pandas
commands) the species of ‘Iris-setosa’, ‘Iris-versicolor’ and ‘Iris-versicolor’
of iris.csv dataset.'''

import pandas as pd

df = pd.read_csv("IRIS.csv")

setosa = df[df['species'] == 'Iris-setosa']
versicolor = df[df['species'] == 'Iris-versicolor']
virginica = df[df['species'] == 'Iris-virginica']

print("Iris-setosa Statistical Details:")
print(setosa.describe(percentiles=[0.25, 0.5, 0.75]))

print("\nIris-versicolor Statistical Details:")
print(versicolor.describe(percentiles=[0.25, 0.5, 0.75]))

print("\nIris-virginica Statistical Details:")
print(virginica.describe(percentiles=[0.25, 0.5, 0.75]))
