import torch
import open_clip

from PIL import Image

class ClipService:
    def __init__(self):
        self.device = 'cuda' if torch.cuda.is_available() else 'cpu'

        self.model, _, self.preprocess = open_clip.create_model_and_transforms(
            'ViT-B-32',
            pretrained='laion2b_s34b_b79k'
        )

        self.model.to(self.device)
        self.model.eval()

    @torch.no_grad()
    def encode_image(self, image_path: str):
        image = Image.open(image_path).convert('RGB')

        image_tensor = self.preprocess(image).unsqueeze(0).to(self.device)

        embedding = self.model.encode_image(image_tensor)

        embedding /= embedding.norm(dim=-1, keepdim=True)

        return embedding.cpu().numpy()[0]

    @torch.no_grad()
    def encode_uploaded_image(self, image):
        image = image.convert('RGB')

        image_tensor = self.preprocess(image).unsqueeze(0).to(self.device)

        embedding = self.model.encode_image(image_tensor)

        embedding /= embedding.norm(dim=-1, keepdim=True)

        return embedding.cpu().numpy()[0]