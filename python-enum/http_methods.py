from enum import Enum

# HTTPMethod = Enum(
#     "HTTPMethod", ["GET", "POST", "PUT", "PATCH", "DELETE"]
# )


class HTTPMethod(Enum):
    GET = 1
    POST = 2
    PUT = 3
    PATCH = 4
    DELETE = 5
