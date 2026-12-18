from time import strptime

print(strptime("2019-03-01", "%Y-%m-%d"))

# The default format is "%a %b %d %H:%M:%S %Y"
print(strptime("Fri Mar 01 23:38:40 2019"))
