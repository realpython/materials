x_vector = (1, 2, 3)
y_vector = (4, 5, 6)
print(sum(x * y for x, y in zip(x_vector, y_vector)))


def dot_product(x_vector, y_vector):
    if len(x_vector) != len(y_vector):
        raise ValueError("Vectors must have equal sizes")
    return sum(x * y for x, y in zip(x_vector, y_vector))


print(dot_product((1, 2, 3), (4, 5, 6)))
try:
    dot_product((1, 2, 3, 4), (5, 6, 3))
except ValueError as error:
    print(f"ValueError: {error}")
