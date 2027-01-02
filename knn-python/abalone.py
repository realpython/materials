import pandas as pd

URL = (
    "https://archive.ics.uci.edu/ml/machine-learning-databases"
    "/abalone/abalone.data"
)
COLUMNS = [
    "Sex",
    "Length",
    "Diameter",
    "Height",
    "Whole weight",
    "Shucked weight",
    "Viscera weight",
    "Shell weight",
    "Rings",
]


def load_abalone():
    abalone = pd.read_csv(URL, header=None)
    abalone.columns = COLUMNS
    return abalone.drop("Sex", axis=1)


def load_features_and_target():
    abalone = load_abalone()
    X = abalone.drop("Rings", axis=1).values
    y = abalone["Rings"].values
    return X, y
