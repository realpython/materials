"""Unvalidated Redirects Can Compromise Security.

Run with: python url_safety.py
"""

from django.utils.http import url_has_allowed_host_and_scheme

# A relative URL is considered safe
print(url_has_allowed_host_and_scheme("/profile/", allowed_hosts=None))

# A URL pointing to another host is generally not considered safe
print(
    url_has_allowed_host_and_scheme(
        "https://myawesomedjangowebapp.com/profile/", allowed_hosts=None
    )
)

# A URL pointing to another host is considered safe if its host is
# provided in allowed_hosts
print(
    url_has_allowed_host_and_scheme(
        "https://myawesomedjangowebapp.com/profile/",
        allowed_hosts={"myawesomedjangowebapp.com"},
    )
)

# If require_https is True, a URL using the http scheme is not safe
print(
    url_has_allowed_host_and_scheme(
        "http://myawesomedjangowebapp.com/profile/",
        allowed_hosts={"myawesomedjangowebapp.com"},
        require_https=True,
    )
)
