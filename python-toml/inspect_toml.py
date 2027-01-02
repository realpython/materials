"""Explore the custom data types that tomlkit uses."""

from pathlib import Path

import tomlkit

path = Path(__file__).parent / "tic-tac-toe-config.toml"
with open(path, mode="rt", encoding="utf-8") as fp:
    config = tomlkit.load(fp)

print(type(config))

color = config["user"]["player_o"]["color"]
print(repr(color))
print(type(color))
print(repr(color.upper()))

print(repr(config["user"]["ai_skill"].trivia.comment))
print(repr(config["user"]["player_x"].trivia.indent))

print(config["board_size"] ** 2)
print(isinstance(config["board_size"], int))
print(type(config["board_size"].unwrap()))
