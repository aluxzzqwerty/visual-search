import faiss
import numpy as np

embeddings = np.load(
    '../embeddings/embeddings.npy'
)

embedding_dim = embeddings.shape[1]

index = faiss.IndexHNSWFlat(
    embedding_dim,
    32
)

index.add(embeddings)

faiss.write_index(
    index,
    '../faiss_indexes/products.index'
)

print(
    f'Indexed {index.ntotal} vectors'
)