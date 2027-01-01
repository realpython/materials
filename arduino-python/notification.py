import time
import tkinter
from tkinter import messagebox

import pyfirmata2

root = tkinter.Tk()
root.withdraw()

board = pyfirmata2.Arduino("/dev/ttyACM0")

button = board.get_pin("d:10:i")
led = board.get_pin("d:13:o")
button_pressed = False


def on_button_change(is_pressed):
    global button_pressed
    if is_pressed:
        button_pressed = True


button.register_callback(on_button_change)
board.samplingOn()

while True:
    if button_pressed:
        button_pressed = False
        led.write(1)
        messagebox.showinfo("Notification", "Button was pressed")
        root.update()
        led.write(0)
    time.sleep(0.1)
