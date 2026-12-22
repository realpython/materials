import defusedxml.ElementTree as ET
from defusedxml import EntitiesForbidden

XML_BOMB = """\
<?xml version="1.0"?>
<!DOCTYPE lolz [
 <!ENTITY lol "lol">
 <!ELEMENT lolz (#PCDATA)>
 <!ENTITY lol1 "&lol;&lol;&lol;&lol;&lol;&lol;&lol;&lol;&lol;&lol;">
 <!ENTITY lol2 "&lol1;&lol1;&lol1;&lol1;&lol1;&lol1;&lol1;&lol1;">
]>
<lolz>&lol2;</lolz>"""

try:
    ET.fromstring(XML_BOMB)
except EntitiesForbidden as error:
    print("Rejected:", repr(error))
