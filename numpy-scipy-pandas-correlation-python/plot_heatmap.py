"""Draw a heatmap of a correlation matrix.

Covers the "Heatmaps of Correlation Matrices" section of
https://realpython.com/numpy-scipy-pandas-correlation-python/
"""

import matplotlib.pyplot as plt
import numpy as np

plt.style.use("ggplot")

xyz = np.array(
    [
        [10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
        [2, 1, 4, 5, 8, 12, 18, 25, 96, 48],
        [5, 3, 2, 1, 0, -2, -8, -11, -15, -16],
    ]
)

# Round the coefficients, since they're shown on the heatmap.
corr_matrix = np.corrcoef(xyz).round(decimals=2)
print(corr_matrix)

fig, ax = plt.subplots()
im = ax.imshow(corr_matrix)
im.set_clim(-1, 1)
ax.grid(False)
ax.xaxis.set(ticks=(0, 1, 2), ticklabels=("x", "y", "z"))
ax.yaxis.set(ticks=(0, 1, 2), ticklabels=("x", "y", "z"))
ax.set_ylim(2.5, -0.5)
for i in range(3):
    for j in range(3):
        ax.text(j, i, corr_matrix[i, j], ha="center", va="center", color="r")
cbar = ax.figure.colorbar(im, ax=ax, format="% .2f")
plt.show()
