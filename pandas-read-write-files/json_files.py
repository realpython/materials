"""Writing and reading JSON files with .to_json() and read_json()."""

import pandas as pd

from countries import create_countries

df = create_countries()

# Different file structures
df.to_json("data-columns.json")
df.to_json("data-index.json", orient="index")
df.to_json("data-records.json", orient="records")
df.to_json("data-split.json", orient="split")

# Dates as epochs (pandas warns that the default will change to "iso")
df = create_countries()
df["IND_DAY"] = pd.to_datetime(df["IND_DAY"])
print(df.dtypes)
df.to_json("data-time.json")

# Dates in ISO 8601 format
df = create_countries()
df["IND_DAY"] = pd.to_datetime(df["IND_DAY"])
df.to_json("new-data-time.json", date_format="iso", date_unit="s")

# Read a JSON file
df = pd.read_json("data-index.json", orient="index")
df["IND_DAY"] = pd.to_datetime(df["IND_DAY"])
print(df.dtypes)
print(df)
