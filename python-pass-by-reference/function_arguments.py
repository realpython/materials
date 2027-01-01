def show_locals(my_arg):
    my_local = True
    print(locals())


def show_id(my_arg):
    return id(my_arg)


if __name__ == "__main__":
    show_locals("arg_value")

    value = "arg_value"
    print(id(value))
    print(show_id(value))
    print(show_id(value) == id(value))
