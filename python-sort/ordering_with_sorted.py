# Sorting numbers
numbers = [6, 9, 3, 1]
numbers_sorted = sorted(numbers)
print(numbers_sorted)
print(numbers)

# Sorting tuples and sets returns a list
numbers_tuple = (6, 9, 3, 1)
numbers_set = {5, 10, 1, 0}
numbers_tuple_sorted = sorted(numbers_tuple)
numbers_set_sorted = sorted(numbers_set)
print(numbers_tuple_sorted)
print(numbers_set_sorted)
print(tuple(numbers_tuple_sorted))
print(set(numbers_set_sorted))

# Sorting strings
string_number_value = "34521"
print(sorted(string_number_value))

string_value = "I like to sort"
print(sorted(string_value))

sorted_string = sorted(string_value.split())
print(sorted_string)
