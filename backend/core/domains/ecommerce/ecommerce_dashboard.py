from db.mongodb_client import get_db

async def get_ecommerce_stats(org_id: str) -> dict:
    db = get_db()
    total_docs = await db.documents.count_documents({"org_id": org_id})
    total_queries = await db.usage_logs.count_documents({"org_id": org_id})
    return {"total_documents": total_docs, "total_queries": total_queries, "domain": "ecommerce"}
