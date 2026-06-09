from datetime import datetime
from config import TAG_FRESH_DAYS, TAG_STALE_DAYS

def compute_freshness_tag(doc: dict) -> str:
    if doc.get("is_expired"):
        return "Expired"
    verified_at = doc.get("last_verified_at")
    if not verified_at:
        created_at = doc.get("created_at", datetime.utcnow())
        days = (datetime.utcnow() - created_at).days
    else:
        days = (datetime.utcnow() - verified_at).days

    if days <= TAG_FRESH_DAYS:
        return "Fresh"
    if days <= TAG_STALE_DAYS:
        return "Stale"
    return "Expired"
