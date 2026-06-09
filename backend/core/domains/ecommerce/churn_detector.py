from db.mongodb_client import get_db
from datetime import datetime, timedelta

async def detect_churned_orgs(inactive_days: int = 30) -> list[str]:
    db = get_db()
    cutoff = datetime.utcnow() - timedelta(days=inactive_days)
    pipeline = [
        {"$match": {"queried_at": {"$gte": cutoff}}},
        {"$group": {"_id": "$org_id"}},
    ]
    active_orgs = {doc["_id"] async for doc in db.usage_logs.aggregate(pipeline)}
    all_orgs = [doc["_id"] async for doc in db.organisations.find({}, {"_id": 1})]
    return [oid for oid in all_orgs if oid not in active_orgs]
