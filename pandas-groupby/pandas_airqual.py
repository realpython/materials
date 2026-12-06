import pandas as pd

df = pd.read_csv(
    "groupby-data/airqual.csv",
    na_values=[-200],
    usecols=["Date", "Time", "CO(GT)", "T", "RH", "AH"],
)
df["tstamp"] = pd.to_datetime(
    df.pop("Date") + " " + df.pop("Time"), format="%m/%d/%y %H:%M:%S"
)
df = df.rename(
    columns={
        "CO(GT)": "co",
        "T": "temp_c",
        "RH": "rel_hum",
        "AH": "abs_hum",
    }
).set_index("tstamp")
