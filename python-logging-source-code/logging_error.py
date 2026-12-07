import logging

# Logging suppresses the internal TypeError and prints its traceback instead.
logging.critical("This %s has too many arguments", "msg", "other")
print("The program carries on.")
