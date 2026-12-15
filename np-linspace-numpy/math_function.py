"""Represent a mathematical function with increasing sampling."""

import matplotlib.pyplot as plt
import numpy as np

for sampling in (5, 10, 100):
    x_ = np.linspace(-5, 5, sampling)
    y_ = 4 * (x_**3) + 2 * (x_**2) + 5 * x_
    plt.plot(x_, y_)
    plt.title(f"Sampling: {sampling} points")
    plt.show()
