import datetime
import decimal
import fractions
import math

# Boolean testing in if statements
if 1 == 1:
    print("yep")
if 1 == 2:
    print("yep")

# None as a Boolean value
print(bool(None))


def add_num_and_len(num, things=None):
    return num + len(things or [])


print(add_num_and_len(5, [1, 2, 3]))
print(add_num_and_len(6))

# Numbers as Boolean values
print((bool(3), bool(-5), bool(0)))
print([bool(x) for x in [0, 1.2, 0.5, math.inf, math.nan]])
print(bool(0.1 + 0.2 + (-0.2) + (-0.1)))
print(0.1 + 0.2 + (-0.2) + (-0.1))
print((bool(fractions.Fraction("1/2")), bool(fractions.Fraction("0/1"))))
with decimal.localcontext(decimal.Context(prec=3)) as ctx:
    print(bool(ctx.create_decimal(math.pi) - ctx.create_decimal(22) / 7))
with decimal.localcontext(decimal.Context(prec=4)) as ctx:
    print(bool(ctx.create_decimal(math.pi) - ctx.create_decimal(22) / 7))

# Sequences as Boolean values
print((bool([1]), bool([])))
print((bool((1, 2)), bool(())))
print((bool({1, 2, 3}), bool(set())))
print((bool({1: 2}), bool({})))
print((bool("hello"), bool("")))
print((bool(b"xyz"), bool(b"")))


# Other types as Boolean values
def func():
    pass


print(bool(func))


def before_noon():
    return datetime.datetime.now().hour < 12


def greet():
    # Bug: the missing parentheses make before_noon always truthy
    if before_noon:
        print("Good morning!")
    else:
        print("Good evening!")


greet()


class Dummy:
    pass


print(bool(Dummy()))


class BoolLike:
    am_i_truthy = False

    def __bool__(self):
        return self.am_i_truthy


x = BoolLike()
print(bool(x))
x.am_i_truthy = True
print(bool(x))


class ExcludedMiddle:
    def __bool__(self):
        raise ValueError("neither")


x = ExcludedMiddle()
try:
    bool(x)
except ValueError as error:
    print(f"ValueError: {error}")


class DummyContainer:
    my_length = 0

    def __len__(self):
        return self.my_length


x = DummyContainer()
print(bool(x))
x.my_length = 5
print(bool(x))


class AlwaysTrue:
    def __bool__(self):
        return True


class AlwaysFalse:
    def __bool__(self):
        return False


print((bool(AlwaysTrue()), bool(AlwaysFalse())))
try:
    len(AlwaysTrue())
except TypeError as error:
    print(f"TypeError: {error}")


class BooleanContainer:
    def __len__(self):
        return 100

    def __bool__(self):
        return False


x = BooleanContainer()
print(len(x))
print(bool(x))

# Operators and functions
print(not 1)
print(not 0)
print(1 and 2)
print(0 and 1)
print(1 or 2)
print(0 or 2)


def summarize(long_text):
    if len(long_text) <= 4:
        return long_text
    return long_text[:2] + "..." + long_text[-2:]


print(repr(summarize("hello world")))
print(repr(summarize("hi")))
print(repr(summarize("")))
try:
    summarize(None)
except TypeError as error:
    print(f"TypeError: {error}")

for a in ["hello world", "hi", "", None]:
    print("-->", summarize(a or ""))

print(all([1, 2, 3]))
print(all([0, 1, 2]))
print(all(x / (x - 1) for x in [0, 1]))
print(any([1, 0, 0]))
print(any([False, 0, 0.0]))
print(any(1 / x for x in [1, 0]))
