def func(value):
    try:
        return float(value)
    except ValueError:
        return str(value)
    finally:
        print("Run this before returning")


print(repr(func(9)))
print(repr(func("one")))
