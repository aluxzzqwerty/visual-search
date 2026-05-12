from pathlib import Path
import json

DATASET_PATH = Path(
    '../dataset/deepfashion'
)

OUTPUT_FILE = Path(
    '../embeddings/metadata.json'
)

image_extensions = [
    '.jpg',
    '.jpeg',
    '.png'
]

items = []

for image_path in DATASET_PATH.rglob('*'):
    if image_path.suffix.lower() in image_extensions:
        items.append({
            'image_path': str(image_path)
        })

with open(OUTPUT_FILE, 'w') as f:
    json.dump(items, f)

print(
    f'Processed {len(items)} images'
)
