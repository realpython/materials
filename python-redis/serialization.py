"""Storing nested Python data in Redis: serialize it, or flatten the keys."""

import json
from collections.abc import MutableMapping
from pprint import pprint

import redis
import yaml

restaurant_484272 = {
    "name": "Ravagh",
    "type": "Persian",
    "address": {
        "street": {
            "line1": "11 E 30th St",
            "line2": "APT 1",
        },
        "city": "New York",
        "state": "NY",
        "zip": 10016,
    },
}


def setflat_skeys(
    r: redis.Redis,
    obj: dict,
    prefix: str,
    delim: str = ":",
    *,
    _autopfix="",
) -> None:
    """Flatten `obj` and set resulting field-value pairs into `r`.

    Calls `.set()` to write to Redis instance inplace and returns None.

    `prefix` is an optional str that prefixes all keys.
    `delim` is the delimiter that separates the joined, flattened keys.
    `_autopfix` is used in recursive calls to created de-nested keys.

    The deepest-nested keys must be str, bytes, float, or int.
    Otherwise a TypeError is raised.
    """
    allowed_vtypes = (str, bytes, float, int)
    for key, value in obj.items():
        key = _autopfix + key
        if isinstance(value, allowed_vtypes):
            r.set(f"{prefix}{delim}{key}", value)
        elif isinstance(value, MutableMapping):
            setflat_skeys(r, value, prefix, delim, _autopfix=f"{key}{delim}")
        else:
            raise TypeError(f"Unsupported value type: {type(value)}")


if __name__ == "__main__":
    r = redis.Redis(db=5)

    try:
        r.hset(484272, mapping=restaurant_484272)
    except redis.exceptions.DataError as error:
        print(f"DataError: {error}")

    # Option 1: Serialize the values into a string
    print(r.set(484272, json.dumps(restaurant_484272)))
    pprint(json.loads(r.get(484272)))
    print(yaml.dump(restaurant_484272))

    # Option 2: Use a delimiter in key strings
    print(r.flushdb())  # Flush database: clear old entries
    setflat_skeys(r, restaurant_484272, 484272)
    for key in sorted(r.keys("484272*")):  # Filter to this pattern
        print(f"{repr(key):35}{repr(r.get(key)):15}")
    print(r.get("484272:address:street:line1"))
