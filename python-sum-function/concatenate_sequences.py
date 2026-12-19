num_lists = [[1, 2, 3], [4, 5, 6]]
print(sum(num_lists, start=[]))
print([1, 2, 3] + [4, 5, 6])  # Equivalent concatenation

num_tuples = ((1, 2, 3), (4, 5, 6))
print(sum(num_tuples, start=()))
print((1, 2, 3) + (4, 5, 6))  # Equivalent concatenation

# Strings don't work with sum()
num_strs = ["123", "456"]
try:
    sum(num_strs, "0")
except TypeError as error:
    print(f"TypeError: {error}")
