numbers = ["1", "2", "3"]
print(all(number.isdecimal() for number in numbers))

chars = "abcxyz123"
print(all(char.isalnum() for char in chars))
print(all(char.isalpha() for char in chars))
print(all(char.isascii() for char in chars))
print(all(char.islower() for char in chars))
print(all(char.isnumeric() for char in chars))
print(all(char.isprintable() for char in chars))
