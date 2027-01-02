empty = {}
try:
    empty["some key"]
except LookupError as exc:
    print("got exception", repr(exc))

print(issubclass(KeyError, LookupError))
