from contextlib import contextmanager


@contextmanager
def show_failure(label):
    """Report a failing assertion so that the script can keep running.

    This helper exists only to demonstrate failures. Don't catch
    AssertionError in your own code.
    """
    try:
        yield
    except AssertionError as error:
        print(f"{label} -> AssertionError: {error}")


# Assertion messages
number = 42
assert number > 0, f"number greater than 0 expected, got: {number}"

number = -42
with show_failure("number > 0"):
    assert number > 0, f"number greater than 0 expected, got: {number}"

# Long assertions: use a backslash rather than wrapping the expression and
# the message in parentheses, which would create an always-true tuple
number = 42
# fmt: off
assert number > 0 and isinstance(number, int), \
    f"number greater than 0 expected, got: {number}"
# fmt: on

# Comparison assertions
assert 3 > 2
with show_failure("3 == 2"):
    assert 3 == 2

assert 3 > 2 and 5 < 10
with show_failure("3 == 2 or 5 > 10"):
    assert 3 == 2 or 5 > 10

# Membership assertions
numbers = [1, 2, 3, 4, 5]
assert 4 in numbers
with show_failure("10 in numbers"):
    assert 10 in numbers

# Identity assertions
x = 1
y = x
null = None

assert x is y
with show_failure("x is not y"):
    assert x is not y

assert null is None
with show_failure("null is not None"):
    assert null is not None

# Type check assertions
number = 42
assert isinstance(number, int)

number = 42.0
with show_failure("isinstance(42.0, int)"):
    assert isinstance(number, int)

# Assertions with all() and any()
assert all([True, True, True])
with show_failure("all([True, False, True])"):
    assert all([True, False, True])

assert any([False, True, False])
with show_failure("any([False, False, False])"):
    assert any([False, False, False])
