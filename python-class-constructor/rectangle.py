class Rectangle:
    def __init__(self, width, height):
        if not (isinstance(width, (int, float)) and width > 0):
            raise ValueError(f"positive width expected, got {width}")
        self.width = width
        if not (isinstance(height, (int, float)) and height > 0):
            raise ValueError(f"positive height expected, got {height}")
        self.height = height


if __name__ == "__main__":
    rectangle = Rectangle(21, 42)
    print(rectangle.width)
    print(rectangle.height)

    try:
        Rectangle(-21, 42)
    except ValueError as error:
        print(error)
