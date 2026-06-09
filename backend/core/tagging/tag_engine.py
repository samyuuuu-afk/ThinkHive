from core.tagging.usage_tracker import compute_usage_tag
from core.tagging.age_tagger import compute_age_tag
from core.tagging.freshness_tagger import compute_freshness_tag
from core.tagging.weight_calculator import compute_weight
from db.mongodb_client import get_db
from datetime import datetime

async def compute_tags(doc: dict) -> dict:
    usage_tag = await compute_usage_tag(doc)
    age_tag = compute_age_tag(doc)
    freshness_tag = compute_freshness_tag(doc)
    weight = compute_weight(usage_tag, age_tag, freshness_tag)
    return {
        "usage_tag": usage_tag,
        "age_tag": age_tag,
        "freshness_tag": freshness_tag,
        "retrieval_weight": weight,
    }

async def apply_tags(doc_id: str, org_id: str):
    db = get_db()
    doc = await db.documents.find_one({"_id": doc_id, "org_id": org_id})
    if not doc:
        return
    tags = await compute_tags(doc)
    # Log changes
    for field in ("usage_tag", "age_tag", "freshness_tag", "retrieval_weight"):
        old_val = doc.get(field)
        new_val = tags.get(field)
        if str(old_val) != str(new_val):
            await db.tag_logs.insert_one({
                "doc_id": doc_id, "org_id": org_id,
                "field": field, "old_value": str(old_val) if old_val else None,
                "new_value": str(new_val), "changed_at": datetime.utcnow(),
            })
    await db.documents.update_one(
        {"_id": doc_id}, {"$set": {**tags, "updated_at": datetime.utcnow()}}
    )
    return tags
