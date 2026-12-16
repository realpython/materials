"""Shared time-series data: hourly temperatures on October 27, 2019."""

import pandas as pd

temp_c = [
    # fmt: off
    8.0,
    7.1,
    6.8,
    6.4,
    6.0,
    5.4,
    4.8,
    5.0,
    9.1,
    12.8,
    15.3,
    19.1,
    21.2,
    22.1,
    22.4,
    23.1,
    21.0,
    17.9,
    15.5,
    14.4,
    11.9,
    11.0,
    10.2,
    9.1,
    # fmt: on
]


def create_temperatures():
    """Return the hourly temperature DataFrame with a DatetimeIndex."""
    dt = pd.date_range(start="2019-10-27 00:00:00.0", periods=24, freq="h")
    return pd.DataFrame(data={"temp_c": temp_c}, index=dt)
