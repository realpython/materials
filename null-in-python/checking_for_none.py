import re

match = re.match(r"Goodbye", "Hello, World!")
if match is None:
    print("It doesn't match.")


class BrokenComparison:
    def __eq__(self, other):
        return True


b = BrokenComparison()
print(b == None)  # noqa: E711 - the equality operator can be fooled
print(b is None)  # The identity operator can't

some_result = None
if some_result:
    print("Got a result!")
else:
    print("No result.")

# None and these objects are all falsy
for falsy in [None, [], {}, set(), "", 0, False]:
    print(f"{falsy!r} -> {bool(falsy)}")
