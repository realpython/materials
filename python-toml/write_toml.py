"""Write a nested dictionary as TOML with to_toml and with tomli_w."""

import to_toml
import tomli
import tomli_w

config = {
    "user": {
        "player_x": {"symbol": "X", "color": "blue", "ai": True},
        "player_o": {"symbol": "O", "color": "green", "ai": False},
        "ai_skill": 0.85,
    },
    "board_size": 3,
    "server": {"url": "https://tictactoe.example.com"},
}

print("# Handwritten to_toml.dumps()")
print(to_toml.dumps(config))

print("\n# tomli_w.dumps()")
print(tomli_w.dumps(config))

# Write directly to a file, which must be opened in binary mode
with open("dumped_config.toml", mode="wb") as fp:
    tomli_w.dump(config, fp)

# Compatible data survives a round trip through TOML
data = {"fortytwo": 42}
print(tomli.loads(tomli_w.dumps(data)) == data)

# TOML doesn't support keys that aren't strings
try:
    tomli_w.dumps({1: "one", 2: "two"})
except TypeError as error:
    print(f"TypeError: {error}")
