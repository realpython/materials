"""Turn strings that look like "U+10346" into the characters they name."""


def make_uchr(code: str):
    return chr(int(code.removeprefix("U+").zfill(8), 16))


if __name__ == "__main__":
    for code in ["U+10346", "U+0026"]:
        print(f"make_uchr({code!r}) = {make_uchr(code)!r}")
