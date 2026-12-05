"""Shared example data: the job candidates used throughout the tutorial."""

import numpy as np
import pandas as pd

data = {
    "name": ["Xavier", "Ann", "Jana", "Yi", "Robin", "Amal", "Nori"],
    "city": [
        "Mexico City",
        "Toronto",
        "Prague",
        "Shanghai",
        "Manchester",
        "Cairo",
        "Osaka",
    ],
    "age": [41, 28, 33, 34, 38, 31, 37],
    "py-score": [88.0, 79.0, 81.0, 80.0, 68.0, 61.0, 84.0],
}
row_labels = [101, 102, 103, 104, 105, 106, 107]


def create_candidates():
    """Return the DataFrame from the first section of the tutorial."""
    return pd.DataFrame(data=data, index=row_labels)


def create_scores(with_total=True):
    """Return the DataFrame as it looks after "Inserting and Deleting Data".

    With ``with_total=True``, it also has the weighted ``total`` column from
    "Applying NumPy and SciPy Functions".
    """
    df = create_candidates()
    df.index = np.arange(10, 17)
    df["js-score"] = np.array([71.0, 95.0, 88.0, 79.0, 91.0, 91.0, 80.0])
    df.insert(
        loc=4,
        column="django-score",
        value=np.array([86.0, 81.0, 78.0, 88.0, 74.0, 70.0, 81.0]),
    )
    df = df.drop(labels="age", axis=1)
    if with_total:
        df["total"] = np.average(
            df.iloc[:, 2:5], axis=1, weights=[0.4, 0.3, 0.3]
        )
    return df
