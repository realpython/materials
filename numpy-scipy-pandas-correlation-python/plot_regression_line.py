"""Draw an x-y plot with the regression line and Pearson's r.

Covers the "X-Y Plots With a Regression Line" section of
https://realpython.com/numpy-scipy-pandas-correlation-python/
"""

import matplotlib.pyplot as plt
import numpy as np
import scipy.stats

plt.style.use("ggplot")

x = np.arange(10, 20)
y = np.array([2, 1, 4, 5, 8, 12, 18, 25, 96, 48])

# linregress() unpacks into exactly these five values.
slope, intercept, r, p, stderr = scipy.stats.linregress(x, y)
line = f"Regression line: y={intercept:.2f}+{slope:.2f}x, r={r:.2f}"
print(line)

fig, ax = plt.subplots()
ax.plot(x, y, linewidth=0, marker="s", label="Data points")
ax.plot(x, intercept + slope * x, label=line)
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.legend(facecolor="white")
plt.show()
