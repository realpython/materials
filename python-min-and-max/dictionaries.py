prices = {
    "banana": 1.20,
    "pineapple": 0.89,
    "apple": 1.57,
    "grape": 2.45,
}

print(repr(min(prices)))
print(repr(max(prices)))

print(repr(min(prices.keys())))
print(repr(max(prices.keys())))

print(min(prices.values()))
print(max(prices.values()))

print(min(prices.items()))
print(max(prices.items()))
