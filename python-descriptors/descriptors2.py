class OneDigitNumericValue:
    def __init__(self):
        self.value = 0

    def __get__(self, obj, objtype=None) -> object:
        return self.value

    def __set__(self, obj, value) -> None:
        if value > 9 or value < 0 or int(value) != value:
            raise ValueError("The value is invalid")
        self.value = value


class Foo:
    number = OneDigitNumericValue()


my_foo_object = Foo()
my_second_foo_object = Foo()

my_foo_object.number = 3
print(my_foo_object.number)
print(my_second_foo_object.number)

my_third_foo_object = Foo()
print(my_third_foo_object.number)
