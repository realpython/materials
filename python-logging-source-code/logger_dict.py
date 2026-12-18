import logging
from pprint import pprint

print(logging.Logger.manager.loggerDict)

import asyncio  # noqa: E402, F401

pprint(logging.Logger.manager.loggerDict)

obj1 = logging.getLogger("asyncio")
obj2 = logging.Logger.manager.loggerDict["asyncio"]
print(obj1 is obj2)
