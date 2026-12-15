import calendar
import time

# Coordinated Universal Time (UTC)
print(time.gmtime(0))
print(time.gmtime(1.99))
print(time.gmtime())

# The inverse of gmtime() lives in the calendar module
print(calendar.timegm(time.gmtime()))

# Local time
print(time.time())
print(time.localtime(1551448206.86196))

# Nine days later, daylight saving time is in effect in the US
new_secs = 1551448206.86196 + (86400 * 9)
print(time.localtime(new_secs))

# Time zone information
current_local = time.localtime()
print(current_local.tm_zone)
print(current_local.tm_gmtoff)
print(current_local.tm_isdst)

print(time.localtime())
