"""Compare object identities with the is operator and id()."""

import sys

# Build the values at run time. If you wrote the literals directly in a
# script, then Python would reuse one object for identical constants.
a = int("256")
b = int("256")
print(f"{a} is {b}: {a is b}")  # Interned on every Python 3 version

a = int("257")
b = int("257")
print(f"{a} is {b}: {a is b}")  # True on Python 3.15+, False before

a = int("1025")
b = int("1025")
print(f"{a} is {b}: {a is b}")  # Outside the cache on every version
print(f"id(a) = {id(a)}")
print(f"id(b) = {id(b)}")

a = " ".join(["hello", "world"])
b = " ".join(["hello", "world"])
print(f"Fresh strings: a is b -> {a is b}")
print(f"id(a) = {id(a)}")
print(f"id(b) = {id(b)}")

a = sys.intern(a)
b = sys.intern(b)
print(f"Interned strings: a is b -> {a is b}")
print(f"id(a) = {id(a)}")
print(f"id(b) = {id(b)}")
