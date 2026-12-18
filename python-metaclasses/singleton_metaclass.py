class Singleton(type):
    def __init__(cls, name, bases, dct):
        cls._instance = None

    def __call__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__call__(*args, **kwargs)
        return cls._instance


class Config(metaclass=Singleton):
    pass


print(Config() is Config())
