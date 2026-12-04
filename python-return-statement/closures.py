def by_factor(factor):
    def multiply(number):
        return factor * number

    return multiply


double = by_factor(2)
print(double(3))
print(double(4))

triple = by_factor(3)
print(triple(3))
print(triple(4))
