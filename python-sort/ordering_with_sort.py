# .sort() only exists for lists
tuple_val = (5, 1, 3, 5)
try:
    tuple_val.sort()
except AttributeError as error:
    print("AttributeError:", error)

# .sort() returns None and sorts the list in place
values_to_sort = list(tuple_val)
returned_from_sort = values_to_sort.sort()
print(returned_from_sort)
print(values_to_sort)

# .sort() takes the same keyword arguments as sorted()
numbers = [10, 3, 7]
numbers.sort(reverse=True)
print(numbers)

animals = ["ape", "Zebra", "elephant"]
animals.sort(key=str.lower)
print(animals)
