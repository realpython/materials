from collections import Counter

inventory = Counter(dogs=23, cats=14, pythons=7)

adopted = Counter(dogs=2, cats=5, pythons=1)
inventory.subtract(adopted)
print(inventory)

new_pets = {"dogs": 4, "cats": 1}
inventory.update(new_pets)
print(inventory)

inventory = inventory - Counter(dogs=2, cats=3, pythons=1)
print(inventory)

new_pets = {"dogs": 4, "pythons": 2}
inventory += new_pets
print(inventory)
