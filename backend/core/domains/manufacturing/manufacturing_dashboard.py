from db.mongodb_client import get_db

async def get_manufacturing_stats(org_id: str) -> dict:
    db = get_db()
    total_docs = await db.documents.count_documents({"org_id": org_id})
    active_alerts = await db.alerts.count_documents({"org_id": org_id, "is_read": False})
    return {"total_documents": total_docs, "active_alerts": active_alerts, "domain": "manufacturing"}
