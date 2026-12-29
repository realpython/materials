"""Compare arrays with different shapes using broadcasting."""

import numpy as np
from scores import l_scores, n_scores

# Broadcast a scalar over an array
print(f"Newton's scores, at least 75:\n{np.maximum(n_scores, 75)!r}")

# Broadcast a one-dimensional array over a two-dimensional array
mean_l_scores = l_scores.mean(axis=0, dtype=np.int64)
print(f"\n{mean_l_scores = }")
print(f"Boosted scores:\n{np.maximum(mean_l_scores, l_scores)!r}")

# Explore the broadcasting rules with toy arrays
A = np.arange(24).reshape(2, 3, 4)
B = np.array(
    [
        [[-7, 11, 10, 2], [-6, 7, -2, 14], [7, 4, 4, -1]],
        [[18, 5, 22, 7], [25, 8, 15, 24], [31, 15, 19, 24]],
    ]
)
C = B[:, :1, :]
D = B[:, :1, :1]
E = B[:, 1:, :]

print(f"\nA, with shape {A.shape}:\n{A!r}")
for name, array in [("B", B), ("C", C), ("D", D)]:
    print(f"\n{name}, with shape {array.shape}:\n{array!r}")
    print(f"np.maximum(A, {name}):\n{np.maximum(A, array)!r}")

print(f"\nnp.maximum(A, 10):\n{np.maximum(A, 10)!r}")

# The second dimensions of A and E don't match, and neither is equal to 1
print(f"\nE, with shape {E.shape}:\n{E!r}")
try:
    np.maximum(A, E)
except ValueError as error:
    print(f"ValueError: {error}")
