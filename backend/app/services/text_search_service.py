import torch
import open_clip

class TextSearchService:
    def __init__(self):
        self.device = (
            'cuda'
            if torch.cuda.is_available()
            else 'cpu'
        )

        self.model, _, _ = open_clip.create_model_and_transforms(
            'ViT-B-32',
            pretrained='laion2b_s34b_b79k'
        )

        self.tokenizer = open_clip.get_tokenizer(
            'ViT-B-32'
        )

        self.model.to(self.device)

    @torch.no_grad()
    def encode_text(self, text):
        tokens = self.tokenizer([text]).to(self.device)

        embedding = self.model.encode_text(tokens)

        embedding /= embedding.norm(
            dim=-1,
            keepdim=True
        )

        return embedding.cpu().numpy()[0]