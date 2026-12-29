import math


class Circle:
    def __init__(self, radius):
        self.radius = radius

    @property
    def radius(self):
        return self._radius

    @radius.setter
    def radius(self, value):
        if value < 0:
            raise ValueError("positive radius expected")
        self._radius = value

    def area(self):
        return math.pi * self.radius**2

    def correct_radius(self, correction_coefficient):
        self.radius *= correction_coefficient


if __name__ == "__main__":
    # Normal use of Circle
    ring = Circle(42)
    ring.correct_radius(1.02)
    print(ring.radius)
    print(ring.area())

    # Invalid use of Circle: raises a ValueError, even in optimized mode
    ring = Circle(42)
    ring.correct_radius(-1.02)
