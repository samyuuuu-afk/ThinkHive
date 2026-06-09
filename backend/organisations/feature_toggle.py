from db.mongodb_client import get_db

async def enable_feature(org_id: str, feature: str) -> bool:
    db = get_db()
    result = await db.organisations.update_one(
        {"_id": org_id},
        {"$set": {f"feature_flags.{feature}": True}},
    )
    return result.modified_count > 0

async def disable_feature(org_id: str, feature: str) -> bool:
    db = get_db()
    result = await db.organisations.update_one(
        {"_id": org_id},
        {"$set": {f"feature_flags.{feature}": False}},
    )
    return result.modified_count > 0

async def is_enabled(org_id: str, feature: str) -> bool:
    db = get_db()
    org = await db.organisations.find_one({"_id": org_id})
    return bool(org and org.get("feature_flags", {}).get(feature, False))
