"""Create a PrettyPrinter object with custom defaults."""

from pprint import PrettyPrinter

from example_data import get_users

users = get_users()

custom_printer = PrettyPrinter(
    indent=4,
    width=100,
    depth=2,
    compact=True,
    sort_dicts=False,
    underscore_numbers=True,
)

custom_printer.pprint(users[0])

number_list = [123456789, 10000000000000]
custom_printer.pprint(number_list)
