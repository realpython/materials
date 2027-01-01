def my_print(*args, **kwargs):
    print("[LOG]", *args, **kwargs)


my_print("Real", "Python", sep="-", end="!\n")
