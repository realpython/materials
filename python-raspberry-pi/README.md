# Build Physical Projects With Python on the Raspberry Pi

This folder provides the code examples for the Real Python tutorial [Build Physical Projects With Python on the Raspberry Pi](https://realpython.com/python-raspberry-pi/).

## Setup

The scripts use the [gpiozero](https://gpiozero.readthedocs.io/en/stable/) library, which comes preinstalled on Raspberry Pi OS. The code was tested with gpiozero 2.0.1, which is the version that ships with Raspberry Pi OS Trixie, so on a Raspberry Pi you don't need to install anything.

If you want to run the scripts in a virtual environment, then create it with `--system-site-packages` so that the preinstalled gpiozero and its pin drivers stay importable:

```console
$ python3 -m venv --system-site-packages venv
$ source venv/bin/activate
(venv) $ python -m pip install -r requirements.txt
```

The code requires Python 3.9 or later.

## Usage

Wire each circuit as shown in the tutorial, then run the matching script on the Raspberry Pi. Every script keeps running until you stop it with <kbd>Ctrl</kbd>+<kbd>C</kbd>:

- [`button.py`](button.py): Prints a message when a tactile button on GPIO4 is pressed, held, and released.
- [`led.py`](led.py): Blinks an LED on GPIO4 on and off every second.
- [`buzzer.py`](buzzer.py): Beeps an active piezo buzzer on GPIO4 every half second.
- [`pir.py`](pir.py): Prints a message when a PIR motion sensor on GPIO4 detects motion and when the motion stops.
- [`motion_detector.py`](motion_detector.py): A motion-activated alarm that flashes an LED on GPIO14, beeps a buzzer on GPIO15, and logs the start and end time of each motion event to `detected_motion.csv`.

```console
$ python3 motion_detector.py
Readying sensor...
Sensor ready
motion detected
motion ended
```

To try the scripts on a computer without GPIO pins, you can use gpiozero's mock pin factory, for example `GPIOZERO_PIN_FACTORY=mock python3 led.py`.
