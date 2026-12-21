from collections import defaultdict

dep = [
    ("Sales", "John Doe"),
    ("Sales", "Martin Smith"),
    ("Accounting", "Jane Doe"),
    ("Marketing", "Elizabeth Smith"),
    ("Marketing", "Adam Doe"),
]

# Group items with a defaultdict
dep_dd = defaultdict(list)
for department, employee in dep:
    dep_dd[department].append(employee)
print(dep_dd)

# Group items with dict.setdefault()
dep_d = dict()
for department, employee in dep:
    dep_d.setdefault(department, []).append(employee)
print(dep_d)

# Group unique items with a defaultdict
dep = [
    ("Sales", "John Doe"),
    ("Sales", "Martin Smith"),
    ("Accounting", "Jane Doe"),
    ("Marketing", "Elizabeth Smith"),
    ("Marketing", "Elizabeth Smith"),
    ("Marketing", "Adam Doe"),
    ("Marketing", "Adam Doe"),
    ("Marketing", "Adam Doe"),
]

dep_dd = defaultdict(set)
for department, employee in dep:
    dep_dd[department].add(employee)
print(dep_dd)
