"""Watch an object's reference count change as names come and go.

sys.getrefcount() counts its own argument too, so the numbers are one
higher than the drawings in the tutorial, but they move in the same way.
"""

import sys

x = "A long string"
print(sys.getrefcount(x))

y = x
print(sys.getrefcount(x))

del x
print(sys.getrefcount(y))

del y
