"""Introducing the pandas DataFrame."""

import pandas as pd

from candidates import data, row_labels

df = pd.DataFrame(data=data, index=row_labels)
print(df)

print(df.head(n=2))
print(df.tail(n=2))

cities = df["city"]
print(cities)
print(df.city)

print(repr(cities[102]))
print(df.loc[103])
