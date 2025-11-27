'''23. With reference to Table , obtain the Frequency table for the
attribute age. From the frequency table you have obtained, calculate the
information gain of the frequency table while splitting on Age. (Use step
by step Python/Pandas commands)

Age      Income    Married     Health    Class
young    high      no        fair        no
young    high      no        good        no
middle   high      no        fair        yes
Old      medium    no        fair        yes
Old      low       yes       fair        yes
Old      low       yes       good        no
middle   low       yes       good        yes
young    medium    no        fair        no
young    low       yes       fair        yes
old      medium    yes       fair        yes
young    medium    yes       good        yes
middle   medium    no        good        yes
middle   high      yes       fair        yes
old      medium    no        good        no
'''
 
import pandas as pd
import math

df = pd.DataFrame({
    "Age":["Young","young","Middle","Old","Old","Old","Middle","Young","Young",
           "Old","Young","Middle","Middle","Old"],
    "Class":["No","No","Yes","Yes","Yes","No","Yes","No","Yes",
             "Yes","Yes","Yes","Yes","No"]
})

df["Age"] = df["Age"].str.title()

freq = pd.crosstab(df["Age"], df["Class"])
print(freq)

def entropy(counts):
    total = sum(counts)
    return sum([-(c/total)*math.log2(c/total) for c in counts if c!=0])

H_total = entropy(df["Class"].value_counts())

H_split = 0
for age, group in df.groupby("Age"):
    H_split += (len(group)/len(df)) * entropy(group["Class"].value_counts())

IG = H_total - H_split
print("Information Gain on Age =", IG)
 