from dataclasses import dataclass


@dataclass
class Line:
    name_en: str
    name_jp: str
    color: str
    number: int
    sign: str


if __name__ == "__main__":
    line = Line("Marunouchi", "丸ノ内線", "red", 4, "M")
    print(repr(line.color))
    line2 = Line("Marunouchi", "丸ノ内線", "red", 4, "M")
    print(line == line2)
