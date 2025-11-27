'''
4. Write a program to do: A dataset collected in a cosmetics shop showing
details of customers and whether or not they responded to a special offer
to buy a new lip-stick is shown in table below. (Implement step by step
using commands - Dont use library) Use this dataset to build a decision
tree, with Buys as the target variable, to help in buying lipsticks in the
future. Find the root node of the decision tree.
'''
 
import csv
import math

 
filename = "Lipstick.csv"

data = []
with open(filename, newline="", encoding="utf-8-sig") as f:
    reader = csv.reader(f)
    header = next(reader)
    for row in reader:
        data.append(row)
 
target_col = header.index("Buys")

def entropy(rows):
    total = len(rows)
    counts = {}
    for r in rows:
        label = r[target_col]
        counts[label] = counts.get(label, 0) + 1

    ent = 0.0
    for c in counts.values():
        p = c / total
        ent -= p * math.log(p, 2)
    return ent

def info_gain(rows, attr_index):
    total_ent = entropy(rows)
    total = len(rows)
 
    subsets = {}
    for r in rows:
        key = r[attr_index]
        if key not in subsets:
            subsets[key] = []
        subsets[key].append(r)

    cond_ent = 0.0
    for subset in subsets.values():
        cond_ent += (len(subset) / total) * entropy(subset)

    return total_ent - cond_ent

print("Attributes:", header)
print("Target attribute:", header[target_col])

s_ent = entropy(data)
print("Entropy(S) =", round(s_ent, 4))

best_attr = None
best_gain = -1.0

for i, attr in enumerate(header):
    if i == target_col:
        continue
   
    if attr.lower() == "id":
        continue

    gain = info_gain(data, i)
    print("Information gain for", attr, "=", round(gain, 4))

    if gain > best_gain:
        best_gain = gain
        best_attr = attr

print("Root node of the decision tree is:", best_attr)
 