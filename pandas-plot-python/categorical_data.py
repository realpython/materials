"""Group the majors by category and compare the categories.

Covers the "Analyze Categorical Data" section of
https://realpython.com/pandas-plot-python/
"""

import matplotlib.pyplot as plt
import pandas as pd

from college_majors import df

# Grouping
cat_totals = df.groupby("Major_category")["Total"].sum().sort_values()
print(cat_totals)

ax = cat_totals.plot(kind="barh", fontsize=4)
print(repr(ax))

# Determining Ratios
small_cat_totals = cat_totals[cat_totals < 100_000]
big_cat_totals = cat_totals[cat_totals >= 100_000]

# Adding a new item "Other" with the sum of the small categories
small_sums = pd.Series([small_cat_totals.sum()], index=["Other"])
big_cat_totals = pd.concat([big_cat_totals, small_sums])

plt.figure()
ax = big_cat_totals.plot(kind="pie", label="")
print(repr(ax))

# Zooming in on Categories
engineering = df[df["Major_category"] == "Engineering"]
plt.figure()
ax = engineering["Median"].plot(kind="hist")
print(repr(ax))

plt.show()
