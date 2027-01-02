from collections import ChainMap

# Access keys
numbers = {"one": 1, "two": 2}
letters = {"a": "A", "b": "B"}

alpha_num = ChainMap(numbers, letters)
print(alpha_num["two"])
print(alpha_num.get("a"))

try:
    alpha_num["three"]
except KeyError as error:
    print(f"KeyError: {error}")

# Look up duplicate keys
for_adoption = {"dogs": 10, "cats": 7, "pythons": 3}
vet_treatment = {"dogs": 4, "cats": 3, "turtles": 1}
pets = ChainMap(for_adoption, vet_treatment)

print(pets["dogs"])
print(pets.get("cats"))
print(pets["turtles"])

# Iterate over a chain map
for key, value in pets.items():
    print(key, "->", value)

for key in pets:
    print(key, "->", pets[key])

for key in pets.keys():
    print(key, "->", pets[key])

for value in pets.values():
    print(value)

# Mutate a chain map, which only changes the first mapping
alpha_num = ChainMap(numbers, letters)
print(alpha_num)

# Add a new key-value pair
alpha_num["c"] = "C"
print(alpha_num)

# Update an existing key
alpha_num["b"] = "b"
print(alpha_num)

# Pop keys
print(alpha_num.pop("two"))
try:
    alpha_num.pop("a")
except KeyError as error:
    print(f"KeyError: {error}")

# Delete keys
del alpha_num["c"]
print(alpha_num)
try:
    del alpha_num["a"]
except KeyError as error:
    print(f"KeyError: {error}")

# Clear the dictionary
alpha_num.clear()
print(alpha_num)

# Use an empty first mapping to collect new keys
numbers = {"one": 1, "two": 2}
letters = {"a": "A", "b": "B"}

alpha_num = ChainMap({}, numbers, letters)
print(alpha_num)

alpha_num["comma"] = ","
alpha_num["period"] = "."
print(alpha_num)
