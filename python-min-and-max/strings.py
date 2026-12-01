print(repr(min("abcdefghijklmnopqrstuvwxyz")))
print(repr(max("abcdefghijklmnopqrstuvwxyz")))

print(repr(min("abcdWXYZ")))
print(repr(max("abcdWXYZ")))

# UTF-8 characters
print(repr(min("abc123ñ")))
print(repr(max("abc123ñ")))

print(ord("A"))
print(ord("a"))

print(repr(min("aA")))
print(repr(max("aA")))

print(repr(min(["Hello", "Pythonista", "and", "welcome", "world"])))
print(repr(max(["Hello", "Pythonista", "and", "welcome", "world"])))
