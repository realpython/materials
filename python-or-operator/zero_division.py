# Guarding against zero division with an if statement
def divide(a, b):
    if not b == 0:
        return a / b


print(divide(15, 3))
print(divide(0, 3))
print(divide(15, 0))


# A similar result using the or operator (a demo, not a pattern to copy)
def divide(a, b):
    return b == 0 or a / b


print(divide(15, 3))
print(divide(0, 3))
print(divide(15, 0))
