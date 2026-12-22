"""Watch a Redis list of incoming IP addresses and flag hat bots.

Run this in its own shell, after send_ips.py and before send_bot_traffic.py.
Press Ctrl+C to stop the watcher and print the blocklist.
"""

import datetime
import ipaddress

import redis

# Where you put all the bad egg IP addresses
blocklist = set()
MAXVISITS = 15

ipwatcher = redis.Redis(db=5)

try:
    while True:
        _, addr = ipwatcher.blpop("ips")
        addr = ipaddress.ip_address(addr.decode("utf-8"))
        now = datetime.datetime.now(datetime.timezone.utc)
        addrts = f"{addr}:{now.minute}"
        n = ipwatcher.incrby(addrts, 1)
        if n >= MAXVISITS:
            print(f"Hat bot detected!:  {addr}")
            blocklist.add(addr)
        else:
            print(f"{now}:  saw {addr}")
        _ = ipwatcher.expire(addrts, 60)
except KeyboardInterrupt:
    print(f"\nblocklist: {blocklist}")
