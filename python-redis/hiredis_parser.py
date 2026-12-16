"""Show which parser redis-py picked for a new connection.

With hiredis installed, you'll see _HiredisParser. Without it, _RESP3Parser.
"""

import redis

r = redis.Redis()
print(type(r.connection_pool.get_connection()._parser))
