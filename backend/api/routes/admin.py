from fastapi import APIRouter, Depends
from api.dependencies.check_permissions import require_permission
from rbac.permissions import Permission
from db.mongodb_client import get_db
from pydantic import BaseModel
from datetime import datetime, timedelta
import uuid

router = APIRouter()

class InviteRequest(BaseModel):
    email: str
    role: str = "viewer"

@router.post("/invite")
async def invite_user(
    req: InviteRequest,
    current_user: dict = Depends(require_permission(Permission.INVITE_USER)),
):
    db = get_db()
    token = str(uuid.uuid4())
    invite = {
        "_id": str(uuid.uuid4()),
        "org_id": current_user["org_id"],
        "invited_by": current_user["_id"],
        "email": req.email,
        "role": req.role,
        "token": token,
        "is_used": False,
        "expires_at": datetime.utcnow() + timedelta(days=7),
        "created_at": datetime.utcnow(),
    }
    await db.invites.insert_one(invite)
    return {"invite_token": token, "message": "Invite created"}

@router.get("/audit-logs")
async def get_audit_logs(
    current_user: dict = Depends(require_permission(Permission.VIEW_ANALYTICS)),
):
    db = get_db()
    logs = await db.audit_logs.find({"org_id": current_user["org_id"]}).sort("created_at", -1).limit(100).to_list(100)
    return {"logs": logs}

@router.get("/alerts")
async def get_alerts(current_user: dict = Depends(require_permission(Permission.VIEW_ANALYTICS))):
    db = get_db()
    alerts = await db.alerts.find({"org_id": current_user["org_id"]}).sort("created_at", -1).limit(50).to_list(50)
    return {"alerts": alerts}
