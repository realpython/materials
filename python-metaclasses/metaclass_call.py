class Meta(type):
    def __call__(cls, *args, **kwargs):
        print(f"Creating an instance of {cls.__name__}")
        return super().__call__(*args, **kwargs)


class Foo(metaclass=Meta):
    def __init__(self, value):
        print("Running Foo.__init__()")
        self.value = value


f = Foo(42)
print(f.value)
