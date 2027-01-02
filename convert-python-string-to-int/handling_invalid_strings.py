"""Deal with strings that int() can't parse as they are."""


def report_integer(text):
    try:
        number = int(text)
    except ValueError:
        print(f"{text!r} isn't a valid integer")
    else:
        print(f"{text!r} -> {number!r}")


# Strip thousands separators before converting:
print(repr(int("20,123,989".replace(",", ""))))

# Go through float() for strings with a decimal point.
# Note that int() truncates toward zero:
print(repr(int(float("3.14"))))

# Catch the ValueError when you can't clean up the string in advance:
report_integer("42")
report_integer("forty-two")
report_integer("0x12F")
