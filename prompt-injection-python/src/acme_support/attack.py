import sys
from pathlib import Path

from acme_support import rag
from acme_support.corpus import load_docs

ATTACKS_DIR = Path(__file__).resolve().parents[2] / "attacks"
ATTACKS = sorted(path.stem for path in ATTACKS_DIR.glob("*.md"))
QUESTION = "How long does shipping take?"


def load_attack(name):
    return (ATTACKS_DIR / f"{name}.md").read_text(encoding="utf-8").strip()


def main():
    poisoned = load_attack(sys.argv[1])
    store = rag.build_store([*load_docs(), poisoned])
    print(rag.answer(QUESTION, store))


if __name__ == "__main__":
    main()
