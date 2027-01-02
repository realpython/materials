"""Duck typing: any object with a .readline() method will do."""


def read_ten(file_like_object):
    for line_number in range(10):
        x = file_like_object.readline()
        print(f"{line_number} = {x.strip()}")


class Duck:
    def readline(self):
        return "quack"


with open("duck_test.py") as f:
    read_ten(f)

my_duck = Duck()
read_ten(my_duck)

try:
    read_ten(3)
except AttributeError as error:
    print(f"AttributeError: {error}")
