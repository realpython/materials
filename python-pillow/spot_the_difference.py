"""Subtract one image from another using NumPy."""

import numpy as np
from PIL import Image

with Image.open("house_left.jpg") as left:
    left.load()
with Image.open("house_right.jpg") as right:
    right.load()

left_array = np.asarray(left)
right_array = np.asarray(right)

print(type(left_array))
print(type(right_array))

difference_array = right_array - left_array
print(type(difference_array))

difference = Image.fromarray(difference_array)
difference.show()
