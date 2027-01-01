from collections import OrderedDict

# Merge two ordered dictionaries
physicists = OrderedDict(newton="1642-1726", einstein="1879-1955")
biologists = OrderedDict(darwin="1809-1882", mendel="1822-1884")

scientists = physicists | biologists
print(scientists)

# Update an ordered dictionary in place
physicists = OrderedDict(newton="1642-1726", einstein="1879-1955")
physicists_1 = OrderedDict(newton="1642-1726/1727", hawking="1942-2018")
physicists |= physicists_1
print(physicists)
