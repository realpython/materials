def bad_function(new_elem, starter_list=[]):
    starter_list.append(new_elem)
    return starter_list


my_list = ["a", "b", "c"]
print(bad_function("d", my_list))

# The default list is created once and reused on every call
print(bad_function("a"))
print(bad_function("b"))
print(bad_function("c"))


def good_function(new_elem, starter_list=None):
    if starter_list is None:
        starter_list = []
    starter_list.append(new_elem)
    return starter_list


print(good_function("e", my_list))
print(good_function("a"))
print(good_function("b"))
print(good_function("c"))
