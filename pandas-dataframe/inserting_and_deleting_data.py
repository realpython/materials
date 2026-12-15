"""Inserting and deleting rows and columns."""

import numpy as np
import pandas as pd

from candidates import create_candidates

df = create_candidates()
df.index = np.arange(10, 17)

# Rows
john = pd.Series(data=["John", "Boston", 34, 79], index=df.columns, name=17)
print(john)
print(john.name)

df = pd.concat([df, pd.DataFrame([john])])
print(df)

df = df.drop(labels=[17])
print(df)

# Columns
df["js-score"] = np.array([71.0, 95.0, 88.0, 79.0, 91.0, 91.0, 80.0])
print(df)

df["total-score"] = 0.0
print(df)

df.insert(
    loc=4,
    column="django-score",
    value=np.array([86.0, 81.0, 78.0, 88.0, 74.0, 70.0, 81.0]),
)
print(df)

del df["total-score"]
print(df)

df = df.drop(labels="age", axis=1)
print(df)
