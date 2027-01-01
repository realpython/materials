from datetime import datetime, timedelta

from dateutil.relativedelta import relativedelta

now = datetime(2020, 1, 26, 9, 37, 46, 380905)
print(repr(now))

tomorrow = timedelta(days=+1)
print(repr(now + tomorrow))

yesterday = timedelta(days=-1)
print(repr(now + yesterday))

delta = timedelta(days=+3, hours=-4)
print(repr(now + delta))

tomorrow = relativedelta(days=+1)
print(repr(now + tomorrow))

delta = relativedelta(years=+5, months=+1, days=+3, hours=-4, minutes=-30)
print(repr(now + delta))

tomorrow = datetime(2020, 1, 27, 9, 37, 46, 380905)
print(repr(relativedelta(now, tomorrow)))
