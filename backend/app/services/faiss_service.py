import faiss
import numpy as np

from app.utils.config import (
    FAISS_INDEX_FILE,
    METADATA_FILE,
)

class FaissService:
    def __init__(self):
        self.index = faiss.read_index(str(FAISS_INDEX_FILE))

        self.metadata = np.load(
            METADATA_FILE,
            allow_pickle=True
        )

    def search(self, embedding, top_k=5):
        embedding = np.array([embedding]).astype('float32')

        distances, indices = self.index.search(
            embedding,
            top_k
        )

        results = []

        for score, idx in zip(distances[0], indices[0]):
            item = self.metadata[idx]

            results.append({
                'image_path': item['image_path'],
                'score': float(score)
            })

        return results