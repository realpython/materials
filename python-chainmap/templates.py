import string

greeting = "Hey $name, welcome to $place!"
template = string.Template(greeting)

print(template.substitute({"name": "Jane", "place": "the World"}))

# Keyword arguments take priority over the mapping
print(
    template.substitute(
        {"name": "Jane", "place": "the World"},
        place="Real Python",
    )
)
