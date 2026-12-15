"""Plotting with pandas DataFrames and Matplotlib."""

import matplotlib.pyplot as plt

from candidates import create_scores
from temperatures import create_temperatures

temp = create_temperatures()
temp.plot()
plt.show()

temp.plot().get_figure().savefig("temperatures.png")

df = create_scores()
df.loc[:, ["py-score", "total"]].plot.hist(bins=5, alpha=0.4)
plt.show()
