from pathlib import Path

DOCS_DIR = Path(__file__).resolve().parents[2] / "docs"


def load_docs(folder=DOCS_DIR):
    return [
        path.read_text(encoding="utf-8").strip()
        for path in sorted(Path(folder).glob("*.md"))
    ]
