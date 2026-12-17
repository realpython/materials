"""Working with big data: compression, columns, rows, data types, chunks.

Run sql_files.py first, since the read_sql() example reads data.db.
"""

import pandas as pd
from sqlalchemy import create_engine

from countries import create_countries

# Compress and decompress files
df = create_countries()
df.to_csv("data.csv")
df.to_csv("data.csv.zip")
df = pd.read_csv("data.csv.zip", index_col=0, parse_dates=["IND_DAY"])
print(df)

df = create_countries()
df.to_pickle("data.pickle.compress", compression="gzip")
df = pd.read_pickle("data.pickle.compress", compression="gzip")

# Choose columns
df = pd.read_csv("data.csv", usecols=["COUNTRY", "AREA"])
print(df)
df = pd.read_csv("data.csv", index_col=0, usecols=[0, 1, 3])
print(df)

engine = create_engine("sqlite:///data.db", echo=False)
df = pd.read_sql(
    "data.db", con=engine, index_col="ID", columns=["COUNTRY", "AREA"]
)
df.index.name = None
print(df)

# Omit rows
df = pd.read_csv("data.csv", index_col=0, skiprows=range(1, 20, 2))
print(df)

# Force less precise data types
df = pd.read_csv("data.csv", index_col=0, parse_dates=["IND_DAY"])
print(df.dtypes)
print(df.memory_usage())
print(df.loc[:, ["POP", "AREA", "GDP"]].memory_usage(index=False).sum())
print(df.loc[:, ["POP", "AREA", "GDP"]].to_numpy().nbytes)

dtypes = {"POP": "float32", "AREA": "float32", "GDP": "float32"}
df = pd.read_csv(
    "data.csv", index_col=0, dtype=dtypes, parse_dates=["IND_DAY"]
)
print(df.dtypes)
print(df.memory_usage())
print(df.loc[:, ["POP", "AREA", "GDP"]].memory_usage(index=False).sum())
print(df.loc[:, ["POP", "AREA", "GDP"]].to_numpy().nbytes)

# Use chunks to iterate through files
data_chunk = pd.read_csv("data.csv", index_col=0, chunksize=8)
print(type(data_chunk))
print(hasattr(data_chunk, "__iter__"))
print(hasattr(data_chunk, "__next__"))

for df_chunk in pd.read_csv("data.csv", index_col=0, chunksize=8):
    print(df_chunk, end="\n\n")
    print("memory:", df_chunk.memory_usage().sum(), "bytes", end="\n\n\n")
