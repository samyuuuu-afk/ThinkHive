from typing import List
from rbac.permissions import Permission
from db.mongodb_client import get_db

async def create_custom_role(org_id: str, role_name: str, permissions: List[str]) -> dict:
    db = get_db()
    doc = {
        "org_id": org_id,
        "role_name": role_name,
        "permissions": permissions,
    }
    result = await db.custom_roles.insert_one(doc)
    return {"id": str(result.inserted_id), **doc}

async def get_custom_role(org_id: str, role_name: str) -> dict | None:
    db = get_db()
    return await db.custom_roles.find_one({"org_id": org_id, "role_name": role_name})
