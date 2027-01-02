from collections import Counter, defaultdict

# Count employees per department
dep = [
    ("Sales", "John Doe"),
    ("Sales", "Martin Smith"),
    ("Accounting", "Jane Doe"),
    ("Marketing", "Elizabeth Smith"),
    ("Marketing", "Adam Doe"),
]
dd = defaultdict(int)
for department, _ in dep:
    dd[department] += 1
print(dd)

# Count the letters in a word
s = "mississippi"
dd = defaultdict(int)
for letter in s:
    dd[letter] += 1
print(dd)

# Count the letters in a word with Counter
counter = Counter("mississippi")
print(counter)
