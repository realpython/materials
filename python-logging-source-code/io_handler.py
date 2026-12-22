import io
import logging

logger = logging.getLogger("abc")
logger.setLevel(logging.DEBUG)
print(logger.handlers)


class IOHandler(logging.StreamHandler):
    def flush(self):
        pass  # No-op


stream = io.StringIO()
h = IOHandler(stream)
h.setLevel(logging.INFO)
logger.addHandler(h)

logger.debug("extraneous info")
logger.warning("you've been warned")
logger.critical("SOS")

try:
    print(stream.getvalue())
finally:
    stream.close()
