"""Writing and reading a SQLite database with .to_sql() and read_sql()."""

import pandas as pd
from sqlalchemy import create_engine

from countries import data

engine = create_engine("sqlite:///data.db", echo=False)

dtypes = {
    "POP": "float64",
    "AREA": "float64",
    "GDP": "float64",
    "IND_DAY": "datetime64[ns]",
}
df = pd.DataFrame(data=data).T.astype(dtype=dtypes)
print(df.dtypes)

# Write the table. The script replaces it so you can run it more than once.
print(df.to_sql("data.db", con=engine, index_label="ID", if_exists="replace"))

# Read the table back
df = pd.read_sql("data.db", con=engine, index_col="ID")
print(df)

df.index.name = None
print(df)
print(df.dtypes)
