"""Writing and reading HTML files with .to_html() and read_html()."""

import pandas as pd

from countries import create_countries

df = create_countries()
df.to_html("data.html")

dfs = pd.read_html("data.html", index_col=0, parse_dates=["IND_DAY"])
print(len(dfs))
df = dfs[0]
print(df.dtypes)
print(df)
