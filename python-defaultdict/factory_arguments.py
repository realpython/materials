from collections import defaultdict
from functools import partial


def factory(arg):
    # Do some processing here...
    result = arg.upper()
    return result


# Use lambda
def_dict = defaultdict(lambda: factory("default value"))
print(def_dict["missing"])
def_dict.default_factory = lambda: factory("another default value")
print(def_dict["another_missing"])

lst = [1, 1, 2, 1, 2, 2, 3, 4, 3, 3, 4, 4]
def_dict = defaultdict(lambda: 1)
for number in lst:
    def_dict[number] *= number
print(def_dict)

# Use functools.partial()
def_dict = defaultdict(partial(factory, "default value"))
print(def_dict["missing"])
def_dict.default_factory = partial(factory, "another default value")
print(def_dict["another_missing"])
