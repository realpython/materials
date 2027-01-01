matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]


def flatten_list(a_list):
    flat = []
    for sublist in a_list:
        flat += sublist
    return flat


print(flatten_list(matrix))

# Using sum()
print(sum(matrix, []))


# Using a list comprehension
def flatten_list_comprehension(a_list):
    return [item for sublist in a_list for item in sublist]


print(flatten_list_comprehension(matrix))


# Using a nested loop and .append()
def flatten_list_append(a_list):
    flat = []
    for sublist in a_list:
        for item in sublist:
            flat.append(item)
    return flat


print(flatten_list_append(matrix))
