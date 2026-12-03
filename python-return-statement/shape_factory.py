class Circle:
    def __init__(self, radius):
        self.radius = radius


class Square:
    def __init__(self, side):
        self.side = side


def shape_factory(shape_name, *args, **kwargs):
    shapes = {"circle": Circle, "square": Square}
    return shapes[shape_name](*args, **kwargs)


circle = shape_factory("circle", radius=20)
print(type(circle))
print(circle.radius)

square = shape_factory("square", side=10)
print(type(square))
print(square.side)
