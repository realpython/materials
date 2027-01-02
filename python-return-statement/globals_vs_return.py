counter = 0


def increment_global():
    global counter
    counter += 1


def increment(var):
    return var + 1


increment_global()
print(counter)

counter = 0
print(increment(counter))
print(counter)

# Explicitly assign a new value to counter
counter = increment(counter)
print(counter)
