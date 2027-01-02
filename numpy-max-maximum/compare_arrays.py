"""Compare two arrays element by element with np.maximum()."""

import numpy as np
from scores import l_scores, n_scores

print(f"{l_scores.shape = }")
print(f"Higher scores:\n{np.maximum(n_scores, l_scores)!r}")

# Compare the best test results in each class
best_n = n_scores.max(axis=0)
best_l = l_scores.max(axis=0)
print(f"\n{best_n = }")
print(f"{best_l = }")
print(f"{np.maximum(best_n, best_l) = }")

# Do the same without the intermediate arrays
best_scores = np.maximum(n_scores.max(axis=0), l_scores.max(axis=0))
print(f"{best_scores = }")
