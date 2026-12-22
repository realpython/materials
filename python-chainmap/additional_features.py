from collections import ChainMap

# Manage the list of mappings with .maps
for_adoption = {"dogs": 10, "cats": 7, "pythons": 3}
vet_treatment = {"dogs": 4, "turtles": 1}

pets = ChainMap(for_adoption, vet_treatment)
print(pets.maps)

for_adoption = {"dogs": 10, "cats": 7, "pythons": 3}
vet_treatment = {"cats": 1}
pets = ChainMap(for_adoption, vet_treatment)

pets.maps.append({"hamsters": 2})
print(pets.maps)

del pets.maps[1]
print(pets.maps)

for mapping in pets.maps:
    print(mapping)

# Reverse the lookup priority
for_adoption = {"dogs": 10, "cats": 7, "pythons": 3}
vet_treatment = {"cats": 1}
pets = ChainMap(for_adoption, vet_treatment)
print(pets)

pets.maps.reverse()
print(pets)

# Add new subcontexts with .new_child()
mom = {"name": "Jane", "age": 31}
dad = {"name": "John", "age": 35}

family = ChainMap(mom, dad)
print(family)

son = {"name": "Mike", "age": 0}
family = family.new_child(son)

for person in family.maps:
    print(person)

# Skip subcontexts with .parents
mom = {"name": "Jane", "age": 31}
dad = {"name": "John", "age": 35}
son = {"name": "Mike", "age": 0}

family = ChainMap(son, mom, dad)
print(family)
print(family.parents)
