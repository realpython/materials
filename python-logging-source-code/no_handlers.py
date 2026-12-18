import logging

logger = logging.getLogger("xyz")
logger.debug("mind numbing info here")
logger.critical("storm is coming")

root = logging.getLogger("")
print(root.handlers)
print(root.hasHandlers())
logging.basicConfig()
print(root.handlers)
print(root.hasHandlers())
