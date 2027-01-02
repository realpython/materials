from collections import UserList


class ComparableList(UserList):
    def __gt__(self, threshold):
        return all(x > threshold for x in self)


if __name__ == "__main__":
    numbers = ComparableList([1, 2, 3])
    print(numbers > 0)
    print(numbers > 5)
