import statistics

import numpy as np

from abalone import load_features_and_target

# Euclidean distance between two vectors
a = np.array([2, 2])
b = np.array([4, 4])
print(repr(np.linalg.norm(a - b)))

# Predict the age of a new abalone from its three nearest neighbors
X, y = load_features_and_target()
new_data_point = np.array(
    [
        0.569552,
        0.446407,
        0.154437,
        1.016849,
        0.439051,
        0.222526,
        0.291208,
    ]
)
distances = np.linalg.norm(X - new_data_point, axis=1)

k = 3
nearest_neighbor_ids = distances.argsort()[:k]
print(repr(nearest_neighbor_ids))

nearest_neighbor_rings = y[nearest_neighbor_ids]
print(repr(nearest_neighbor_rings))

prediction = nearest_neighbor_rings.mean()
print(prediction)

# For classification, take the mode of the neighbors instead of the mean
class_neighbors = ["A", "B", "B", "C"]
print(repr(statistics.mode(class_neighbors)))
