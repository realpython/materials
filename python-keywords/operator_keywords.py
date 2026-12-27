def and_without_keyword(left, right):
    return left if not left else right


print(0 and 1, and_without_keyword(0, 1))
print(2 and 3, and_without_keyword(2, 3))

y, z = 0, 5
x = y and z
print(x)
x = y if not y else z
print(x)


def or_without_keyword(left, right):
    return left if left else right


print(0 or 1, or_without_keyword(0, 1))
print(2 or 3, or_without_keyword(2, 3))

val = ""  # Truthiness value is `False`
print(not val)

val = 5  # Truthiness value is `True`
print(not val)

name = "Chad"
print("c" in name)
print("C" in name)
