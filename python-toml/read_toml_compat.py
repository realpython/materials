"""Use tomllib when it's available and fall back to tomli otherwise."""

from pathlib import Path
from pprint import pp

try:
    import tomllib
except ModuleNotFoundError:
    import tomli as tomllib

path = Path(__file__).parent / "tic_tac_toe.toml"
with path.open(mode="rb") as fp:
    pp(tomllib.load(fp))
