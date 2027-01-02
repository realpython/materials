"""Get a pretty string with pformat() and change it before printing."""

from pprint import pformat

from example_data import get_users

users = get_users()

address = pformat(users[0]["address"])
chars_to_remove = ["{", "}", "'"]
for char in chars_to_remove:
    address = address.replace(char, "")

print(address)
