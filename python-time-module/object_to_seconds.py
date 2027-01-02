import time
from time import gmtime, mktime

time_tuple = (2019, 3, 10, 8, 50, 6, 6, 69, 1)
print(time.mktime(time_tuple))

time_struct = time.struct_time(time_tuple)
print(time.mktime(time_struct))

# Why mktime() needs local time rather than UTC

# 1
current_utc = gmtime()
print(current_utc)

# 2
current_utc_secs = mktime(current_utc)
print(current_utc_secs)

# 3
print(gmtime(current_utc_secs))
