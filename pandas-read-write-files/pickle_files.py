"""Writing and reading pickle files with .to_pickle() and read_pickle()."""

import pandas as pd

from countries import data

dtypes = {
    "POP": "float64",
    "AREA": "float64",
    "GDP": "float64",
    "IND_DAY": "datetime64[ns]",
}
df = pd.DataFrame(data=data).T.astype(dtype=dtypes)
df.to_pickle("data.pickle")

df = pd.read_pickle("data.pickle")
print(df)
print(df.dtypes)
