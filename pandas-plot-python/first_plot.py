"""Create a first line plot and compare it with plain Matplotlib.

Covers the "Create Your First pandas Plot" and "Look Under the Hood:
Matplotlib" sections of https://realpython.com/pandas-plot-python/
"""

import matplotlib.pyplot as plt

from college_majors import df

# Create Your First pandas Plot
ax = df.plot(x="Rank", y=["P25th", "Median", "P75th"])
print(repr(ax))

# Look Under the Hood: Matplotlib
plt.figure()
lines = plt.plot(df["Rank"], df["P75th"])
print(repr(lines))

ax = df.plot(x="Rank", y="P75th")
print(repr(ax))

plt.show()
