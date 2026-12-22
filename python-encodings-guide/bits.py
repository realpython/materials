"""Represent ASCII strings as bits and count the bits a character set needs."""

from math import ceil, log


def make_bitseq(s: str) -> str:
    if not s.isascii():
        raise ValueError("ASCII only allowed")
    return " ".join(f"{ord(i):08b}" for i in s)


def n_possible_values(nbits: int) -> int:
    return 2**nbits


def n_bits_required(nvalues: int) -> int:
    return ceil(log(nvalues) / log(2))


if __name__ == "__main__":
    for text in ["bits", "CAPS", "$25.43", "~5"]:
        print(f"make_bitseq({text!r}) = {make_bitseq(text)!r}")

    for nbits in [1, 8, 64]:
        print(f"n_possible_values({nbits}) = {n_possible_values(nbits):,}")

    for nvalues in [256, 110, 128]:
        print(f"n_bits_required({nvalues}) = {n_bits_required(nvalues)}")
