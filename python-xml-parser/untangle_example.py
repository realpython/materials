import untangle

# Recent untangle versions refuse to process a DTD, so this script
# reads the copy of the image without one.
document = untangle.parse("smiley_no_dtd.svg")

print(document.svg["viewBox"])
print(dir(document.svg))
for stop in document.svg.defs.linearGradient.stop:
    print(stop)

element = document.svg.text
print(element._name, element._attributes, element.cdata)

print(dir(untangle.parse("<com:company.web-app></com:company.web-app>")))
