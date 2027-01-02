import parse
import requests

pep498 = requests.get(
    "https://raw.githubusercontent.com/python/peps/"
    "b414323bfb35e88bd7b0be6abc447d40f2481cb3/pep-0498.txt"
).text

# Find strings that match a given pattern
print(parse.search("Author: {}\n", pep498))
print(parse.search("Author: {name} <{email}>", pep498))

result = parse.search("Author: {name} <{email}>", pep498)
print(result.named)
print(result["name"])
print(result.spans)
print(pep498[110:128])

# Use format specifiers
print([result["num"] for result in parse.findall("PEP {num}", pep498)])
print([result["num"] for result in parse.findall("PEP {num:d}", pep498)])
print(parse.search("Created: {created:tg}\n", pep498))

# Access underlying regexes
references_pattern = parse.compile(".. [#] {reference}")
for line in pep498.splitlines():
    if result := references_pattern.parse(line):
        print(result["reference"])

print(references_pattern._expression)
