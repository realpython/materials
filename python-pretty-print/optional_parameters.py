"""Explore the optional parameters of pprint()."""

from pprint import pprint

from example_data import get_users

users = get_users()

print("depth=1:")
pprint(users, depth=1)

print("\ndepth=2:")
pprint(users, depth=2)

print("\nThe default indent:")
pprint(users[0], depth=1)

print("\nindent=4:")
pprint(users[0], depth=1, indent=4)

print("\nindent=4 with nested data:")
pprint(users[0], depth=2, indent=4)

print("\nThe default width:")
pprint(users[0])

for width in (160, 500, 5):
    print(f"\nwidth={width}:")
    pprint(users[0], width=width)

print("\nwidth=40:")
pprint(users, depth=1, width=40)

print("\nwidth=40 and compact=True:")
pprint(users, depth=1, width=40, compact=True)

print("\nstream writes to output.txt")
with open("output.txt", mode="w", encoding="utf-8") as file_object:
    pprint(users, stream=file_object)

print("\nsort_dicts=False:")
pprint(users[0], depth=1, sort_dicts=False)

print("\nunderscore_numbers=True:")
number_list = [123456789, 10000000000000]
pprint(number_list, underscore_numbers=True)
