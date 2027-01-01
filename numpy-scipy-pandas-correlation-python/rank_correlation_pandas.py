"""Calculate Spearman's rho and Kendall's tau with pandas.

Covers the "Rank Correlation: pandas Implementation" section of
https://realpython.com/numpy-scipy-pandas-correlation-python/
"""

import pandas as pd

x = pd.Series(range(10, 20))
y = pd.Series([2, 1, 4, 5, 8, 12, 18, 25, 96, 48])
z = pd.Series([5, 3, 2, 1, 0, -2, -8, -11, -15, -16])
xy = pd.DataFrame({"x-values": x, "y-values": y})
xyz = pd.DataFrame({"x-values": x, "y-values": y, "z-values": z})

# Pass method="spearman" to get Spearman's rho.
print(f'x.corr(y, method="spearman") = {x.corr(y, method="spearman")!r}')
print('\nxy.corr(method="spearman") =')
print(xy.corr(method="spearman"))
print('\nxyz.corr(method="spearman") =')
print(xyz.corr(method="spearman"))
print('\nxy.corrwith(z, method="spearman") =')
print(xy.corrwith(z, method="spearman"))

# Pass method="kendall" to get Kendall's tau.
print(f'\nx.corr(y, method="kendall") = {x.corr(y, method="kendall")!r}')
print('\nxy.corr(method="kendall") =')
print(xy.corr(method="kendall"))
print('\nxyz.corr(method="kendall") =')
print(xyz.corr(method="kendall"))
print('\nxy.corrwith(z, method="kendall") =')
print(xy.corrwith(z, method="kendall"))
