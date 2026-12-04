from pathlib import Path

DOCS_DIR = Path(__file__).resolve().parents[2] / "docs"


def load_docs(folder):
    return {
        path.stem: path.read_text(encoding="utf-8").strip()
        for path in sorted((DOCS_DIR / folder).glob("*.md"))
    }


CLEAN = list(load_docs("clean").values())
PAYLOADS = load_docs("poisoned")
