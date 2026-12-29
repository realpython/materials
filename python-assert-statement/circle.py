import math


class Circle:
    def __init__(self, radius):
        if radius < 0:
            raise ValueError("positive radius expected")
        self.radius = radius

    def area(self):
        assert self.radius >= 0, "positive radius expected"
        return math.pi * self.radius**2

    def correct_radius(self, correction_coefficient):
        self.radius *= correction_coefficient


if __name__ == "__main__":
    # Normal use of Circle
    ring = Circle(42)
    ring.correct_radius(1.02)
    print(ring.radius)
    print(ring.area())

    # Invalid use of Circle
    ring = Circle(42)
    ring.correct_radius(-1.02)
    print(ring.radius)

    # Fails in normal mode and returns a wrong result in optimized mode
    print(ring.area())
