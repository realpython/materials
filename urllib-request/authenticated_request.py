"""Authenticate a request with a bearer token."""

from request import make_request

token = "abcdefghijklmnopqrstuvwxyz"
headers = {"Authorization": f"Bearer {token}"}
print(make_request("https://httpbin.org/bearer", headers))
