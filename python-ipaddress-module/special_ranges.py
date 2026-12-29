from ipaddress import IPv4Address, IPv4Network

# One way to tell that an address is private: check the range
print(IPv4Address("10.243.156.214") in IPv4Network("10.0.0.0/8"))

# Link-local addresses are only reachable within a subnet
timesync_addr = IPv4Address("169.254.169.123")
print(timesync_addr.is_link_local)

# The is_* properties test for special address types
print(IPv4Address("10.243.156.214").is_private)
print(IPv4Address("127.0.0.1").is_loopback)
print([i for i in dir(IPv4Address) if i.startswith("is_")])

# .is_private and .is_global aren't opposites of each other
shared_addr = IPv4Address("100.64.0.1")
print(shared_addr.is_private)
print(shared_addr.is_global)
