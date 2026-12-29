"""Find the maximum values in a single array with max()."""

import numpy as np
from scores import n_scores

print(f"{n_scores.size = }, {n_scores.shape = }")

print(f"\nTop score overall: {n_scores.max()!r}")
print(f"Top score per test: {n_scores.max(axis=0)!r}")
print(f"Top score per student: {n_scores.max(axis=1)!r}")

# Exclude the first and last tests
filtered_scores = n_scores[:, 1:-1]
print(f"\n{filtered_scores.shape = }")
print(f"filtered_scores:\n{filtered_scores!r}")
print(f"{filtered_scores.max(axis=1) = }")
print(f"{n_scores[:, 1:-1].max(axis=1) = }")

# Find the index of the best student on each test
print(f"\n{n_scores.argmax(axis=0) = }")

# The method, the function, and its alias are equivalent
print(f"\n{n_scores.max(axis=1) = }")
print(f"{np.max(n_scores, axis=1) = }")
print(f"{np.amax(n_scores, axis=1) = }")
