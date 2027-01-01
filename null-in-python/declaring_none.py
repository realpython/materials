try:
    print(bar)  # bar isn't defined yet
except NameError as error:
    print(f"NameError: {error}")

# A variable only starts life as None when you assign None to it
bar = None
print(bar)
