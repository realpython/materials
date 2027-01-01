import builtins
import io
import pickle

SAFE_BUILTINS = {"range", "list", "dict", "set", "tuple"}


class RestrictedUnpickler(pickle.Unpickler):
    def find_class(self, module, name):
        if module == "builtins" and name in SAFE_BUILTINS:
            return getattr(builtins, name)
        raise pickle.UnpicklingError(f"'{module}.{name}' is forbidden")


def safe_loads(data):
    return RestrictedUnpickler(io.BytesIO(data)).load()
