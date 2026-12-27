"""Compare the precision of float and Decimal when parsing TOML."""

from decimal import Decimal

import tomli

TOML_DATA = "ts = 2_459_772.084027777777778"

ts = tomli.loads(TOML_DATA)["ts"]
seconds = (ts - int(ts)) * 86_400
print(repr(ts))
print(repr(seconds))
print(repr(seconds - 7260))

ts = tomli.loads(TOML_DATA, parse_float=Decimal)["ts"]
seconds = (ts - int(ts)) * 86_400
print(repr(ts))
print(repr(seconds))
print(repr(seconds - 7260))
