def add_one(x):
    # No return statement at all
    result = x + 1  # noqa: F841


value = add_one(5)
print(value)

return_value = print("Hello, World")
print(return_value)
