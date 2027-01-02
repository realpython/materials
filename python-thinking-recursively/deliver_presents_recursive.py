from houses import houses


# Each function call represents an elf doing their work
def deliver_presents_recursively(houses):
    # Worker elf doing their work
    if len(houses) == 1:
        house = houses[0]
        print("Delivering presents to", house)

    # Manager elf doing their work
    else:
        mid = len(houses) // 2
        first_half = houses[:mid]
        second_half = houses[mid:]

        # Divides the work among two elves
        deliver_presents_recursively(first_half)
        deliver_presents_recursively(second_half)


if __name__ == "__main__":
    deliver_presents_recursively(houses)
