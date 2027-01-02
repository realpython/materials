from collections import UserDict


class LowerDictFromDict(dict):
    def __setitem__(self, key, value):
        key = key.lower()
        super().__setitem__(key, value)


class LowerDict(UserDict):
    def __setitem__(self, key, value):
        key = key.lower()
        super().__setitem__(key, value)


# Subclassing dict skips .__setitem__() in the constructor and .update()
ordinals = LowerDictFromDict({"FIRST": 1, "SECOND": 2})
ordinals["THIRD"] = 3
ordinals.update({"FOURTH": 4})
print(ordinals)
print(isinstance(ordinals, dict))

# Subclassing UserDict lowercases every key
ordinals = LowerDict({"FIRST": 1, "SECOND": 2})
ordinals["THIRD"] = 3
ordinals.update({"FOURTH": 4})
print(ordinals)
print(isinstance(ordinals, dict))
