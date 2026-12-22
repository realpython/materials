from operator import gt, lt


def min_max(*args, operator, key=None, default=None):
    if len(args) == 1:
        try:
            values = list(args[0])  # Also check if the object is iterable
        except TypeError:
            raise TypeError(
                f"{type(args[0]).__name__} object is not iterable"
            ) from None
    else:
        values = args

    if not values:
        if default is None:
            raise ValueError("args is an empty sequence")
        return default

    if key is None:
        keys = values
    else:
        if callable(key):
            keys = [key(value) for value in values]
        else:
            raise TypeError(f"{type(key).__name__} object is not a callable")

    extreme_key, extreme_value = keys[0], values[0]
    for key, value in zip(keys[1:], values[1:]):
        if operator(key, extreme_key):
            extreme_key = key
            extreme_value = value
    return extreme_value


def custom_min(*args, key=None, default=None):
    return min_max(*args, operator=lt, key=key, default=default)


def custom_max(*args, key=None, default=None):
    return min_max(*args, operator=gt, key=key, default=default)


if __name__ == "__main__":
    print(custom_min([3, 5, 9, 1, -5]))
    print(custom_max(3, 5, 9, 1, -5))
    print(repr(custom_min(["20", "3", "35", "7"], key=int)))
    print(repr(custom_max(["20", "3", "35", "7"], key=int)))
    print(custom_min([], default=42))
    print(custom_max([], default=42))
