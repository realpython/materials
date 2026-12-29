from datetime import datetime

from dateutil import parser, rrule, tz
from dateutil.relativedelta import relativedelta

# Set a time zone
london_now = datetime.now(tz=tz.gettz("Europe/London"))
print(london_now.tzname())  # 'BST' in summer and 'GMT' in winter

# Parse date and time strings
print(repr(parser.parse("Monday, May 4th at 8am")))  # May the 4th be with you!

# Calculate time differences
may_4th = parser.parse("Monday, May 4th, 2020 at 8:00 AM")
print(repr(may_4th + relativedelta(days=+1, years=+5, months=-2)))
release_day = parser.parse("May 25, 1977 at 8:00 AM")
print(repr(relativedelta(may_4th, release_day)))

# Calculate recurring events
print(
    list(
        rrule.rrule(
            rrule.WEEKLY,
            byweekday=(rrule.MO, rrule.FR),
            dtstart=parser.parse("June 1, 2020 at 10 AM"),
            until=parser.parse("June 30, 2020"),
        )
    )
)
print(
    list(
        rrule.rrule(
            rrule.YEARLY,
            count=1,
            byweekday=rrule.SA,
            bymonthday=29,
            bymonth=2,
            dtstart=parser.parse("March 1, 2020"),
        )
    )
)
