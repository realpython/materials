from datetime import datetime

from dateutil import parser, tz
from dateutil.relativedelta import relativedelta

PYCON_DATE = parser.parse("May 12, 2027 8:00 AM")
PYCON_DATE = PYCON_DATE.replace(tzinfo=tz.gettz("America/Los_Angeles"))
now = datetime.now(tz=tz.tzlocal())

countdown = relativedelta(PYCON_DATE, now)
print(f"Countdown to PyCon US 2027: {countdown}")
