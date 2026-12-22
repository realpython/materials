import sys


class DontAppend:
    pass


def good_function(new_elem=DontAppend, starter_list=None):
    if starter_list is None:
        starter_list = []
    if new_elem is not DontAppend:
        starter_list.append(new_elem)
    return starter_list


my_list = ["a", "b", "c", "d", "e"]
print(good_function(starter_list=my_list))
print(good_function(None, my_list))


class KeyNotFound:
    pass


my_dict = {"a": 3, "b": None}
for key in ["a", "b", "c"]:
    value = my_dict.get(key, KeyNotFound)
    if value is not KeyNotFound:
        print(f"{key}->{value}")

# Python 3.15 adds a built-in sentinel type
if sys.version_info >= (3, 15):
    DontAppend = sentinel("DontAppend")  # noqa: F821
    print(repr(DontAppend))
    print(DontAppend is None)
