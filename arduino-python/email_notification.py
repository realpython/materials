import smtplib
import ssl
import time

import pyfirmata2


def send_email():
    port = 465  # For SSL
    smtp_server = "smtp.gmail.com"
    sender_email = "<your email address>"
    receiver_email = "<destination email address>"
    password = "<app password>"
    message = """Subject: Arduino Notification\n The switch was turned on."""

    context = ssl.create_default_context()
    with smtplib.SMTP_SSL(smtp_server, port, context=context) as server:
        print("Sending email")
        server.login(sender_email, password)
        server.sendmail(sender_email, receiver_email, message)


board = pyfirmata2.Arduino("/dev/ttyACM0")

button = board.get_pin("d:10:i")


def on_button_change(is_pressed):
    if is_pressed:
        send_email()


button.register_callback(on_button_change)
board.samplingOn()

while True:
    time.sleep(1)
