from ipaddress import IPv4Address, IPv4Interface, IPv4Network

# CIDR notation: <network_address>/<prefix>
net = IPv4Network("192.4.2.0/24")
print(net.num_addresses)
print(net.prefixlen)
print(repr(net.netmask))

# Membership testing compares the leading bits
print(IPv4Address("192.4.2.12") in net)
print(IPv4Address("192.4.20.2") in net)

print(repr(net.network_address))
print(repr(net.broadcast_address))

# A network can also be built from an address and a netmask
print(repr(IPv4Network("192.4.2.0/255.255.255.0")))

# Any prefix length from 0 to 32 is valid
net = IPv4Network("100.64.0.0/10")
print(net.num_addresses)
print(repr(net.netmask))

# Networks support iteration
net = IPv4Network("192.4.2.0/28")
for addr in net:
    print(addr)

# .hosts() skips the network and broadcast addresses
h = net.hosts()
print(type(h))
print(repr(next(h)))
print(repr(next(h)))

# Indexing gives you a single address without looping
print(repr(net[0]))
print(repr(net[1]))
print(repr(net[-1]))

# Subnets
small_net = IPv4Network("192.0.2.0/28")
big_net = IPv4Network("192.0.0.0/16")
print(small_net.subnet_of(big_net))
print(big_net.supernet_of(small_net))

net = IPv4Network("200.100.10.0/24")
for sn in net.subnets():
    print(sn)

for sn in net.subnets(new_prefix=28):
    print(sn)

# A host interface pairs an address with its network
ifc = IPv4Interface("192.168.1.6/24")
print(repr(ifc.ip))
print(repr(ifc.network))
