"""Python's built-in counterparts to the C++ <algorithm> helpers."""

x = [1, 3, 6, 193]
print(6 in x)
print(7 in x)

y = {"Jim": "gray", "Zoe": "blond", "David": "brown"}
print("Jim" in y)
print("Fred" in y)
print("gray" in y)

name = "Fred"
if name not in y:
    print(f"{name} not found")

my_big_list = [10, 23, 875]
my_small_list = [1, 2, 8]
print(any([x < 3 for x in my_big_list]))
print(any([x < 3 for x in my_small_list]))

list_a = [1, 2, 9]
list_b = [1, 3, 9]
print(all([x % 2 for x in list_a]))
print(all([x % 2 for x in list_b]))
