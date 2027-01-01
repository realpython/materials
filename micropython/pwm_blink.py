from machine import Pin, PWM

# Set our pin 2 to PWM
pwm = PWM(Pin(2))

# Brightness between 0 and 65535
pwm.duty_u16(45000)

# Frequency in Hertz
pwm.freq(1)
