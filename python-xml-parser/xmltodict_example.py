import json
from pprint import pprint

import xmltodict
import yaml

# Recent xmltodict versions refuse to process a DTD, so this script
# reads the copy of the image without one.
with open("smiley_no_dtd.svg", "rb") as file:
    document = xmltodict.parse(file)

print(document.keys())
print([x for x in document["svg"] if x.startswith("@")])

with open("smiley_no_dtd.svg", "rb") as file:
    namespaced = xmltodict.parse(file, process_namespaces=True)
print(namespaced.keys())

pprint(document)
print(json.dumps(document, indent=4, sort_keys=True))
print(yaml.dump(document))
print(xmltodict.unparse(document)[:60])
