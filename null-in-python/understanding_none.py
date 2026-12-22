def has_no_return():
    pass


# The REPL hides a bare None, but print() shows it
print(has_no_return())

print(None)

# print() itself returns None
print(print("Hello, World!"))

# None appears twice in the docs for list.sort
help(list.sort)
