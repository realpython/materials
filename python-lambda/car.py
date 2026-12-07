class Car:
    """Car with methods as lambda functions."""
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

    brand = property(lambda self: getattr(self, "_brand"),
                     lambda self, value: setattr(self, "_brand", value))

    year = property(lambda self: getattr(self, "_year"),
                    lambda self, value: setattr(self, "_year", value))

    __str__ = lambda self: f"{self.brand} {self.year}"  # 1: error E731

    honk = lambda self: print("Honk!")     # 2: error E731
