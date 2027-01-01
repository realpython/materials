"""Compare print(), pprint(), and pp()."""

from pprint import pp, pprint

from example_data import get_users

users = get_users()

print("A for loop with print():")
for user in users:
    print(user)

print("\npprint() sorts the dictionary keys:")
pprint(users)

print("\npp() keeps the insertion order:")
pp(users)
