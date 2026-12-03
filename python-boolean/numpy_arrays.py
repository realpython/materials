import textwrap

from numpy import array

x = array([0])
print(len(x))
print(bool(x))

y = array([0, 1])
try:
    bool(y)
except ValueError as exc:
    print("\n".join(textwrap.wrap(str(exc))))

try:
    bool(array([]))
except ValueError as exc:
    print(f"ValueError: {exc}")
