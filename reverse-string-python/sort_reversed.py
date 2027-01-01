vowels = "eauoi"

# Sort in ascending order
print(sorted(vowels))

# Sort in descending order
print(sorted(vowels, reverse=True))

# Build a string sorted in descending order
print("".join(sorted(vowels, reverse=True)))

# Iterate in sorted and reversed order
for vowel in sorted(vowels, reverse=True):
    print(vowel)
