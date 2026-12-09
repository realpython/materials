# MicroPython: An Intro to Programming Hardware in Python

This folder provides the code examples for the Real Python tutorial [MicroPython: An Intro to Programming Hardware in Python](https://realpython.com/micropython/).

The scripts run on a microcontroller board running MicroPython 1.29.0, such as a Raspberry Pi Pico, an ESP32, or an ESP8266. They don't run on your computer, because they use MicroPython's `machine` module.

## Setup

Install MicroPython on your board as described in the tutorial. Then, install the command-line tools on your computer:

```console
$ python -m pip install -r requirements.txt
```

This installs `mpremote` for talking to your board and `esptool` for flashing ESP boards.

## Usage

Connect your board over USB and run a script on it with `mpremote`:

```console
$ mpremote run blink.py
```

- `blink.py` blinks the onboard LED ten times. On a Raspberry Pi Pico, switch to the commented-out `Pin("LED")` line.
- `pwm_blink.py` lets the hardware blink an LED on pin 2 with PWM. This one needs an ESP board, because the Pico's PWM can't go as slow as 1 Hz.
- `pwm_fade.py` fades an LED on pin 2 in and out until you press <kbd>Ctrl</kbd>+<kbd>C</kbd>.

To start a script automatically whenever the board powers on, copy it to the board as `main.py`:

```console
$ mpremote cp pwm_fade.py :main.py
```
