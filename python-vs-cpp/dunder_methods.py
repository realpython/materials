"""Operator overloading in Python goes through dunder methods."""


class MyFancyComparisonClass:
    def __eq__(self, other):
        return True


first = MyFancyComparisonClass()
second = MyFancyComparisonClass()
print(first == second)
print(first == 3)
