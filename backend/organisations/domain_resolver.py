from db.mongodb_client import get_db

VALID_DOMAINS = {"tech", "manufacturing", "ecommerce"}

async def resolve_domain(org_id: str) -> str:
    db = get_db()
    org = await db.organisations.find_one({"_id": org_id})
    if org and org.get("industry") in VALID_DOMAINS:
        return org["industry"]
    return "tech"
