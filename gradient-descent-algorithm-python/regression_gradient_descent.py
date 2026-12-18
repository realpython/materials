import numpy as np

from regression_data import ssr_gradient, x, y


def gradient_descent(
    gradient, x, y, start, learn_rate=0.1, n_iter=50, tolerance=1e-06
):
    vector = start
    for _ in range(n_iter):
        diff = -learn_rate * np.array(gradient(x, y, vector))
        if np.all(np.abs(diff) <= tolerance):
            break
        vector += diff
    return vector


if __name__ == "__main__":
    print(
        repr(
            gradient_descent(
                ssr_gradient,
                x,
                y,
                start=[0.5, 0.5],
                learn_rate=0.0008,
                n_iter=100_000,
            )
        )
    )
