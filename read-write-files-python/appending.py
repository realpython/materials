with open("dog_breeds.txt", "a") as a_writer:
    a_writer.write("Beagle\n")

with open("dog_breeds.txt", "r") as reader:
    print(reader.read())
