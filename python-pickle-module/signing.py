import hashlib
import hmac
import pickle


def dumps_signed(obj, secret_key):
    pickled = pickle.dumps(obj)
    signature = hmac.new(secret_key, pickled, hashlib.sha256).digest()
    return signature + pickled


def loads_signed(data, secret_key):
    signature, pickled = data[:32], data[32:]
    expected = hmac.new(secret_key, pickled, hashlib.sha256).digest()
    if not hmac.compare_digest(signature, expected):
        raise ValueError("signature mismatch: the data was tampered with")
    return pickle.loads(pickled)
