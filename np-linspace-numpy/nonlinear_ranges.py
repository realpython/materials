"""Create logarithmic and other non-evenly spaced ranges."""

import numpy as np

# Logarithmic spaces
print(np.logspace(0, 4, 5))
print(np.logspace(1, 10, 20, base=np.e))

# Transform a linear space into a nonlinear one
x_ = np.linspace(1, 10, 10)
print(x_)

x_ = x_**2
print(x_)
