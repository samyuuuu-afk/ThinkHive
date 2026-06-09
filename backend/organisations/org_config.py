from db.mongodb_client import get_db

async def get_config(org_id: str) -> dict:
    db = get_db()
    org = await db.organisations.find_one({"_id": org_id})
    return org.get("settings", {}) if org else {}

async def update_config(org_id: str, settings: dict) -> bool:
    db = get_db()
    result = await db.organisations.update_one(
        {"_id": org_id}, {"$set": {"settings": settings}}
    )
    return result.modified_count > 0
