import time

import pyfirmata2

board = pyfirmata2.Arduino("/dev/ttyACM0")

analog_input = board.get_pin("a:0:i")


def print_value(analog_value):
    print(analog_value)


analog_input.register_callback(print_value)
board.samplingOn(100)

while True:
    time.sleep(1)
