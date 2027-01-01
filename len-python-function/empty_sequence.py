colors = ["red", "green", "blue", "yellow", "pink"]

while len(colors) > 0:
    print(f"The next color is {colors.pop(0)}")

# A more Pythonic way using the truthiness of sequences
colors = ["red", "green", "blue", "yellow", "pink"]

while colors:
    print(f"The next color is {colors.pop(0)}")
