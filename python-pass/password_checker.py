class InvalidPasswordError(ValueError):
    pass


class ShortPasswordError(InvalidPasswordError):
    pass


class NoNumbersInPasswordError(InvalidPasswordError):
    pass


class NoSpecialInPasswordError(InvalidPasswordError):
    pass


def check_password(password):
    if len(password) < 8:
        raise ShortPasswordError(password)
    for n in "0123456789":
        if n in password:
            break
    else:
        raise NoNumbersInPasswordError(password)
    for s in "?!.":
        if s in password:
            break
    else:
        raise NoSpecialInPasswordError(password)


def friendly_check(password):
    try:
        check_password(password)
    except InvalidPasswordError as exc:
        print("Invalid password", repr(exc))


def get_default_credentials():
    return "guest", "default"


def get_username_and_password(credentials):
    try:
        name, password = credentials.split(":", 1)
        check_password(password)
    except ValueError:
        return get_default_credentials()
    else:
        return name, password


if __name__ == "__main__":
    friendly_check("hello")
    friendly_check("helloworld")
    friendly_check("helloworld1")
    print(get_username_and_password("bob:hello"))
    print(get_username_and_password("bob:helloworld1!"))
