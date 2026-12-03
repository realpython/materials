from collections import ChainMap, OrderedDict, defaultdict
from types import MappingProxyType

# dict: Your go-to dictionary
phonebook = {
    "bob": 7387,
    "alice": 3719,
    "jack": 7052,
}
squares = {x: x * x for x in range(6)}
print(phonebook["alice"])
print(squares)

# collections.OrderedDict: Remember the insertion order of keys
d = OrderedDict(one=1, two=2, three=3)
print(d)
d["four"] = 4
print(d)
print(d.keys())

# collections.defaultdict: Return default values for missing keys
dd = defaultdict(list)
# Accessing a missing key creates it and initializes it
# using the default factory, list() in this example:
dd["dogs"].append("Rufus")
dd["dogs"].append("Kathrin")
dd["dogs"].append("Mr Sniffles")
print(dd["dogs"])

# collections.ChainMap: Search multiple dictionaries as a single mapping
dict1 = {"one": 1, "two": 2}
dict2 = {"three": 3, "four": 4}
chain = ChainMap(dict1, dict2)
print(chain)
# ChainMap searches each collection in the chain
# from left to right until it finds the key (or fails):
print(chain["three"])
print(chain["one"])
try:
    chain["missing"]
except KeyError as error:
    print(f"KeyError: {error}")

# types.MappingProxyType: A wrapper for making read-only dictionaries
writable = {"one": 1, "two": 2}
read_only = MappingProxyType(writable)
# The proxy is read-only:
print(read_only["one"])
try:
    read_only["one"] = 23
except TypeError as error:
    print(f"TypeError: {error}")
# Updates to the original are reflected in the proxy:
writable["one"] = 42
print(repr(read_only))
