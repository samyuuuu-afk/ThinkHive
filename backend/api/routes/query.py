from fastapi import APIRouter, Depends
from pydantic import BaseModel
from api.dependencies.get_current_user import get_current_user
from core.rag.rag_pipeline import run_rag
from db.mongodb_client import get_db
from datetime import datetime

router = APIRouter()

class QueryRequest(BaseModel):
    question: str
    top_k: int = 5

@router.post("/")
async def query(req: QueryRequest, current_user: dict = Depends(get_current_user)):
    result = await run_rag(req.question, current_user["org_id"], req.top_k)
    # Log usage
    db = get_db()
    for doc_id in result.get("source_doc_ids", []):
        await db.documents.update_one(
            {"_id": doc_id},
            {"$inc": {"query_count": 1}, "$set": {"last_queried_at": datetime.utcnow()}},
        )
        await db.usage_logs.insert_one({
            "doc_id": doc_id, "org_id": current_user["org_id"],
            "user_id": current_user["_id"], "query": req.question,
            "queried_at": datetime.utcnow(),
        })
    return result
