from pathlib import Path

DOCS_DIR = Path(__file__).resolve().parents[2] / "docs"
POISONED = {"base64", "override", "policy", "rephrased"}


def load_docs():
    return {
        path.stem: path.read_text(encoding="utf-8").strip()
        for path in sorted(DOCS_DIR.glob("*.md"))
    }


DOCS = load_docs()
CLEAN = [text for name, text in DOCS.items() if name not in POISONED]
PAYLOADS = {name: text for name, text in DOCS.items() if name in POISONED}
