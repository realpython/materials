from xml.dom.minidom import Node, parse


def set_id_attribute(parent, attribute_name="id"):
    if parent.nodeType == Node.ELEMENT_NODE:
        if parent.hasAttribute(attribute_name):
            parent.setIdAttribute(attribute_name)
    for child in parent.childNodes:
        set_id_attribute(child, attribute_name)


def remove_whitespace(node):
    if node.nodeType == Node.TEXT_NODE:
        if node.nodeValue.strip() == "":
            node.nodeValue = ""
    for child in node.childNodes:
        remove_whitespace(child)


document = parse("smiley.svg")

# XML Declaration
print(document.version, document.encoding, document.standalone)

# Document Type Definition (DTD)
print(document.doctype.entities["custom_entity"].childNodes)

# Elements with an id attribute
print(document.getElementById("skin"))
set_id_attribute(document)
print(document.getElementById("skin"))
print(document.getElementsByTagName("ellipse"))
print(document.getElementsByTagNameNS("*", "custom"))

# Navigate the tree without whitespace-only text nodes
remove_whitespace(document)
document.normalize()
element = document.getElementById("smiley")
print(element.firstChild)
print(element.lastChild)
print(element.childNodes)

# Attributes
element = document.getElementsByTagNameNS("*", "custom")[0]
print(element.tagName, dict(element.attributes.items()))
print(element.hasAttribute("inkscape:z"))
print(
    element.hasAttributeNS(
        "http://www.inkscape.org/namespaces/inkscape",
        "z",
    )
)
