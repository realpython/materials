"""Provoke status codes and send a custom User-Agent header."""

from request import make_request

print(make_request("https://httpbin.org/status/200"))
make_request("https://httpbin.org/status/403")

result = make_request(
    "https://www.httpbin.org/user-agent",
    {"User-Agent": "Real Python"},
)
if result is not None:
    body, response = result
    print(body)
