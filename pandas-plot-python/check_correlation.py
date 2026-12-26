"""Look for a correlation between median earnings and unemployment.

Covers the "Check for Correlation" section of
https://realpython.com/pandas-plot-python/
"""

import matplotlib.pyplot as plt

from college_majors import df

ax = df.plot(x="Median", y="Unemployment_rate", kind="scatter")
print(repr(ax))

plt.show()
