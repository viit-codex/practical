'''
5. Write a program to do: A dataset collected in a cosmetics shop showing
details of customers and whether or not they responded to a special offer
to buy a new lip-stick is shown in table below. (Use library commands)
According to the decision tree you have made from the previous training
data set, what is the decision for the test data: [Age < 21, Income = Low,
Gender = Female, Marital Status = Married]?
'''

import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier

df = pd.read_csv("Lipstick.csv")

df = df.drop(columns=["Id"])

le = LabelEncoder()
for col in df.columns:
    df[col] = le.fit_transform(df[col])

X = df.drop("Buys", axis=1)
y = df["Buys"]

model = DecisionTreeClassifier(criterion="entropy")
model.fit(X, y)

test = pd.DataFrame({
    "Age": ["<21"],
    "Income": ["Low"],
    "Gender": ["Female"],
    "Ms": ["Married"]
})

for col in test.columns:
    test[col] = le.fit_transform(test[col])

prediction = model.predict(test)

if prediction[0] == 1:
    print("Prediction: YES (Customer will buy lipstick)")
else:
    print("Prediction: NO (Customer will NOT buy lipstick)")
 