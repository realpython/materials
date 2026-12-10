import abc
from typing import Protocol


class ParseError(Exception):
    pass


class StringReader(Protocol):
    def read(self, length: int) -> str:
        """
        Read a string
        """


class Origin(abc.ABC):
    @abc.abstractmethod
    def description(self):
        """
        Human-readable description of origin
        """


class TooManyOpenParens(ParseError):
    """
    Not all open parentheses were closed
    """


class DiscardingIO:
    def write(self, data):
        """
        Ignore data
        """


if __name__ == "__main__":
    print(TooManyOpenParens.__doc__)
    print(DiscardingIO().write("data"))
