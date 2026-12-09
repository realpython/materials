"""Simulate pointers with a custom class that wraps a dict."""


class Metrics:
    def __init__(self):
        self._metrics = {
            "func_calls": 0,
            "cat_pictures_served": 0,
        }

    @property
    def func_calls(self):
        return self._metrics["func_calls"]

    @property
    def cat_pictures_served(self):
        return self._metrics["cat_pictures_served"]

    def inc_func_calls(self):
        self._metrics["func_calls"] += 1

    def inc_cat_pics(self):
        self._metrics["cat_pictures_served"] += 1


if __name__ == "__main__":
    metrics = Metrics()
    print(f"{metrics.func_calls = }")
    print(f"{metrics.cat_pictures_served = }")
    metrics.inc_func_calls()
    metrics.inc_func_calls()
    print(f"{metrics.func_calls = }")
