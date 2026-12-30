from typing import Annotated

import typer


def echo(
    string: str,
    times: Annotated[
        int, typer.Option(help="The number of times to echo the string")
    ] = 1,
):
    """Echo a string for as long as you like"""
    print("\n".join([string] * times))


if __name__ == "__main__":
    typer.run(echo)
