import logging

print("To iterate is %s, to recurse %s" % ("human", "divine"))

# Bad! Check out a more efficient alternative below.
logging.warning("To iterate is %s, to recurse %s" % ("human", "divine"))

# Better: formatting doesn't occur until it really needs to.
logging.warning("To iterate is %s, to recurse %s", "human", "divine")
