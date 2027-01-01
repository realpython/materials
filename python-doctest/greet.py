def greet_with_blank_line(name="World"):
    """Print a greeting.

    Usage examples:
    >>> greet_with_blank_line("Pythonista")
    Hello, Pythonista!
    <BLANKLINE>
    How have you been?
    """
    print(f"Hello, {name}!")
    print()
    print("How have you been?")


def greet_with_raw_docstring(name="World"):
    r"""Print a greeting.

    Usage examples:
    >>> greet_with_raw_docstring("Pythonista")
    /== Hello, Pythonista! ==\
    \== How have you been? ==/
    """
    print(f"/== Hello, {name}! ==\\")
    print("\\== How have you been? ==/")


def greet_with_escaped_backslash(name="World"):
    """Print a greeting.

    Usage examples:
    >>> greet_with_escaped_backslash("Pythonista")
    /== Hello, Pythonista! ==\\
    \\== How have you been? ==/
    """
    print(f"/== Hello, {name}! ==\\")
    print("\\== How have you been? ==/")
