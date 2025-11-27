'''
7. Write a program to do: A dataset collected in a cosmetics shop showing
details of customers and whether or not they responded to a special offer
to buy a new lip-stick is shown in table below. (Use library commands)
According to the decision tree you have made from the previous training
data set, what is the decision for the test data: [Age > 35, Income =
Medium, Gender = Female, Marital Status = Married]?
'''
 
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier

df = pd.read_csv("Lipstick.csv")
df = df.drop(columns=["Id"])

encoders = {}
for col in df.columns:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    encoders[col] = le

X = df.drop("Buys", axis=1)
y = df["Buys"]

model = DecisionTreeClassifier(criterion="entropy")
model.fit(X, y)

test = pd.DataFrame({
    "Age": [">35"],
    "Income": ["Medium"],
    "Gender": ["Female"],
    "Ms": ["Married"]
})

for col in test.columns:
    test[col] = encoders[col].transform(test[col])

prediction = model.predict(test)
result = encoders["Buys"].inverse_transform(prediction)

print("Decision for the test data:", result[0])
 