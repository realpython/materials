letters = "AaBbCcDd"

# Get all characters relying on default offsets
print(letters[::])
print(letters[:])

# Get every other character from 0 to the end
print(letters[::2])

# Get every other character from 1 to the end
print(letters[1::2])

# Reverse a string with the slicing operator
letters = "ABCDEF"
print(letters[::-1])
print(letters)

# Reverse a string with slice()
print(letters[slice(None, None, -1)])

# Get characters in reverse order with reversed()
greeting = reversed("Hello, World!")
print(next(greeting))
print(next(greeting))
print(next(greeting))

# Build a reversed copy with reversed() and .join()
print("".join(reversed("Hello, World!")))
