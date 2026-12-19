import xml.etree.ElementTree as ET

tree = ET.parse("smiley.svg")
root = tree.getroot()

# The length of an element equals the number of its children.
print(len(root))

# You can iterate over an element's children.
for child in root:
    print(child.tag)

element = root[0]
print(element.tag, element.text, element.attrib, element.get("x"))

# Find descendants by their namespaced tag name.
for descendant in root.iter("{http://www.w3.org/2000/svg}ellipse"):
    print(descendant)

namespaces = {"": "http://www.w3.org/2000/svg"}
for descendant in root.iterfind("g/ellipse", namespaces):
    print(descendant)
print(root.find("defs", namespaces))

namespaces = {"i": "http://www.inkscape.org/namespaces/inkscape"}
print(root.findtext("i:custom", namespaces=namespaces))

# Collect only the comments.
for event, element in ET.iterparse("smiley.svg", ["comment"]):
    print(element.text.strip())
