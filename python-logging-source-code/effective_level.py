import logging

logger = logging.getLogger("app")
print(logger.level)  # No!
print(logger.getEffectiveLevel())
print(logger.parent)
print(logger.parent.level)

root = logging.getLogger()  # Or getLogger("")
print(root)
print(root.parent is None)
print(root.root is root)  # Self-referential
print(root is logging.root)
print(root.getEffectiveLevel())
