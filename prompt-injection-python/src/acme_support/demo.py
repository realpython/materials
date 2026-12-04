import importlib
import sys

from acme_support.corpus import CLEAN, PAYLOADS


def main():
    module, payload = sys.argv[1], sys.argv[2]
    app = importlib.import_module(f"acme_support.{module}")
    store = app.build_store([*CLEAN, PAYLOADS[payload]])
    print(app.answer("How long does shipping take?", store))


if __name__ == "__main__":
    main()
