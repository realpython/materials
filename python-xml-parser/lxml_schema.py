import lxml.etree as ET

xml_schema = ET.XMLSchema(
    ET.fromstring("""\
        <xsd:schema xmlns:xsd="http://www.w3.org/2001/XMLSchema">
            <xsd:element name="parent"/>
            <xsd:complexType name="SomeType">
                <xsd:sequence>
                    <xsd:element name="child" type="xsd:string"/>
                </xsd:sequence>
            </xsd:complexType>
        </xsd:schema>""")
)

valid = ET.fromstring("<parent><child></child></parent>")
invalid = ET.fromstring("<child><parent></parent></child>")

print(xml_schema.validate(valid))
print(xml_schema.validate(invalid))
