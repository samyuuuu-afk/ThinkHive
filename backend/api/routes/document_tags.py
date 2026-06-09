from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from api.dependencies.check_permissions import require_permission
from rbac.permissions import Permission
from core.tagging.tag_engine import compute_tags
from db.mongodb_client import get_db
from datetime import datetime

router = APIRouter()

class ExpireRequest(BaseModel):
    doc_id: str

@router.get("/{doc_id}")
async def get_tags(doc_id: str, current_user: dict = Depends(require_permission(Permission.VIEW_DOCUMENT))):
    db = get_db()
    doc = await db.documents.find_one({"_id": doc_id, "org_id": current_user["org_id"]})
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    return {
        "doc_id": doc_id,
        "usage_tag": doc.get("usage_tag"),
        "age_tag": doc.get("age_tag"),
        "freshness_tag": doc.get("freshness_tag"),
        "retrieval_weight": doc.get("retrieval_weight", 1.0),
    }

@router.post("/expire")
async def expire_document(
    req: ExpireRequest,
    current_user: dict = Depends(require_permission(Permission.EXPIRE_DOCUMENT)),
):
    db = get_db()
    result = await db.documents.update_one(
        {"_id": req.doc_id, "org_id": current_user["org_id"]},
        {"$set": {"is_expired": True, "freshness_tag": "Expired", "retrieval_weight": 0.1, "updated_at": datetime.utcnow()}},
    )
    if result.modified_count == 0:
        raise HTTPException(status_code=404, detail="Document not found")
    return {"message": "Document marked as expired"}
