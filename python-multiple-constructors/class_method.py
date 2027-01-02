class DemoClass:
    @classmethod
    def class_method(cls):
        print(f"A class method from {cls.__name__}!")


if __name__ == "__main__":
    DemoClass.class_method()

    demo = DemoClass()
    demo.class_method()
