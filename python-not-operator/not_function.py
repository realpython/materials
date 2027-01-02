from operator import and_, not_, or_

# Use not_() with numeric values
print(not_(0))
print(not_(42))
print(not_(0.0))
print(not_(42.0))
print(not_(complex(0, 0)))
print(not_(complex(42, 1)))

# Use not_() with strings
print(not_(""))
print(not_("Hello"))

# Use not_() with other data types
print(not_([]))
print(not_([1, 2, 3]))
print(not_({}))
print(not_({"one": 1, "two": 2}))

print(and_(False, False))
print(and_(False, True))
print(and_(True, False))
print(and_(True, True))

print(or_(False, False))
print(or_(False, True))
print(or_(True, False))
print(or_(True, True))

# Use not_() as a key function
employees = ["John", "", "", "Jane", "Bob", "", "Linda", ""]
print(sorted(employees, key=not_))
