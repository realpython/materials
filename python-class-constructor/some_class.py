class SomeClass:
    def __new__(cls, *args, **kwargs):
        instance = super().__new__(cls)
        # Customize your instance here...
        return instance

    def __init__(self, value):
        self.value = value


if __name__ == "__main__":
    some_obj = SomeClass(42)
    print(some_obj.value)
