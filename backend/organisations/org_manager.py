from datetime import datetime
from db.mongodb_client import get_db
from db.models.organisation_model import OrganisationModel

async def create_org(data: dict) -> dict:
    db = get_db()
    result = await db.organisations.insert_one(data)
    return {"id": str(result.inserted_id), **data}

async def get_org(org_id: str) -> dict | None:
    db = get_db()
    return await db.organisations.find_one({"_id": org_id})

async def update_org(org_id: str, updates: dict) -> bool:
    db = get_db()
    updates["updated_at"] = datetime.utcnow()
    result = await db.organisations.update_one({"_id": org_id}, {"$set": updates})
    return result.modified_count > 0
