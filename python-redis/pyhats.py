"""PyHats.com: hashes, pipelines, and optimistic locking with WATCH."""

import logging
import random
from pprint import pprint

import redis

logging.basicConfig()


class OutOfStockError(Exception):
    """Raised when PyHats.com is all out of today's hottest hat"""


def buyitem(r: redis.Redis, itemid: str) -> None:
    with r.pipeline() as pipe:
        error_count = 0
        while True:
            try:
                # Get available inventory, watching for changes
                # related to this itemid before the transaction
                pipe.watch(itemid)
                nleft: bytes = r.hget(itemid, "quantity")
                if nleft > b"0":
                    pipe.multi()
                    pipe.hincrby(itemid, "quantity", -1)
                    pipe.hincrby(itemid, "npurchased", 1)
                    pipe.execute()
                    break
                else:
                    # Stop watching the itemid and raise to break out
                    pipe.unwatch()
                    raise OutOfStockError(f"Sorry, {itemid} is out of stock!")
            except redis.WatchError:
                # Log total num. of errors by this user to buy this item,
                # then try the same process again of WATCH/HGET/MULTI/EXEC
                error_count += 1
                logging.warning(
                    "WatchError #%d: %s; retrying", error_count, itemid
                )
    return None


random.seed(444)
hats = {
    f"hat:{random.getrandbits(32)}": i
    for i in (
        {
            "color": "black",
            "price": 49.99,
            "style": "fitted",
            "quantity": 1000,
            "npurchased": 0,
        },
        {
            "color": "maroon",
            "price": 59.99,
            "style": "hipster",
            "quantity": 500,
            "npurchased": 0,
        },
        {
            "color": "green",
            "price": 99.99,
            "style": "baseball",
            "quantity": 200,
            "npurchased": 0,
        },
    )
}

if __name__ == "__main__":
    r = redis.Redis(db=1)

    with r.pipeline() as pipe:
        for h_id, hat in hats.items():
            pipe.hset(h_id, mapping=hat)
        print(pipe.execute())
    print(r.bgsave())

    pprint(r.hgetall("hat:56854717"))
    print(r.keys())  # Careful on a big DB. keys() is O(N)

    print(r.hincrby("hat:56854717", "quantity", -1))
    print(r.hget("hat:56854717", "quantity"))
    print(r.hincrby("hat:56854717", "npurchased", 1))

    for _ in range(3):
        buyitem(r, "hat:56854717")
    print(r.hmget("hat:56854717", "quantity", "npurchased"))

    # Buy remaining 196 hats for item 56854717 and deplete stock to 0
    for _ in range(196):
        buyitem(r, "hat:56854717")
    print(r.hmget("hat:56854717", "quantity", "npurchased"))

    try:
        buyitem(r, "hat:56854717")
    except OutOfStockError as error:
        print(f"OutOfStockError: {error}")
