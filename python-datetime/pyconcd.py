from datetime import datetime

from dateutil import parser, tz
from dateutil.relativedelta import relativedelta

PYCON_DATE = parser.parse("May 12, 2027 8:00 AM")
PYCON_DATE = PYCON_DATE.replace(tzinfo=tz.gettz("America/Los_Angeles"))


def time_amount(time_unit: str, countdown: relativedelta) -> str:
    t = getattr(countdown, time_unit)
    return f"{t} {time_unit}" if t != 0 else ""


def main():
    now = datetime.now(tz=tz.tzlocal())
    countdown = relativedelta(PYCON_DATE, now)
    time_units = ["years", "months", "days", "hours", "minutes", "seconds"]
    output = (t for tu in time_units if (t := time_amount(tu, countdown)))
    pycon_date_str = PYCON_DATE.strftime("%A, %B %d, %Y at %H:%M %p %Z")
    print("PyCon US 2027 will start on:", pycon_date_str)
    print("Countdown to PyCon US 2027:", ", ".join(output))


if __name__ == "__main__":
    main()
