"""Synthetic regression data shared by the Keras and tf.Module examples."""

import numpy as np

rng = np.random.default_rng(seed=42)

X_train = rng.standard_normal((100, 10)).astype("float32")
true_weights = rng.standard_normal((10, 1)).astype("float32")
noise = 0.1 * rng.standard_normal((100, 1)).astype("float32")
y_train = X_train @ true_weights + noise
