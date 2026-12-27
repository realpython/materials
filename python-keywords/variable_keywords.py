response = {"headers": {}, "errors": [], "data": {"id": 42}}
del response["headers"]
del response["errors"]
print(response)

x = 0


def inc():
    global x
    x += 1


inc()
print(x)
inc()
print(x)
