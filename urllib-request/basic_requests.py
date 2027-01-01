"""Make basic GET requests for an HTML page and for JSON data."""

import json
from urllib.request import urlopen

with urlopen("https://www.example.com") as response:
    body = response.read()

print(body[:15])

url = "https://jsonplaceholder.typicode.com/todos/1"
with urlopen(url) as response:
    body = response.read()

todo_item = json.loads(body)
print(todo_item)
