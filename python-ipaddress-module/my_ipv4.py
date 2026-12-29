import re
from ipaddress import IPv4Address


class MyIPv4(IPv4Address):
    def __and__(self, other: IPv4Address):
        if not isinstance(other, (int, IPv4Address)):
            raise NotImplementedError
        return self.__class__(int(self) & int(other))

    @property
    def binary_repr(self, sep=".") -> str:
        """Represent IPv4 as 4 blocks of 8 bits."""
        return sep.join(f"{i:08b}" for i in self.packed)

    @classmethod
    def from_binary_repr(cls, binary_repr: str):
        """Construct IPv4 from binary representation."""
        # Remove anything that's not a 0 or 1
        i = int(re.sub(r"[^01]", "", binary_repr), 2)
        return cls(i)


if __name__ == "__main__":
    addr = MyIPv4("100.127.40.32")
    mask = MyIPv4("255.192.0.0")  # A /10 prefix
    print(repr(addr & mask))
    print(repr(addr & 0xFFC00000))  # Hex literal for 255.192.0.0

    print(MyIPv4("220.14.9.37").binary_repr)
    print(MyIPv4("255.255.0.0").binary_repr)  # A /16 netmask
    print(repr(MyIPv4.from_binary_repr("11011100 00001110 00001001 00100101")))
