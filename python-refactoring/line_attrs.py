from attrs import define, field, validators


@define
class Line:
    name_en: str
    name_jp: str
    color: str
    number: int = field(validator=validators.instance_of(int))
    sign: str = field(default="")


if __name__ == "__main__":
    print(Line("Ginza", "銀座線", "orange", 3))
    try:
        Line("Ginza", "銀座線", "orange", "3")
    except TypeError as error:
        print(f"TypeError: {error}")
