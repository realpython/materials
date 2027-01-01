import abc
from typing import Protocol


class Origin(abc.ABC):
    @abc.abstractmethod
    def description(self):
        # This method will never be called
        pass


class NotLoggedIn(Origin):
    def description(self):
        return "unauthenticated connection"


class LoggedIn(Origin):
    def description(self):
        return "authenticated connection"


class StringReader(Protocol):
    def read(self, int) -> str:
        pass


if __name__ == "__main__":
    try:
        Origin()
    except TypeError as exc:
        print(exc)
    logged_in = LoggedIn()
    print(repr(logged_in.description()))
    not_logged_in = NotLoggedIn()
    print(repr(not_logged_in.description()))
