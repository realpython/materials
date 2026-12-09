import locale
import time
from datetime import date

# Converting with asctime()
print(time.asctime(time.gmtime()))
print(time.asctime(time.localtime()))
print(time.asctime())

# Formatting with strftime()
print(time.strftime("%Y-%m-%d", time.localtime()))

# The same ISO 8601 date with datetime
print(date(year=2019, month=3, day=1).isoformat())

# strftime() accounts for locale, asctime() doesn't
print(time.asctime())
print(time.strftime("%c", time.localtime()))

# Chinese - Hong Kong. The locale name depends on your platform.
for name in ("zh_HK", "zh_HK.UTF-8"):
    try:
        print(locale.setlocale(locale.LC_TIME, name))
        break
    except locale.Error:
        print("Locale", repr(name), "isn't available on this system")
print(time.asctime())
print(time.strftime("%c", time.localtime()))
locale.setlocale(locale.LC_TIME, "")

# Without the time tuple, strftime() uses localtime()
print(time.strftime("The current local datetime is: %c"))
