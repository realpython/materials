from collections import Counter, defaultdict

word = "mississippi"

# Count with a plain dictionary
counter = {}
for letter in word:
    if letter not in counter:
        counter[letter] = 0
    counter[letter] += 1
print(counter)

# Count with dict.get()
counter = {}
for letter in word:
    counter[letter] = counter.get(letter, 0) + 1
print(counter)

# Count with defaultdict
counter = defaultdict(int)
for letter in word:
    counter[letter] += 1
print(counter)

# Count with Counter
print(Counter(word))
