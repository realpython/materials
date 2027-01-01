my_list = ["a", "b", "c", "d", "e", None]
my_list.append("f")
print(my_list)

# Once my_list is None, it no longer knows how to .append()
my_list = None
try:
    my_list.append("g")
except AttributeError as error:
    print(f"AttributeError: {error}")
