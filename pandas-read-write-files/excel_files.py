"""Writing and reading Excel files with .to_excel() and read_excel()."""

import pandas as pd

from countries import create_countries

df = create_countries()

# Write and read an Excel file
df.to_excel("data.xlsx")
df = pd.read_excel("data.xlsx", index_col=0)
print(df)

# Worksheet names and positions
df = create_countries()
df.to_excel("data.xlsx", sheet_name="COUNTRIES")
df.to_excel(
    "data-shifted.xlsx", sheet_name="COUNTRIES", startrow=2, startcol=4
)

# Read a specific worksheet
df = pd.read_excel(
    "data.xlsx", sheet_name=0, index_col=0, parse_dates=["IND_DAY"]
)
df = pd.read_excel(
    "data.xlsx", sheet_name="COUNTRIES", index_col=0, parse_dates=["IND_DAY"]
)
print(df)
print(df.dtypes)
