"""Encode a str to bytes and decode the bytes back, explicitly with UTF-8."""

text = "résumé"
encoded = text.encode("utf-8")
print(f"{text!r}.encode('utf-8') = {encoded!r}")
print(f"{encoded!r}.decode('utf-8') = {encoded.decode('utf-8')!r}")

for char in ["$", "£", "€", "𐍆"]:
    data = char.encode("utf-8")
    print(f"{char!r} takes {len(data)} byte(s) in UTF-8: {data!r}")
