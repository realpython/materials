from ipaddress import IPv4Address

# An IPv4 address is a 32-bit integer in quad-dotted notation
print(220 * (256**3) + 14 * (256**2) + 9 * (256**1) + 37 * (256**0))

addr = IPv4Address("220.14.9.37")
print(repr(addr))

# The constructor also accepts an int or the packed bytes
print(repr(IPv4Address(3691907365)))
print(repr(IPv4Address(b"\xdc\x0e\t%")))

# And the conversions work in the other direction
print(int(addr))
print(addr.packed)

# Addresses are hashable, so they work as dictionary keys
num_connections = {
    IPv4Address("220.14.9.37"): 2,
    IPv4Address("100.201.0.4"): 16,
    IPv4Address("8.240.12.2"): 4,
}
print(num_connections[IPv4Address("100.201.0.4")])

# Comparisons use the underlying integer
print(IPv4Address("220.14.9.37") > IPv4Address("8.240.12.2"))

addrs = (
    IPv4Address("220.14.9.37"),
    IPv4Address("8.240.12.2"),
    IPv4Address("100.201.0.4"),
)
for a in sorted(addrs):
    print(a)
