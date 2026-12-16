class Line:
    def __init__(
        self, name_en: str, name_jp: str, color: str, number: int, sign: str
    ):
        self.name_en = name_en
        self.name_jp = name_jp
        self.color = color
        self.number = number
        self.sign = sign

    def __repr__(self):
        return (
            f"<Line {self.name_en} color='{self.color}' "
            f"number={self.number} sign='{self.sign}'>"
        )

    def __str__(self):
        return f"The {self.name_en} line"


class Network:
    def __init__(self, lines: list[Line]):
        self._lines = lines

    @property
    def lines(self) -> list[Line]:
        return self._lines


if __name__ == "__main__":
    line = Line("Marunouchi", "丸ノ内線", "red", 4, "M")
    network = Network([line])
    print(repr(line))
    print(line)
    print(network.lines)
