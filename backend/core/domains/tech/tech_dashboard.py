from db.mongodb_client import get_db

async def get_tech_stats(org_id: str) -> dict:
    db = get_db()
    total_docs = await db.documents.count_documents({"org_id": org_id})
    incidents = await db.incidents.count_documents({"org_id": org_id})
    return {"total_documents": total_docs, "incidents": incidents, "domain": "tech"}
