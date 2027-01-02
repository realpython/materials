"""Mimic a page scraper that blasts the site with 20 requests."""

import redis

r = redis.Redis(db=5)

for _ in range(20):
    r.lpush("ips", "104.174.118.18")
