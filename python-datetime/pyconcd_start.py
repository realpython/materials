from datetime import datetime

PYCON_DATE = datetime(year=2027, month=5, day=12, hour=8)
countdown = PYCON_DATE - datetime.now()
print(f"Countdown to PyCon US 2027: {countdown}")
