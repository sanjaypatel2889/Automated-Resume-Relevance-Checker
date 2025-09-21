"""Base VectorStore interface."""
from typing import List, Any

class VectorStore:
    def add(self, ids: List[str], vectors: Any, metadata: List[dict] = None):
        raise NotImplementedError

    def query(self, vector, top_k: int = 5):
        raise NotImplementedError
