from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from api.dependencies.get_current_user import get_current_user
from core.summarisation.summariser import summarise_document
from db.mongodb_client import get_db

router = APIRouter()

class SummaryRequest(BaseModel):
    doc_id: str

@router.post("/")
async def summarise(req: SummaryRequest, current_user: dict = Depends(get_current_user)):
    db = get_db()
    doc = await db.documents.find_one({"_id": req.doc_id, "org_id": current_user["org_id"]})
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    summary = await summarise_document(doc.get("extracted_text", ""))
    return {"doc_id": req.doc_id, "summary": summary}
