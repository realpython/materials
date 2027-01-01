favorites = {"pet": "dog", "color": "blue", "language": "Python"}

try:
    favorites["fruit"]
except KeyError as error:
    print(f"KeyError: {error}")

# Use .get() to provide a default value without changing the dictionary
print(favorites.get("fruit", "apple"))
print(favorites)

# Use .setdefault() to insert a default value for a missing key
print(favorites.setdefault("fruit", "apple"))
print(favorites)

print(favorites.setdefault("pet", "cat"))
print(favorites)
