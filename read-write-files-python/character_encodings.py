with open("greeting.txt", "w", encoding="utf-8") as writer:
    print(writer.write("Grüße!\n"))

try:
    with open("greeting.txt", encoding="ascii") as reader:
        reader.read()
except UnicodeDecodeError as error:
    print(f"UnicodeDecodeError: {error}")
