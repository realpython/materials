with open("dog_breeds.txt", "r") as reader:
    # Note: readlines doesn't trim the line endings
    dog_breeds = reader.readlines()

with open("dog_breeds_reversed.txt", "w") as writer:
    # Alternatively, you could use writer.writelines(reversed(dog_breeds))

    # Write the dog breeds to the file in reversed order
    for breed in reversed(dog_breeds):
        writer.write(breed)

with open("dog_breeds_reversed.txt", "r") as reader:
    print(reader.read())
