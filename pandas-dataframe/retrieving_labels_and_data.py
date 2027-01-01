"""Retrieving labels, data, data types, and size of a DataFrame."""

import numpy as np

from candidates import create_candidates

df = create_candidates()

# Labels as sequences
print(df.index)
print(df.columns)
print(repr(df.columns[1]))

df.index = np.arange(10, 17)
print(df.index)
print(df)

# Data as NumPy arrays
print(repr(df.to_numpy()))

# Data types
print(df.dtypes)

df_ = df.astype(dtype={"age": np.int32, "py-score": np.float32})
print(df_.dtypes)

# Size
print(df_.ndim)
print(df_.shape)
print(df_.size)
print(df_.memory_usage())
