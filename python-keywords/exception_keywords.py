def miles_per_gallon(miles, gallons):
    try:
        mpg = miles / gallons
    except ZeroDivisionError:
        mpg = None
    except TypeError as exc:
        print("you need to provide numbers")
        raise exc
    else:
        mpg = float(mpg) if mpg is not None else mpg
    finally:
        print(f"miles_per_gallon({miles}, {gallons})")
    return mpg


print(miles_per_gallon(10, 1))
print(miles_per_gallon(10, 0))

try:
    miles_per_gallon("lots", "many")
except TypeError as exc:
    print(f"TypeError: {exc}")

try:
    1 / 0
except ZeroDivisionError:  # This is best
    pass
