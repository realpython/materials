"""Call the C add_one() function with a real pointer through ctypes.

Build libadd1.so first:

    $ gcc -c -Wall -Werror -fpic add.c
    $ gcc -shared -o libadd1.so add.o
"""

import ctypes

add_lib = ctypes.CDLL("./libadd1.so")
add_one = add_lib.add_one
add_one.argtypes = [ctypes.POINTER(ctypes.c_int)]
add_one.restype = None

try:
    add_one(1)
except ctypes.ArgumentError as error:
    print(f"ctypes.ArgumentError: {error}")

x = ctypes.c_int()
print(x)
add_one(ctypes.byref(x))
print(x)
