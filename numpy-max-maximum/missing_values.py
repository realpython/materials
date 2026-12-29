"""Handle missing values when finding maximum values."""

import numpy as np
from temperatures import temperatures_week_1, temperatures_week_2

print("In a single array:")
print(f"{temperatures_week_1.size = }")
print(f"{temperatures_week_1.max() = }")
print(f"{np.nanmax(temperatures_week_1) = }")

print("\nAcross two arrays:")
print(f"maximum: {np.maximum(temperatures_week_1, temperatures_week_2)!r}")
print(f"fmax: {np.fmax(temperatures_week_1, temperatures_week_2)!r}")
