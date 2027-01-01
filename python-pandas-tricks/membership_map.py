"""Bin the values of a Series by group membership with Series.map()."""

from typing import Any

import pandas as pd


def membership_map(
    s: pd.Series, groups: dict, fillvalue: Any = -1
) -> pd.Series:
    # Reverse & expand the dictionary key-value pairs
    groups = {x: k for k, v in groups.items() for x in v}
    return s.map(groups).fillna(fillvalue)


if __name__ == "__main__":
    countries = pd.Series(
        [
            "United States",
            "Canada",
            "Mexico",
            "Belgium",
            "United Kingdom",
            "Thailand",
        ]
    )
    groups = {
        "North America": ("United States", "Canada", "Mexico", "Greenland"),
        "Europe": ("France", "Germany", "United Kingdom", "Belgium"),
    }
    print(membership_map(countries, groups, fillvalue="other"))
