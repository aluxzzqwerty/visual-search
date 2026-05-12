from fastapi import (
    APIRouter,
    UploadFile,
    File,
)

from app.services.clip_service import ClipService
from app.services.faiss_service import FaissService
from app.services.image_service import ImageService
from app.services.text_search_service import (
    TextSearchService
)

from app.models.schemas import SearchResponse

router = APIRouter()

clip_service = ClipService()

faiss_service = FaissService()

text_service = TextSearchService()

@router.post(
    '/search',
    response_model=SearchResponse
)
async def search_image(
    file: UploadFile = File(...)
):
    image = await ImageService.read_image(file)

    embedding = clip_service.encode_uploaded_image(
        image
    )

    results = faiss_service.search(embedding)

    return {
        'results': results
    }

@router.get(
    '/text-search',
    response_model=SearchResponse
)
async def text_search(query: str):
    embedding = text_service.encode_text(
        query
    )

    results = faiss_service.search(
        embedding
    )

    return {
        'results': results
    }