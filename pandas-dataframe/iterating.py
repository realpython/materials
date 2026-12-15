"""Iterating over a DataFrame with .items(), .iterrows(), and .itertuples()."""

from candidates import create_scores

df = create_scores()

for col_label, col in df.items():
    print(col_label, col, sep="\n", end="\n\n")

for row_label, row in df.iterrows():
    print(row_label, row, sep="\n", end="\n\n")

for row in df.loc[:, ["name", "city", "total"]].itertuples():
    print(row)
