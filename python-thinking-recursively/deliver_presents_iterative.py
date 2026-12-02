from houses import houses


def deliver_presents_iteratively():
    for house in houses:
        print("Delivering presents to", house)


if __name__ == "__main__":
    deliver_presents_iteratively()
