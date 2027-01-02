"""Explore the distribution of median earnings and inspect the outliers.

Covers the "Survey Your Data" section of
https://realpython.com/pandas-plot-python/
"""

import matplotlib.pyplot as plt

from college_majors import df

# Distributions and Histograms
median_column = df["Median"]
print(type(median_column))

ax = median_column.plot(kind="hist")
print(repr(ax))

# Outliers
top_5 = df.sort_values(by="Median", ascending=False).head()
ax = top_5.plot(x="Major", y="Median", kind="bar", rot=5, fontsize=4)
print(repr(ax))

top_medians = df[df["Median"] > 60000].sort_values("Median")
ax = top_medians.plot(x="Major", y=["P25th", "Median", "P75th"], kind="bar")
print(repr(ax))

plt.show()
