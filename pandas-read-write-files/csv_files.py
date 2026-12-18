"""Writing and reading CSV files with .to_csv() and read_csv()."""

import pandas as pd

from countries import create_countries

df = create_countries()
print(df)

# Write and read a CSV file
df.to_csv("data.csv")
df = pd.read_csv("data.csv", index_col=0)
print(df)

# Get a string instead of a file
df = create_countries()
s = df.to_csv()
print(s)

# Missing values
print(repr(df.loc["RUS", "CONT"]))
df.to_csv("new-data.csv", na_rep="(missing)")
print(pd.read_csv("new-data.csv", index_col=0, na_values="(missing)"))

# Data types
df = pd.read_csv("data.csv", index_col=0)
print(df.dtypes)

dtypes = {"POP": "float32", "AREA": "float32", "GDP": "float32"}
df = pd.read_csv(
    "data.csv", index_col=0, dtype=dtypes, parse_dates=["IND_DAY"]
)
print(df.dtypes)
print(df["IND_DAY"])

# Date formats
df = pd.read_csv("data.csv", index_col=0, parse_dates=["IND_DAY"])
df.to_csv("formatted-data.csv", date_format="%B %d, %Y")

# Separators and headers
s = df.to_csv(sep=";", header=False)
print(s)
