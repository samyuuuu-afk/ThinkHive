from fastapi import Depends, HTTPException
from api.dependencies.get_current_user import get_current_user
from db.mongodb_client import get_db

async def get_current_org(current_user: dict = Depends(get_current_user)) -> dict:
    db = get_db()
    org = await db.organisations.find_one({"_id": current_user.get("org_id")})
    if not org:
        raise HTTPException(status_code=404, detail="Organisation not found")
    return org
