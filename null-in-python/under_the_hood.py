import builtins
import types

print(type(None))

# In a script, __builtins__ may be a dict, so import the module instead
print("None" in dir(builtins))
print(builtins.ArithmeticError)
print(getattr(builtins, "None"))

# NoneType isn't a built-in name, but types.NoneType is the same class
print(types.NoneType is type(None))

# None is a singleton
my_None = type(None)()
print(my_None)
print(my_None is None)
print(id(None) == id(my_None))

# You can't modify None or NoneType
for target in (None, type(None)):
    try:
        setattr(target, "age", 5)
    except (AttributeError, TypeError) as error:
        print(f"{type(error).__name__}: {error}")

# You can't subclass NoneType, either
try:

    class MyNoneType(type(None)):
        pass

except TypeError as error:
    print(f"TypeError: {error}")
