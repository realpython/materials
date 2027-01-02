class Base:
    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        cls.attr = 100


class X(Base):
    pass


class Y(Base):
    pass


class Z(Base):
    pass


print((X.attr, Y.attr, Z.attr))
print(hasattr(Base, "attr"))
