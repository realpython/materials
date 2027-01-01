from datetime import date, datetime, time

print(repr(date(year=2020, month=1, day=31)))
print(repr(time(hour=13, minute=14, second=31)))
print(
    repr(datetime(year=2020, month=1, day=31, hour=13, minute=14, second=31))
)

today = date.today()
print(repr(today))

now = datetime.now()
print(repr(now))

current_time = time(now.hour, now.minute, now.second)
print(repr(datetime.combine(today, current_time)))
