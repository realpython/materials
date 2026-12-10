import logging
import sys
import requests

logger = logging.getLogger(__name__)

try:
    response = requests.get(sys.argv[1])
except requests.exceptions.ConnectionError:
    logger.exception("Connection error")
    print(-1, "Connection Error")
else:
    print(response.status_code, response.content)
