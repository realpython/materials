import sys


def ignore_arguments(record, status):
    pass


class DiscardingIO:
    def write(self, data):
        pass


if __name__ == "__main__":
    print(ignore_arguments("record", "status"))
    print("This line is discarded", file=DiscardingIO())
    print("This line is printed", file=sys.stdout)
