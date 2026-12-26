import time

import pyfirmata2

board = pyfirmata2.Arduino("/dev/ttyACM0")

analog_input = board.get_pin("a:0:i")
led = board.get_pin("d:11:p")


def set_brightness(analog_value):
    led.write(analog_value)


analog_input.register_callback(set_brightness)
board.samplingOn(100)

while True:
    time.sleep(1)
