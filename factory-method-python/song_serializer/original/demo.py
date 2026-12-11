import serializer_demo as sd

song = sd.Song("1", "Water of Love", "Dire Straits")
serializer = sd.SongSerializer()

print(repr(serializer.serialize(song, "JSON")))
print(repr(serializer.serialize(song, "XML")))

try:
    serializer.serialize(song, "YAML")
except ValueError as error:
    print(f"ValueError: {error}")
