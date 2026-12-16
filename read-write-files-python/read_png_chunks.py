from png_reader import PngReader

with PngReader("jack_russell.png") as reader:
    for length, kind, data, crc in reader:
        print(f"{length:05}, {kind}, {crc}")
