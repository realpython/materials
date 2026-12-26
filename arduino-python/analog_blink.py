import time

import pyfirmata2

board = pyfirmata2.Arduino("/dev/ttyACM0")

analog_input = board.get_pin("a:0:i")
led = board.get_pin("d:13:o")
delay = 0.5


def update_delay(analog_value):
    global delay
    delay = analog_value + 0.01


analog_input.register_callback(update_delay)
board.samplingOn(100)

while True:
    led.write(1)
    time.sleep(delay)
    led.write(0)
    time.sleep(delay)
