toggle = False

for _ in range(4):
    print(f"toggle is {toggle}")
    if toggle:
        pass  # Do something...
    else:
        pass  # Do something else...
    toggle = not toggle
