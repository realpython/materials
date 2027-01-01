# The Python Boolean type
print(type(False))
print(type(True))

# Python Booleans as keywords
a_true_alias = True
print(a_true_alias)

# Python Booleans as numbers
print(True == 1)
print(False == 0)
print(True + (False / True))

lines = """\
He took his vorpal sword in hand;
      Long time the manxome foe he sought—
So rested he by the Tumtum tree
      And stood awhile in thought.
""".splitlines()
print(sum("the" in line.lower() for line in lines) / len(lines))

# Breaking the calculation into its parts
print(["the" in line for line in lines])
print(False + True + True + False)
print(len(lines))
print(2 / 4)
