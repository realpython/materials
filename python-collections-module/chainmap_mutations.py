from collections import ChainMap

numbers = {"one": 1, "two": 2}
letters = {"a": "A", "b": "B"}

alpha_nums = ChainMap(numbers, letters)
print(alpha_nums)

# Add a new key-value pair
alpha_nums["c"] = "C"
print(alpha_nums)

# Pop a key that exists in the first dictionary
print(alpha_nums.pop("two"))
print(alpha_nums)

# Delete keys that don't exist in the first dict but do in others
try:
    del alpha_nums["a"]
except KeyError as error:
    print(f"KeyError: {error}")

# Clear the dictionary
alpha_nums.clear()
print(alpha_nums)
