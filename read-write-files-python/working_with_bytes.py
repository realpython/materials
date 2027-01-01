with open("dog_breeds.txt", "rb") as reader:
    print(reader.readline())

with open("jack_russell.png", "rb") as byte_reader:
    print(byte_reader.read(1))
    print(byte_reader.read(3))
    print(byte_reader.read(2))
    print(byte_reader.read(1))
    print(byte_reader.read(1))
