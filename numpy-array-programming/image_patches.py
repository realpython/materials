"""Compute the mean of each overlapping 10x10 patch of an image.

Compares a nested for loop with NumPy's stride_tricks. The tutorial
downloads the image from the U.S. Navy's Naval History and Heritage
Command. This folder ships a copy as lexington.png, so run the script from
this directory.
"""

import matplotlib.pyplot as plt
import numpy as np
from numpy.lib import stride_tricks
from skimage import io

np.set_printoptions(precision=4)

# Source: https://www.history.navy.mil/our-collections/photography/numerical-list-of-images/nara-series/80-g/80-G-410000/80-G-416362.html
img = io.imread("lexington.png", as_gray=True)

fig, ax = plt.subplots()
ax.imshow(img, cmap="gray")
ax.grid(False)

print(img.shape)
print(img.min(), img.max())
print(img[0, :10])  # First ten cells of the first row
print(img[-1, -10:])  # Last ten cells of the last row

print(img[:3, :3])
print(img[:3, :3].mean())

# Pure-Python approach with a nested for loop
size = 10
m, n = img.shape
mm, nn = m - size + 1, n - size + 1

patch_means = np.empty((mm, nn))
for i in range(mm):
    for j in range(nn):
        patch_means[i, j] = img[i : i + size, j : j + size].mean()

fig, ax = plt.subplots()
ax.imshow(patch_means, cmap="gray")
ax.grid(False)

# Vectorized approach with stride_tricks
shape = (img.shape[0] - size + 1, img.shape[1] - size + 1, size, size)
print(shape)
print(img.dtype)
print(img.nbytes)
print(img.strides)

strides = 2 * img.strides
print(strides)

patches = stride_tricks.as_strided(img, shape=shape, strides=strides)
print(patches.shape)
print(patches[0, 0].round(2))

veclen = size**2
print(patches.reshape(*patches.shape[:2], veclen).mean(axis=-1).shape)
print(patches.mean(axis=(-1, -2)).shape)

strided_means = patches.mean(axis=(-1, -2))
print(np.allclose(patch_means, strided_means))

plt.show()
