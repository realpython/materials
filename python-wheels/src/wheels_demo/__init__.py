"""A tiny pure-Python package that exists to be built into a wheel."""

__version__ = "1.0.0"


def spin(times=3):
    """Return a row of ASCII-art wheels."""
    return " ".join(["(o)"] * times)
