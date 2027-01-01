"""Applying arithmetic operations and NumPy functions to a DataFrame."""

import numpy as np

from candidates import create_scores

df = create_scores(with_total=False)

# Arithmetic operations
print(df["py-score"] + df["js-score"])
print(df["py-score"] / 100)

df["total"] = (
    0.4 * df["py-score"] + 0.3 * df["django-score"] + 0.3 * df["js-score"]
)
print(df)

# NumPy functions
score = df.iloc[:, 2:5]
print(score)
print(repr(np.average(score, axis=1, weights=[0.4, 0.3, 0.3])))

del df["total"]
print(df)

df["total"] = np.average(df.iloc[:, 2:5], axis=1, weights=[0.4, 0.3, 0.3])
print(df)
