def multiline_example():
    # This is a pretty good example
    # of how you can spread comments
    # over multiple lines in Python
    print("Each comment line above is ignored")


multiline_example()

"""
If I really hate pressing `enter` and
typing all those hash marks, I could
just do this instead
"""


def greet():
    print("Hello")
    """
    This string isn't assigned to anything,
    so it can act like a comment
    """
    print("Goodbye")


# On Python 3.14 and earlier, the tuple also contains None
print(greet.__code__.co_consts)
