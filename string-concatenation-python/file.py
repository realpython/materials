words = ["Hello,", "World!", "I", "am", "a", "Pythonista!"]

with open("output.txt", "w") as output:
    print(*words, sep="\n", file=output)
