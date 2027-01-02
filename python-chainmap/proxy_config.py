from collections import ChainMap

cmd_proxy = {}  # The user doesn't provide a proxy
local_proxy = {"proxy": "proxy.local.com"}
system_proxy = {"proxy": "proxy.global.com"}

config = ChainMap(cmd_proxy, local_proxy, system_proxy)
print(config["proxy"])
