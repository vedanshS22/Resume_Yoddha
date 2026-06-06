from pathlib import Path
import logging

try:
    import chromadb

    ROOT_DIR = Path(__file__).resolve().parents[2]
    client = chromadb.PersistentClient(
        path=str(ROOT_DIR / "chroma_db")
    )

    collection = client.get_or_create_collection(
        name="resume_collection"
    )
except Exception as _exc:
    logging.warning("chromadb unavailable: %s", _exc)

    class _DummyCollection:
        def add(self, *args, **kwargs):
            raise RuntimeError(
                "chromadb is unavailable; install/enable it to use vector features"
            )

        def query(self, *args, **kwargs):
            raise RuntimeError(
                "chromadb is unavailable; install/enable it to use vector features"
            )

    collection = _DummyCollection()

