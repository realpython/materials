import time

import pyfirmata2

board = pyfirmata2.Arduino("/dev/ttyACM0")


def on_button_change(is_pressed):
    board.digital[13].write(is_pressed)


board.digital[10].mode = pyfirmata2.INPUT
board.digital[10].register_callback(on_button_change)
board.samplingOn()

while True:
    time.sleep(1)
