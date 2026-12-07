"""Create evenly spaced ranges and customize them with np.linspace()."""

import numpy as np

# The start and stop parameters, with the default of 50 samples
print(np.linspace(1, 10))

# Set the number of samples with num
print(np.linspace(1, 10, num=10))
print(np.linspace(-10, 10, 25))

# Change the sampling, or resolution, of the range
print(np.linspace(-5, 5, 10))
print(np.linspace(-5, 5, 100))
print(np.linspace(start=-5, stop=5, num=10))
print(np.linspace(-5.2, 7.7, 30))
