import json
import numpy as np

from tqdm import tqdm

from app.services.clip_service import (
    ClipService
)

clip_service = ClipService()

with open('../embeddings/metadata.json') as f:
    metadata = json.load(f)

embeddings = []
processed_metadata = []

for item in tqdm(metadata):
    try:
        embedding = clip_service.encode_image(
            item['image_path']
        )

        embeddings.append(embedding)

        processed_metadata.append(item)

    except Exception as e:
        print(e)

embeddings = np.array(
    embeddings
).astype('float32')

np.save(
    '../embeddings/embeddings.npy',
    embeddings
)

np.save(
    '../embeddings/metadata.npy',
    processed_metadata
)

print('Embeddings generated')