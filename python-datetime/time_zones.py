from datetime import datetime
from zoneinfo import ZoneInfo

from dateutil import tz

now = datetime.now(tz=tz.tzlocal())
print(repr(now))
print(now.tzname())

London_tz = tz.gettz("Europe/London")
now = datetime.now(tz=London_tz)
print(repr(now.tzinfo))
print(now.tzname())

print(repr(datetime.now(tz=tz.UTC)))

London_tz = ZoneInfo("Europe/London")
now = datetime.now(tz=London_tz)
print(repr(now.tzinfo))
print(now.tzname())
