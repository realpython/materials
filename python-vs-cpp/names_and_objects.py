"""Everything in Python is an object, and names are labels on those objects."""

a_list_object = list()
print(repr(a_list_object))

a_class_object = list
print(repr(a_class_object))


def say_hi(name):
    print(f"Hello, {name}")


a_function_object = say_hi
print(repr(a_function_object))

my_flexible_name = 1
print(repr(my_flexible_name))

my_flexible_name = "This is a string"
print(repr(my_flexible_name))

my_flexible_name = [3, "more info", 3.26]
print(repr(my_flexible_name))

my_flexible_name = print
print(repr(my_flexible_name))
