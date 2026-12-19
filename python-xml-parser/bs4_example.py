from bs4 import BeautifulSoup

# BeautifulSoup with a recent lxml returns an empty document for a file
# with a DTD, so this script reads the copy of the image without one.
with open("smiley_no_dtd.svg") as file:
    soup = BeautifulSoup(file, features="lxml-xml")

print(soup.find_all("ellipse", limit=1))
print(soup.find(x=42))
print(soup.find("stop", {"stop-color": "gold"}))
print(soup.find(string=lambda x: "value" in x).parent)

# Malformed XML doesn't stop BeautifulSoup.
soup = BeautifulSoup(
    """\
<parent>
    <child>Forbidden < character </parent>
    </child>
ignored
""",
    features="lxml-xml",
)
print(soup.prettify())
