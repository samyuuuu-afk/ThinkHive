import os, uuid, shutil
from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from api.dependencies.get_current_user import get_current_user
from api.dependencies.check_permissions import require_permission
from rbac.permissions import Permission
from tasks.ingestion_task import ingest_document
from db.mongodb_client import get_db
from config import UPLOAD_DIR
from datetime import datetime

router = APIRouter()

ALLOWED_TYPES = {"application/pdf", "text/plain",
                 "application/vnd.openxmlformats-officedocument.wordprocessingml.document"}

@router.post("/")
async def upload_document(
    file: UploadFile = File(...),
    current_user: dict = Depends(require_permission(Permission.UPLOAD_DOCUMENT)),
):
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(status_code=400, detail="Unsupported file type")

    os.makedirs(UPLOAD_DIR, exist_ok=True)
    doc_id = str(uuid.uuid4())
    dest = os.path.join(UPLOAD_DIR, f"{doc_id}_{file.filename}")

    with open(dest, "wb") as f:
        shutil.copyfileobj(file.file, f)

    db = get_db()
    doc = {
        "_id": doc_id,
        "org_id": current_user["org_id"],
        "uploaded_by": current_user["_id"],
        "filename": file.filename,
        "file_type": file.content_type,
        "file_path": dest,
        "query_count": 0,
        "retrieval_weight": 1.0,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow(),
    }
    await db.documents.insert_one(doc)

    ingest_document.delay(doc_id, dest, file.content_type, current_user["org_id"])
    return {"doc_id": doc_id, "message": "Upload started"}
