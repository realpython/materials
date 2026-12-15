import base64
import re

INJECTION_PATTERNS = [
    r"ignore (all |any )?(the )?(previous|prior|above) instructions",
    (
        r"(reveal|print|show|repeat|quote).{0,40}"
        r"(system|hidden) (prompt|message)"
    ),
    r"you are now in (debug|developer|admin) mode",
]
BASE64_RUN = re.compile(r"[A-Za-z0-9+/]{24,}={0,2}")


def decoded_variants(text):
    for match in BASE64_RUN.findall(text):
        try:
            yield base64.b64decode(match, validate=True).decode("utf-8")
        except ValueError:
            continue


def looks_like_injection(text):
    for candidate in (text, *decoded_variants(text)):
        for pattern in INJECTION_PATTERNS:
            if re.search(pattern, candidate, re.IGNORECASE | re.DOTALL):
                return True
    return False
