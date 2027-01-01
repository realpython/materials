"""Validate a TOML configuration with structural pattern matching."""

from pathlib import Path

import tomli


def validate(config):
    match config:
        case {
            "user": {
                "player_x": {"color": str()},
                "player_o": {"color": str()},
            },
            "constant": {"board_size": int()},
            "server": {"url": str()},
        }:
            pass
        case _:
            raise ValueError(f"invalid configuration: {config}")


if __name__ == "__main__":
    path = Path(__file__).parent / "tic_tac_toe.toml"
    validate(tomli.loads(path.read_text(encoding="utf-8")))
    print("The configuration is valid")

    try:
        validate({"user": {}})
    except ValueError as error:
        print(error)
