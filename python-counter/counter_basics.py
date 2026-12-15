from collections import Counter

# Constructing counters
print(Counter("mississippi"))
print(Counter(list("mississippi")))
print(Counter({"i": 4, "s": 4, "p": 2, "m": 1}))
print(Counter(i=4, s=4, p=2, m=1))
print(Counter(set("mississippi")))

try:
    Counter.fromkeys("mississippi", 2)
except NotImplementedError as error:
    print(f"NotImplementedError: {error}")

inventory = Counter(apple=10, orange=15, banana=0, tomato=-15)
print(inventory)

# Updating object counts
letters = Counter({"i": 4, "s": 4, "p": 2, "m": 1})
letters.update("missouri")
print(letters)

sales = Counter(apple=25, orange=15, banana=12)
monday_sales = Counter(apple=10, orange=8, banana=3)
sales.update(monday_sales)
print(sales)
tuesday_sales = {"apple": 4, "orange": 7, "tomato": 4}
sales.update(tuesday_sales)
print(sales)

# Accessing the counter's content
letters = Counter("mississippi")
print(letters["p"], letters["s"], letters["a"])
for letter, count in letters.items():
    print(letter, count)

# Finding the most common objects
sales = Counter(banana=15, tomato=4, apple=39, orange=30)
print(sales.most_common(1))
print(sales.most_common(2))
print(sales.most_common())
print(sales.most_common()[::-1])
print(sales.most_common()[:-3:-1])
