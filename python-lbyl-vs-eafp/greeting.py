from pathlib import Path

moments = ["morning", "afternoon", "evening"]


def write_with_side_effect(index):
    with open("hello.txt", mode="w", encoding="utf-8") as hello:
        try:
            hello.write("Good\n")
            hello.write(f"{moments[index]}!")
        except IndexError:
            pass


def write_without_side_effect(index):
    with open("hello.txt", mode="w", encoding="utf-8") as hello:
        try:
            moment = f"{moments[index]}!"
        except IndexError:
            pass
        else:
            hello.write("Good\n")
            hello.write(moment)


if __name__ == "__main__":
    for write_greeting in (write_with_side_effect, write_without_side_effect):
        print(write_greeting.__name__)
        for index in (0, 3):
            write_greeting(index)
            content = Path("hello.txt").read_text(encoding="utf-8")
            print(f"index = {index}: {content!r}")
