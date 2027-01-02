# Using or with Boolean expressions
exp1 = 1 == 2
print(exp1)
exp2 = 7 > 3
print(exp2)
print(exp1 or exp2)  # True, because exp2 is True
print(exp2 or exp1)  # Also True
exp3 = 3 < 1
print(exp1 or exp3)  # False, because both are False

# Using or with common objects
print(2 or 3)
print(5 or 0.0)
print([] or 3)
print(0 or {})

# Mixing Boolean expressions and objects
print(2 < 4 or 2)  # Case 1
print(2 < 4 or [])  # Case 2
print(5 > 10 or [])  # Case 3
print(5 > 10 or 4)  # Case 4
