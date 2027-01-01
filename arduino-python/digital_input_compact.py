import time

import pyfirmata2

board = pyfirmata2.Arduino("/dev/ttyACM0")

button = board.get_pin("d:10:i")
led = board.get_pin("d:13:o")


def on_button_change(is_pressed):
    led.write(is_pressed)


button.register_callback(on_button_change)
board.samplingOn()

while True:
    time.sleep(1)
