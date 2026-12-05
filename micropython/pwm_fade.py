from machine import Pin, PWM
import time

# Set our pin 2 to PWM
pwm = PWM(Pin(2))

# Frequency = 100hz
pwm.freq(100)

while True:
    # Brightness between 0 and 65535
    for brightness in range(0, 65535, 5000):
        pwm.duty_u16(brightness)
        print(brightness)
        time.sleep(0.1)

    # Brightness between 65535 and 0
    for brightness in range(65535, 0, -5000):
        pwm.duty_u16(brightness)
        print(brightness)
        time.sleep(0.1)
