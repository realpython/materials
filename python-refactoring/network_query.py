import jmespath

from network_data import data

print(jmespath.search("network.lines", data))
print(jmespath.search("network.lines[*].number", data))
print(jmespath.search("network.lines[?number==`3`]", data))
print(jmespath.search("network.lines[?number==`3`].color", data))
