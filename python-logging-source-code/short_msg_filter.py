import logging

logger = logging.getLogger("rp")
logger.setLevel(logging.INFO)
logger.addHandler(logging.StreamHandler())
print(logger.filters)  # Initially empty


class ShortMsgFilter(logging.Filter):
    """Only allow records that contain long messages (> 25 chars)."""

    def filter(self, record):
        msg = record.msg
        if isinstance(msg, str):
            return len(msg) > 25
        return False


logger.addFilter(ShortMsgFilter())
print(logger.filters)
logger.info("Reeeeaaaaallllllly long message")  # Length: 31
logger.info("Done")  # Length: <25, no output
