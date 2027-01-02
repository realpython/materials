from datetime import date, datetime

print(repr(date.fromisoformat("2020-01-31")))

date_string = "01-31-2020 14:45:37"
format_string = "%m-%d-%Y %H:%M:%S"
print(repr(datetime.strptime(date_string, format_string)))
