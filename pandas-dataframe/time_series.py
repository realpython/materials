"""Working with time series: creating, slicing, resampling, and rolling."""

import pandas as pd

from temperatures import temp_c

dt = pd.date_range(start="2019-10-27 00:00:00.0", periods=24, freq="h")
print(dt)

temp = pd.DataFrame(data={"temp_c": temp_c}, index=dt)
print(temp)

# Indexing and slicing
print(temp["2019-10-27 05":"2019-10-27 14"])

# Resampling and rolling
print(temp.resample(rule="6h").mean())
print(temp.rolling(window=3).mean())
