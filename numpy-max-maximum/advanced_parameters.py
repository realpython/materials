"""Reuse memory with out, and filter arrays with where and initial."""

import numpy as np
from scores import n_scores
from temperatures import temperatures_week_1, temperatures_week_2

# Store the result in a pre-allocated array
temperature_buffer = np.empty(7, dtype=np.float32)
np.maximum(temperatures_week_1, temperatures_week_2, out=temperature_buffer)
print(f"{temperature_buffer.shape = }")
print(f"temperature_buffer:\n{temperature_buffer!r}")

# Without an initial value, rows with no score of 60 or better are a problem
try:
    n_scores.max(axis=1, where=(n_scores >= 60))
except ValueError as error:
    print(f"\nValueError: {error}")

top_scores = n_scores.max(axis=1, where=(n_scores >= 60), initial=60)
print(f"\n{top_scores = }")
