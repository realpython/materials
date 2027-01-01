print(not True)
print(not False)

# Use "not" with Boolean expressions
x = 2
y = 5
print(x > y)
print(not x > y)

# Operator precedence
print(not True == False)  # noqa: E712
try:
    eval("False == not True")
except SyntaxError as error:
    print(f"SyntaxError: {error.msg}")
print(False == (not True))  # noqa: E712

# Use "not" with numeric values
print(not 0)
print(not 42)
print(not 0.0)
print(not 42.0)
print(not complex(0, 0))
print(not complex(42, 1))

# Use "not" with strings
print(not "")
print(not "Hello")

# Use "not" with other data types
print(not [])
print(not [1, 2, 3])
print(not {})
print(not {"one": 1, "two": 2})

# Compare "not" with "and" and "or"
print(0 and 42)
print(True and False)
print(True and 42 > 27)

print(0 or 42)
print(True or False)
print(False or 42 < 27)

print(not 0)
print(not 42)
print(not True)
