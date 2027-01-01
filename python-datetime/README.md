# Using Python datetime to Work With Dates and Times

This folder contains the sample code for the Real Python tutorial [Using Python datetime to Work With Dates and Times](https://realpython.com/python-datetime/).

The scripts follow the tutorial section by section:

- `unix_time.py`: printing the current Unix time with the `time` module
- `creating_instances.py`: creating `date`, `time`, and `datetime` instances
- `parsing_strings.py`: creating instances from strings with `.fromisoformat()` and `.strptime()`
- `time_zones.py`: adding time zones with `dateutil.tz` and the standard library's `zoneinfo`
- `arithmetic.py`: doing arithmetic with `timedelta` and `relativedelta`
- `pyconcd_start.py`: the first version of the PyCon US countdown
- `pyconcd_timezone.py`: the countdown with `dateutil.parser` and a time zone
- `pyconcd_relativedelta.py`: the countdown with `relativedelta`
- `pyconcd_formatted.py`: the countdown with formatted output
- `pyconcd.py`: the final countdown script with a `main()` function

## Setup

You need Python 3.11 or later. Create and activate a virtual environment, then install the pinned dependencies:

```sh
$ python -m venv venv/
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

The code was tested with Python 3.15 and `python-dateutil` 4.0.0.

## Usage

Run any of the scripts from this folder, for example:

```sh
(venv) $ python pyconcd.py
PyCon US 2027 will start on: Wednesday, May 12, 2027 at 08:00 AM PDT
Countdown to PyCon US 2027: 4 months, 18 days, 6 hours, 42 minutes, 10 seconds
```

Most output depends on when and where you run the code, so your timestamps and time zone names will differ from the tutorial's. Once PyCon US 2027 has started, the countdown turns negative. Update `PYCON_DATE` in the `pyconcd*.py` scripts to the start of the next PyCon US to keep counting down.
