import builtins
from collections import ChainMap

# Shadow input with a global name
input = 42

pylookup = ChainMap(locals(), globals(), vars(builtins))

# Retrieve input from the global namespace
print(pylookup["input"])

# Remove input from the global namespace
del globals()["input"]

# Retrieve input from the builtins namespace
print(pylookup["input"])
