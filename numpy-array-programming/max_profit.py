"""Find the maximum profit from one purchase and one sale.

Compares a pure-Python O(n) solution with a vectorized NumPy one, and
plots a quasi-realistic price history.
"""

from timeit import timeit

import matplotlib.pyplot as plt
import numpy as np

cummin = np.minimum.accumulate


def profit(prices):
    max_px = 0
    min_px = prices[0]
    for px in prices[1:]:
        min_px = min(min_px, px)
        max_px = max(px - min_px, max_px)
    return max_px


def profit_with_numpy(prices):
    """Price minus cumulative minimum price, element-wise."""
    prices = np.asarray(prices)
    return np.max(prices - cummin(prices))


print(profit((20, 18, 14, 17, 20, 21, 15)))

np.random.seed(444)

# Create mostly NaN array with a few 'turning points' (local min/max).
prices = np.full(100, fill_value=np.nan)
prices[[0, 25, 60, -1]] = [80.0, 30.0, 75.0, 50.0]

# Linearly interpolate the missing values and add some noise.
x = np.arange(len(prices))
is_valid = ~np.isnan(prices)
prices = np.interp(x=x, xp=x[is_valid], fp=prices[is_valid])
prices += np.random.randn(len(prices)) * 2

print(profit_with_numpy(prices))
print(np.allclose(profit_with_numpy(prices), profit(prices)))

seq = np.random.randint(0, 100, size=100000)
print(seq)

setup = (
    "from __main__ import profit_with_numpy, profit, seq; import numpy as np"
)
num = 250
pytime = timeit("profit(seq)", setup=setup, number=num)
nptime = timeit("profit_with_numpy(seq)", setup=setup, number=num)
print("Speed difference: {:0.1f}x".format(pytime / nptime))

# Warning! This isn't a fully correct solution, but it works for now.
# If the absolute min came after the absolute max, you'd have trouble.
mn = np.argmin(prices)
mx = mn + np.argmax(prices[mn:])
kwargs = {"markersize": 12, "linestyle": ""}

fig, ax = plt.subplots()
ax.plot(prices)
ax.set_title("Price History")
ax.set_xlabel("Time")
ax.set_ylabel("Price")
ax.plot(mn, prices[mn], color="green", **kwargs)
ax.plot(mx, prices[mx], color="red", **kwargs)
plt.show()
