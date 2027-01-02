from collections import Counter, defaultdict

word = "mississippi"

# Count letters with a regular dictionary
counter = {}

for letter in word:
    if letter not in counter:
        counter[letter] = 0
    counter[letter] += 1

print(counter)

# Count letters with defaultdict
counter = defaultdict(int)

for letter in word:
    counter[letter] += 1

print(counter)

# Count letters with Counter
print(Counter(word))
