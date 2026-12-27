import keyword

help("keywords")

print(keyword.kwlist)
print(len(keyword.kwlist))
print(keyword.iskeyword("type"))
print(keyword.issoftkeyword("type"))
print(keyword.softkwlist)
