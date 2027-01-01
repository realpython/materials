"""Read TOML documents from a file and from a string."""

from pathlib import Path
from pprint import pp

import tomli

PATH = Path(__file__).parent / "tic_tac_toe.toml"

# Read a TOML file with load(), which needs a file opened in binary mode
with open(PATH, mode="rb") as fp:
    config = tomli.load(fp)

pp(config)
print(config["user"]["player_o"])
print(config["server"]["url"])

# Parse a TOML string with loads()
toml_str = """
offset_date-time_utc = 2021-01-12 00:23:45Z
potpourri = [
    "flower", 1749, { symbol = "X", color = "blue" }, 1994-02-14
]
"""
pp(tomli.loads(toml_str))

# Combine loads() with pathlib
pp(tomli.loads(PATH.read_text(encoding="utf-8")))
