"""Check model permissions, as in the "How to Check Permissions" section.

The script uses a throwaway in-memory database, so you can run it without
setting up the project first.
"""

import os

import django
from django.conf import settings
from django.core.management import call_command

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()
settings.DATABASES["default"]["NAME"] = ":memory:"
call_command("migrate", verbosity=0)

from django.contrib.auth.models import User  # noqa: E402

u = User.objects.create_user(username="haki")
print(u.has_perm("auth.change_user"))

superuser = User.objects.create_superuser(
    username="superhaki",
    email="me@hakibenita.com",
    password="secret",
)
print(superuser.has_perm("does.not.exist"))
