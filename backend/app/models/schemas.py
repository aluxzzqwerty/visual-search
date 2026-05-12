from pydantic import BaseModel
from typing import List

class SearchResult(BaseModel):
    image_path: str
    score: float

class SearchResponse(BaseModel):
    results: List[SearchResult]