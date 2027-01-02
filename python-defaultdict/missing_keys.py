# Use .setdefault()
a_dict = {}
try:
    a_dict["missing_key"]
except KeyError as error:
    print("KeyError:", error)

print(a_dict.setdefault("missing_key", "default value"))
print(a_dict["missing_key"])
print(a_dict.setdefault("missing_key", "another default value"))
print(a_dict)

# Use .get()
a_dict = {}
print(a_dict.get("missing_key", "default value"))
print(a_dict)

# Use the key in dict idiom
a_dict = {}
if "key" in a_dict:
    # Do something with 'key'...
    print(a_dict["key"])
else:
    a_dict["key"] = "default value"
print(a_dict)

# Use a try and except block
a_dict = {}
try:
    # Do something with 'key'...
    print(a_dict["key"])
except KeyError:
    a_dict["key"] = "default value"
print(a_dict)
