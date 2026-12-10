import time
from time import ctime

# Seconds in a day
print(60 * 60 * 24)

# The epoch
print(time.gmtime(0))

# Seconds since the epoch as a float
t = time.time()
print(t)

# Seconds since the epoch as a string representing local time
print(ctime(t))
print(ctime())
