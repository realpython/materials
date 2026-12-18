"""A module-level docstring

Docstrings do appear in the bytecode, so you can access this through
the ``__doc__`` attribute. This is also what you'll see if you call
help() on a module or any other Python object.
"""

import math


def complicated_function(s):
    # This function does something complicated
    ...


def sparsity_ratio(values: list[float]) -> float:
    """Return the fraction of values that are zero or NaN."""
    sparse = [value for value in values if value == 0 or math.isnan(value)]
    return len(sparse) / len(values)


if __name__ == "__main__":
    print(repr(sparsity_ratio.__doc__))
    print(sparsity_ratio([0, 1.5, float("nan"), 2]))
    print(__doc__)
