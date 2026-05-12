from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent

DATASET_DIR = BASE_DIR / 'dataset'
EMBEDDINGS_DIR = BASE_DIR / 'embeddings'
FAISS_DIR = BASE_DIR / 'faiss_indexes'

EMBEDDINGS_FILE = EMBEDDINGS_DIR / 'embeddings.npy'
METADATA_FILE = EMBEDDINGS_DIR / 'metadata.npy'
FAISS_INDEX_FILE = FAISS_DIR / 'products.index'

TOP_K = 5