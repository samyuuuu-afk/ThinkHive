from datetime import datetime
from config import TAG_NEW_DAYS, TAG_RECENT_DAYS, TAG_OLD_DAYS, TAG_OUTDATED_DAYS

def compute_age_tag(doc: dict) -> str:
    created_at = doc.get("created_at", datetime.utcnow())
    days = (datetime.utcnow() - created_at).days
    if days <= TAG_NEW_DAYS:
        return "New"
    if days <= TAG_RECENT_DAYS:
        return "Recent"
    if days <= TAG_OLD_DAYS:
        return "Old"
    return "Outdated"
