"""Calculate the three correlation coefficients with pandas.

Covers the "Example: pandas Correlation Calculation" section of
https://realpython.com/numpy-scipy-pandas-correlation-python/
"""

import pandas as pd

x = pd.Series(range(10, 20))
y = pd.Series([2, 1, 4, 5, 8, 12, 18, 25, 96, 48])
print("x =")
print(x)
print("\ny =")
print(y)

# .corr() calculates all three coefficients. Choose one with method.
print("\nCorrelation coefficients:")
print(f"x.corr(y) =                   {x.corr(y)!r}")  # Pearson's r
print(f"y.corr(x) =                   {y.corr(x)!r}")
print(f'x.corr(y, method="spearman") = {x.corr(y, method="spearman")!r}')
print(f'x.corr(y, method="kendall") =  {x.corr(y, method="kendall")!r}')
