from collections import ChainMap

# Chain dictionaries with ChainMap
for_adoption = {"dogs": 10, "cats": 7, "pythons": 3}
vet_treatment = {"hamsters": 2, "turtles": 1}

print(ChainMap(for_adoption, vet_treatment))

# Merge dictionaries with .update()
pets = {}
pets.update(for_adoption)
pets.update(vet_treatment)
print(pets)

# Merging overwrites duplicate keys
for_adoption = {"dogs": 10, "cats": 7, "pythons": 3}
vet_treatment = {"cats": 2, "dogs": 1}

pets = {}
pets.update(for_adoption)
pets.update(vet_treatment)
print(pets)
