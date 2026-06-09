from fastapi import APIRouter, Depends
from pydantic import BaseModel
from api.dependencies.get_current_user import get_current_user
from core.rag.retriever import semantic_search

router = APIRouter()

class SearchRequest(BaseModel):
    query: str
    top_k: int = 10

@router.post("/")
async def search(req: SearchRequest, current_user: dict = Depends(get_current_user)):
    results = await semantic_search(req.query, current_user["org_id"], req.top_k)
    return {"results": results}
