from pathlib import Path

from langchain_core.documents import Document
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_openai import OpenAIEmbeddings

DOCS_DIR = Path(__file__).resolve().parents[2] / "docs"


def load_docs(folder=DOCS_DIR):
    return [
        path.read_text(encoding="utf-8").strip()
        for path in sorted(Path(folder).glob("*.md"))
    ]


def build_store(texts):
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
    store = InMemoryVectorStore(embeddings)
    store.add_documents([Document(page_content=text) for text in texts])
    return store
