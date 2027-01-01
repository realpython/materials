from datetime import date
from pathlib import Path
from time import time


if __name__ == "__main__":
    allowed_animals = ["dog", "cat", "python", "turtle"]
    animal_inventory = dict.fromkeys(allowed_animals, 0)
    print(animal_inventory)

    print(repr(date(2022, 1, 13)))
    print(repr(date.today()))
    print(repr(date.fromtimestamp(1642110000)))
    print(repr(date.fromtimestamp(time())))
    print(repr(date.fromordinal(738168)))
    print(repr(date.fromisoformat("2022-01-13")))

    print(repr(Path.home()))
    print(repr(Path.cwd()))
