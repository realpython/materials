from collections import defaultdict

print(issubclass(defaultdict, dict))

# Correct instantiation
def_dict = defaultdict(list)  # Pass list to .default_factory
def_dict["one"] = 1  # Add a key-value pair
print(def_dict["missing"])  # Access a missing key returns an empty list
def_dict["another_missing"].append(4)  # Modify a missing key
print(def_dict)

# Wrong instantiation
try:
    defaultdict(list())
except TypeError as error:
    print("TypeError:", error)

# defaultdict vs dict
print(set(dir(defaultdict)) - set(dir(dict)))

std_dict = dict(numbers=[1, 2, 3], letters=["a", "b", "c"])
def_dict = defaultdict(list, numbers=[1, 2, 3], letters=["a", "b", "c"])
print(std_dict == def_dict)

dd = defaultdict(list, numbers=[1, 2, 3])
merged = dd | {"letters": ["a", "b", "c"]}
print(merged)
print(merged["missing"])

# defaultdict.default_factory
dd = defaultdict()
try:
    dd["missing_key"]
except KeyError as error:
    print("KeyError:", error)

dd = defaultdict(list, letters=["a", "b", "c"])
print(dd.default_factory)
print(dd["numbers"])
dd["numbers"].append(1)
dd["numbers"] += [2, 3]
print(dd)

try:
    defaultdict(0)
except TypeError as error:
    print("TypeError:", error)

dd = defaultdict(list)
print(dd["missing"])  # Calls dd.__getitem__("missing")
print(dd.get("another_missing"))  # Doesn't call dd.__getitem__()
print(dd)

dd["string"] = "some string"
print(dd["list"])
print(dd)

dd.default_factory = str
print(repr(dd["missing_key"]))

# defaultdict vs dict.setdefault()
d = dict()
print(d.setdefault("missing_key", []))
print(d)

dd = defaultdict(list)
print(dd["missing_key"])
print(dd)
