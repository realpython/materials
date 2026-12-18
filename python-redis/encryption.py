"""Encrypt serialized data client-side before it reaches Redis."""

import json

import redis
from cryptography.fernet import Fernet

r = redis.Redis(db=5)

cipher = Fernet(Fernet.generate_key())
info = {
    "cardnum": 2211849528391929,
    "exp": [2030, 9],
    "cv2": 842,
}
print(r.set("user:1000", cipher.encrypt(json.dumps(info).encode("utf-8"))))
print(r.get("user:1000"))
print(cipher.decrypt(r.get("user:1000")))
print(json.loads(cipher.decrypt(r.get("user:1000"))))
