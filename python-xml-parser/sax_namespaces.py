from xml.sax import make_parser
from xml.sax.handler import feature_namespaces

from svg_handler_ns import SVGHandler

parser = make_parser()
parser.setFeature(feature_namespaces, True)
parser.setContentHandler(SVGHandler())
parser.parse("smiley.svg")
