from pressure import (
    measure_pressure,
    run_critical_safeties,
    run_standard_safeties,
)


def control_pressure():
    while True:
        pressure = measure_pressure()
        if pressure > 700:
            run_critical_safeties()
        elif 500 < pressure <= 700:
            run_standard_safeties()
        elif pressure <= 500:
            break
    print("Wow! The system is safe...")


if __name__ == "__main__":
    control_pressure()
