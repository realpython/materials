"""Compress values client-side with bzip2 before storing them in Redis."""

import bz2

import redis

r = redis.Redis(db=5)

blob = "i have a lot to talk about" * 10000
print(len(blob.encode("utf-8")))

# Set the compressed string as value
print(r.set("msg:500", bz2.compress(blob.encode("utf-8"))))
print(r.get("msg:500")[:24])
print(len(r.get("msg:500")))
print(260_000 / len(r.get("msg:500")))  # Magnitude of savings

# Get and decompress the value, then confirm it's equal to the original
rblob = bz2.decompress(r.get("msg:500")).decode("utf-8")
print(rblob == blob)
