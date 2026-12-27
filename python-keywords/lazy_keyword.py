import sys

lazy import json

print("json" in sys.modules)
print(json.dumps({"hello": "world"}))
print("json" in sys.modules)
