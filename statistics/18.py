'''18. Use House_Price prediction dataset. Provide summary statistics (mean,
median, minimum, maximum, standard deviation) of variables (categorical
vs quantitative) such as- For example, if categorical variable is age groups
and quantitative variable is income, then provide summary statistics of
income grouped by the age groups.'''

import pandas as pd

df = pd.read_csv("House Data.csv")

categorical_cols = df.select_dtypes(include="object").columns
numeric_cols = df.select_dtypes(include="number").columns

for cat in categorical_cols:
    print(f"\n=== Summary statistics grouped by {cat} ===\n")
    for num in numeric_cols:
        print(f"\n--- {num} grouped by {cat} ---")
        print(df.groupby(cat)[num].agg(['mean','median','min','max','std']))
 