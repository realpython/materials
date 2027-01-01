import json
from xml.sax import parse

from svg_handler import SVGHandler

handler = SVGHandler()
parse("smiley.svg", handler)
root = handler.current_element
print(json.dumps(root, indent=4))
