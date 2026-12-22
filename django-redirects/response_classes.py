"""The HttpResponseRedirect class in the Python shell.

Run with: python response_classes.py
"""

from django.conf import settings

settings.configure()

from django.http import HttpResponseRedirect  # noqa: E402

redirect = HttpResponseRedirect("/redirect/success/")
print(redirect.status_code)
print(repr(redirect["Location"]))
