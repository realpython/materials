"""Update an existing TOML document without losing its style."""

from pathlib import Path

import tomlkit
from tomlkit import aot, comment, inline_table, nl, table
from tomlkit.exceptions import KeyAlreadyPresent

path = Path(__file__).parent / "tic-tac-toe-config.toml"
with open(path, mode="rt", encoding="utf-8") as fp:
    config = tomlkit.load(fp)

config.add("app_name", "Tic-Tac-Toe")

# You can't use .add() to update the value of an existing key
try:
    config["user"].add("ai_skill", 0.6)
except KeyAlreadyPresent as error:
    print(f"KeyAlreadyPresent: {error}")

config["user"]["ai_skill"] = 0.6

player_data = [
    {"user": "gah", "first_name": "Geir Arne", "last_name": "Hjelle"},
    {
        "user": "tompw",
        "first_name": "Tom",
        "last_name": "Preston-Werner",
    },
]

players = aot()
for player in player_data:
    players.append(
        table()
        .add("username", player["user"])
        .add(
            "name",
            inline_table()
            .add("first", player["first_name"])
            .add("last", player["last_name"]),
        )
    )

config.add(nl()).add(comment("Players")).add("players", players)

# The tutorial overwrites the original file. This script writes to a new
# file instead, so that you can run it several times and compare the two.
with open("updated_config.toml", mode="wt", encoding="utf-8") as fp:
    tomlkit.dump(config, fp)

print(tomlkit.dumps(config))
