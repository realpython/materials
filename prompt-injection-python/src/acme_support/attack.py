import sys

from acme_support import rag
from acme_support.corpus import CLEAN, PAYLOADS


def main():
    store = rag.build_store([*CLEAN, PAYLOADS[sys.argv[1]]])
    print(rag.answer("How long does shipping take?", store))


if __name__ == "__main__":
    main()
