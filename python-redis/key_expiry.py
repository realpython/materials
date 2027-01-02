"""Setting, inspecting, and expiring keys with a time-to-live."""

import time
from datetime import timedelta

import redis

r = redis.Redis(db=1)

# SET with EX: set a value that expires
print(
    r.set(
        "runner",
        "now you see me, now you don't",
        ex=timedelta(minutes=1),
    )
)
print(r.ttl("runner"))  # "Time To Live", in seconds
print(r.pttl("runner"))  # Like ttl, but milliseconds

print(r.get("runner"))  # Not expired yet
print(r.expire("runner", timedelta(seconds=3)))  # Set new expire window
time.sleep(4)
print(r.get("runner"))
print(r.exists("runner"))  # Key & value are both gone (expired)
