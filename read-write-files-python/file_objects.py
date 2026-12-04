with open("dog_breeds.txt") as file:
    print(type(file))

with open("dog_breeds.txt", "rb") as file:
    print(type(file))

# Opening dog_breeds.txt in "wb" mode would truncate it, so use a new file
with open("dog_breeds_copy.txt", "wb") as file:
    print(type(file))

with open("dog_breeds.txt", "rb", buffering=0) as file:
    print(type(file))

with open("dog_breeds.txt", "r", encoding="utf-8") as reader:
    print(reader.readline(), end="")
