from my_dd import my_defaultdict

# Try out the custom class
dd_one = my_defaultdict(list)
print(dd_one)
print(dd_one["missing"])
print(dd_one)
dd_one.default_factory = int
print(dd_one["another_missing"])
print(dd_one)

dd_two = my_defaultdict(None)
try:
    dd_two["missing"]
except KeyError as error:
    print("KeyError:", error)


# Subclassing dict doesn't consistently call your special methods
class MyDict(dict):
    def __setitem__(self, key, value):
        super().__setitem__(key, None)


my_dict = MyDict(first=1)
print(my_dict)
my_dict["second"] = 2
print(my_dict)
print(my_dict.setdefault("third", 3))
print(my_dict)


# Subclassing UserDict does
class my_verbose_defaultdict(my_defaultdict):
    def __setitem__(self, key, value):
        print("__setitem__() gets called")
        super().__setitem__(key, None)


my_dict = my_verbose_defaultdict(list, first=1)
print(my_dict)
my_dict["second"] = 2
print(my_dict)
