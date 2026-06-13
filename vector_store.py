import json
from pathlib import Path

import faiss
import numpy as np


class VectorStore:
    def __init__(self, index_path: Path, meta_path: Path, dim: int = 384):
        self.index_path = Path(index_path)
        self.meta_path = Path(meta_path)
        self.dim = dim
        self.index = None
        self.metadatas = []
        if self.index_path.exists() and self.meta_path.exists():
            self._load()
        else:
            self._create_index()

    def _create_index(self):
        self.index = faiss.IndexHNSWFlat(self.dim, 32)
        self.index.hnsw.efConstruction = 40
        self.index.hnsw.efSearch = 64
        self.metadatas = []

    def _load(self):
        self.index = faiss.read_index(str(self.index_path))
        with open(self.meta_path, "r", encoding="utf-8") as f:
            self.metadatas = json.load(f)
        self.index.hnsw.efSearch = 64

    def save(self):
        self.index_path.parent.mkdir(parents=True, exist_ok=True)
        faiss.write_index(self.index, str(self.index_path))
        with open(self.meta_path, "w", encoding="utf-8") as f:
            json.dump(self.metadatas, f, ensure_ascii=False, indent=2)

    def add_many(self, embeddings, metadatas):
        vectors = np.asarray(embeddings, dtype="float32")
        faiss.normalize_L2(vectors)
        if self.index is None:
            self._create_index()
        self.index.add(vectors)
        self.metadatas.extend(metadatas)

    def fit(self, embeddings, metadatas):
        self._create_index()
        self.add_many(embeddings, metadatas)
        self.save()

    def search(self, query_embedding, top_k=5):
        if self.index is None or self.index.ntotal == 0:
            return [], []
        vector = np.asarray([query_embedding], dtype="float32")
        faiss.normalize_L2(vector)
        distances, indices = self.index.search(vector, top_k)
        return indices[0].tolist(), distances[0].tolist()

    def count(self):
        return self.index.ntotal if self.index is not None else 0
