# Arduino With Python: How to Get Started

Source files supporting the [Arduino With Python: How to Get Started](https://realpython.com/arduino-python/) tutorial on [Real Python](https://realpython.com).

## Setup

You need an Arduino Uno, or a compatible board, running the StandardFirmata sketch. Upload it once from the Arduino IDE by selecting *File → Examples → Firmata → StandardFirmata*.

You should first create a virtual environment:

```sh
$ python -m venv venv
$ source venv/bin/activate
```

Then install the dependencies:

```sh
(venv) $ python -m pip install -r requirements.txt
```

The scripts require Python 3.11 or later and were tested with Python 3.15 and pyFirmata2 2.5.1.

## Usage

Every script connects to the board on `/dev/ttyACM0`. Change the port name at the top of the script to match your system, for example `"COM4"` on Windows or `"/dev/cu.usbmodem14101"` on macOS, or pass `pyfirmata2.Arduino.AUTODETECT` to let pyFirmata2 look for the board.

| Script | Circuit | What it does |
| --- | --- | --- |
| `blink.py` | Built-in LED | Blinks the LED on pin 13 once per second |
| `digital_input.py` | Push button on pin 10, LED on pin 13 | Turns the LED on while the button is pressed |
| `digital_input_compact.py` | Same as above | Same, using `board.get_pin()` |
| `analog_input.py` | Potentiometer on A0 | Prints the analog readings |
| `analog_blink.py` | Potentiometer on A0, LED on pin 13 | Controls the blink rate with the potentiometer |
| `analog_output.py` | Potentiometer on A0, LED on pin 11 | Controls the LED brightness with PWM |
| `notification.py` | Push button on pin 10, LED on pin 13 | Shows a Tkinter message box when you press the button |
| `email_notification.py` | Push button on pin 10 | Sends an email when you press the button |

Run a script from the command line, for example:

```sh
(venv) $ python blink.py
```

Press Ctrl+C to stop a script. Before running `email_notification.py`, fill in your email addresses and an app password in `send_email()`.
