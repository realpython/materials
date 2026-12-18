"""Cache database example with Redis (Q7).

Requires a Redis server running on localhost:6379.
"""

from datetime import timedelta

import redis

# In a real web app, the connection settings come from your configuration
r = redis.Redis(decode_responses=True)


# Assume this is a getter handling a request
def get_name(request, *args, **kwargs):
    user_id = request.get("id")
    if user_id in r:
        return r.get(user_id)  # Assume that we have an {id: name} store
    else:
        # Get data from the main DB here, assume we already did it
        name = "Bob"
        # Set the value in the cache database, with an expiration time
        r.setex(user_id, timedelta(minutes=60), value=name)
        return name


if __name__ == "__main__":
    request = {"id": "42"}
    print(get_name(request))  # Cache miss: reads from the main DB
    print(get_name(request))  # Cache hit: reads from Redis
    print(r.ttl(request["id"]))  # Seconds until the cached name expires
