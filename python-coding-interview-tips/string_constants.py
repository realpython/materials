import string

print("A" > "a")


def is_upper(word):
    for letter in word:
        if letter not in string.ascii_uppercase:
            return False
    return True


def is_upper_all(word):
    return all(letter in string.ascii_uppercase for letter in word)


print(is_upper("Thanks Geir"))
print(is_upper("LOL"))
print(is_upper_all("Thanks Geir"))
print(is_upper_all("LOL"))

# .isupper() ignores characters that aren't letters, such as spaces.
print("HI ROBERT".isupper())
print(is_upper("HI ROBERT"))

print(repr(string.ascii_uppercase))
