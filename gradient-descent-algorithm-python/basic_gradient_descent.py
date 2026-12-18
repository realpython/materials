import numpy as np


def gradient_descent(gradient, start, learn_rate, n_iter=50, tolerance=1e-06):
    vector = start
    for _ in range(n_iter):
        diff = -learn_rate * gradient(vector)
        if np.all(np.abs(diff) <= tolerance):
            break
        vector += diff
    return vector


if __name__ == "__main__":
    # Minimize C = v², whose gradient is 2v
    print(
        gradient_descent(gradient=lambda v: 2 * v, start=10.0, learn_rate=0.2)
    )
    print(
        gradient_descent(gradient=lambda v: 2 * v, start=10.0, learn_rate=0.8)
    )
    print(
        gradient_descent(
            gradient=lambda v: 2 * v, start=10.0, learn_rate=0.005
        )
    )
    for n_iter in (100, 1000, 2000):
        print(
            gradient_descent(
                gradient=lambda v: 2 * v,
                start=10.0,
                learn_rate=0.005,
                n_iter=n_iter,
            )
        )

    # Minimize v⁴ − 5v² − 3v, which has a local and a global minimum
    print(
        gradient_descent(
            gradient=lambda v: 4 * v**3 - 10 * v - 3, start=0, learn_rate=0.2
        )
    )
    print(
        gradient_descent(
            gradient=lambda v: 4 * v**3 - 10 * v - 3, start=0, learn_rate=0.1
        )
    )

    # Minimize v − log(v)
    print(
        gradient_descent(
            gradient=lambda v: 1 - 1 / v, start=2.5, learn_rate=0.5
        )
    )

    # Minimize v₁² + v₂⁴
    print(
        repr(
            gradient_descent(
                gradient=lambda v: np.array([2 * v[0], 4 * v[1] ** 3]),
                start=np.array([1.0, 1.0]),
                learn_rate=0.2,
                tolerance=1e-08,
            )
        )
    )
