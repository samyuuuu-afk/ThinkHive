from datetime import datetime, timedelta
from db.mongodb_client import get_db
from config import TAG_ACTIVE_DAYS, TAG_UNUSED_DAYS, TAG_LEAST_USED_COUNT, TAG_FREQUENTLY_USED_COUNT

async def compute_usage_tag(doc: dict) -> str:
    now = datetime.utcnow()
    count = doc.get("query_count", 0)
    last_queried = doc.get("last_queried_at")

    if count >= TAG_FREQUENTLY_USED_COUNT:
        return "Frequently Used"
    if last_queried and (now - last_queried).days <= TAG_ACTIVE_DAYS:
        return "Active"
    if count <= TAG_LEAST_USED_COUNT and count > 0:
        return "Least Used"
    if not last_queried or (now - last_queried).days > TAG_UNUSED_DAYS:
        return "Unused"
    return "Active"
