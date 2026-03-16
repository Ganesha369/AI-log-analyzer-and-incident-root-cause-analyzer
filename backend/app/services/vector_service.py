import faiss
import numpy as np
from typing import List, Dict

class VectorService:
    def init(self, dimension: int = 1536):
        self.dimension = dimension
        self.index = faiss.IndexFlatL2(dimension)
        self.metadata = []

    def add_logs(self, embeddings: np.ndarray, logs_metadata: List[Dict]):
        self.index.add(embeddings.astype('float32'))
        self.metadata.extend(logs_metadata)

    def search(self, query_embedding: np.ndarray, k: int = 5):
        distances, indices = self.index.search(query_embedding.astype('float32'), k)
        return [{"metadata": self.metadata[idx], "score": float(distances[0][i])} for i, idx in enumerate(indices[0]) if idx != -1]

vector_store = VectorService()
