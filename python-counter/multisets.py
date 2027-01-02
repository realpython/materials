import math
from collections import Counter

# A Python set vs a Python multiset
print({1, 1, 2, 3, 3, 3, 4, 4})
multiset = Counter([1, 1, 2, 3, 3, 3, 4, 4])
print(multiset)
print(multiset.keys() == {1, 2, 3, 4})

# A shopping cart as a multiset
prices = {"course": 97.99, "book": 54.99, "wallpaper": 4.99}
cart = Counter(course=1, book=3, wallpaper=2)
total = 0.0
for product, units in cart.items():
    subtotal = units * prices[product]
    price = prices[product]
    print(f"{product:9}: ${price:7.2f} × {units} = ${subtotal:7.2f}")
    total += subtotal
print(total)
print(cart.total(), len(cart))

# Restoring elements from a counter
print(list(Counter("mississippi").elements()))
print("".join(Counter("mississippi").elements()))

prime_factors = Counter({2: 2, 3: 3, 17: 1})
product = 1
for factor in prime_factors.elements():
    product *= factor
print(product)
print(math.prod(prime_factors.elements()))

# Subtracting the elements' multiplicity
inventory = Counter(apple=39, orange=30, banana=15)
wastage = Counter(apple=6, orange=5, banana=8)
inventory.subtract(wastage)
print(inventory)
order_1 = {"apple": 12, "orange": 12}
inventory.subtract(order_1)
print(inventory)
order_2 = ["apple", "apple", "apple", "apple", "banana", "banana"]
inventory.subtract(order_2)
print(inventory)

# Doing arithmetic with elements' multiplicity
sales_day1 = Counter(apple=4, orange=9, banana=4)
sales_day2 = Counter(apple=10, orange=8, banana=6)
print(sales_day1 + sales_day2)
print(sales_day2 - sales_day1)
print(sales_day1 & sales_day2)
print(sales_day1 | sales_day2)

counter = Counter(a=2, b=-4, c=0)
print(+counter)
print(-counter)

# Comparing counters as multisets
pantry = Counter(flour=2, sugar=1, eggs=12)
pancakes = Counter(flour=1, eggs=6)
cake = Counter(flour=1, eggs=6, butter=1)
print(pancakes <= pantry, pantry >= pancakes, cake <= pantry)
print(Counter(a=1) == Counter(a=1, b=0))
