with open("dog_breeds.txt", "r") as reader:
    # Read & print the entire file
    print(reader.read())

with open("dog_breeds.txt", "r") as reader:
    # Read & print the first 5 characters of the line 5 times
    print(reader.readline(5))
    # Notice that line is greater than the 5 chars and continues
    # down the line, reading 5 chars each time until the end of the
    # line and then "wraps" around
    print(reader.readline(5))
    print(reader.readline(5))
    print(reader.readline(5))
    print(reader.readline(5))

with open("dog_breeds.txt") as reader:
    print(reader.readlines())  # Returns a list object

with open("dog_breeds.txt") as reader:
    print(list(reader))

print("\n--- Iterating with .readline() ---")
with open("dog_breeds.txt", "r") as reader:
    # Read and print the entire file line by line
    line = reader.readline()
    while line != "":  # The EOF char is an empty string
        print(line, end="")
        line = reader.readline()

print("\n--- Iterating with .readlines() ---")
with open("dog_breeds.txt", "r") as reader:
    for line in reader.readlines():
        print(line, end="")

print("\n--- Iterating over the file object ---")
with open("dog_breeds.txt", "r") as reader:
    # Read and print the entire file line by line
    for line in reader:
        print(line, end="")
