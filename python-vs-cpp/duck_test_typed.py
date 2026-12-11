"""Type hints let a static type checker catch read_ten(3) before you run it."""

from typing import TextIO


def read_ten(file_like_object: TextIO) -> None:
    for line_number in range(10):
        x = file_like_object.readline()
        print(f"{line_number} = {x.strip()}")


with open("duck_test_typed.py") as f:
    read_ten(f)

try:
    read_ten(3)
except AttributeError as error:
    print(f"AttributeError: {error}")
