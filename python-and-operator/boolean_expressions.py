# Getting started with the "and" operator
print(True and True)
print(False and False)
print(True and False)
print(False and True)

# Using "and" with Boolean expressions
print(5 == 3 + 2)
print(5 > 3)
print(5 < 3)
print(5 != 3)
print([5, 3] == [5, 3])
print("hi" == "hello")

print(5 > 3 and 5 == 3 + 2)
print(5 < 3 and 5 == 5)
print(5 == 5 and 5 != 5)
print(5 < 3 and 5 != 5)

print(5 > 3 and 5 == 3 + 2 and 5 != 3)
print(5 < 3 and 5 == 3 and 5 != 3)
