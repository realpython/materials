from time import sleep

# Simulated readings, so the script runs without real equipment
READINGS = iter([95, 150, 120])


def measure_temp():
    return next(READINGS)


temp = measure_temp()  # Initial temperature measurement

while temp < 100 or temp > 140:
    print("Temperature outside the recommended range")
    print("New Temperature measure in 30 seconds")
    sleep(30)
    print("Measuring Temperature...")
    temp = measure_temp()
    print(f"The new Temperature is {temp} ºF")
