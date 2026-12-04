"""Compute centroids and Euclidean distances, then assign K-Means labels."""

import matplotlib.pyplot as plt
import numpy as np


def get_labels(X, centroids) -> np.ndarray:
    return np.argmin(np.linalg.norm(X - centroids[:, None], axis=2), axis=0)


np.set_printoptions(precision=4)
np.random.seed(444)

tri = np.array([[1, 1], [3, 1], [2, 3]])
centroid = tri.mean(axis=0)
print(centroid)

trishape = plt.Polygon(tri, edgecolor="r", alpha=0.2, lw=5)
_, ax = plt.subplots(figsize=(4, 4))
ax.add_patch(trishape)
ax.set_ylim([0.5, 3.5])
ax.set_xlim([0.5, 3.5])
ax.scatter(*centroid, color="g", marker="D", s=70)
ax.scatter(*tri.T, color="b", s=70)

# Euclidean distance of each point from the origin
print(np.sum(tri**2, axis=1) ** 0.5)  # Or: np.sqrt(np.sum(np.square(tri), 1))
print(np.linalg.norm(tri, axis=1))

# Euclidean distance of each point from the centroid
print(np.linalg.norm(tri - centroid, axis=1))

X = np.repeat([[5, 5], [10, 10]], [5, 5], axis=0)
X = X + np.random.randn(*X.shape)  # 2 distinct "blobs"
centroids = np.array([[5, 5], [10, 10]])
print(X)
print(centroids)

print(centroids[:, None])
print(centroids[:, None].shape)

print(np.linalg.norm(X - centroids[:, None], axis=2).round(2))
print(np.argmin(np.linalg.norm(X - centroids[:, None], axis=2), axis=0))

labels = get_labels(X, centroids)
print(labels)

c1, c2 = ["#bc13fe", "#be0119"]  # https://xkcd.com/color/rgb/
llim, ulim = np.trunc([X.min() * 0.9, X.max() * 1.1])

_, ax = plt.subplots(figsize=(5, 5))
ax.scatter(*X.T, c=np.where(labels, c2, c1), alpha=0.4, s=80)
ax.scatter(*centroids.T, c=[c1, c2], marker="s", s=95, edgecolor="yellow")
ax.set_ylim([llim, ulim])
ax.set_xlim([llim, ulim])
ax.set_title("One K-Means Iteration: Predicted Classes")
plt.show()
