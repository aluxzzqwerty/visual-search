from PIL import Image

import io

class ImageService:
    @staticmethod
    async def read_image(file):
        contents = await file.read()

        image = Image.open(
            io.BytesIO(contents)
        )

        return image