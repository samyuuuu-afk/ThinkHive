from db.mongodb_client import get_db
from datetime import datetime

async def create_alert(org_id: str, title: str, message: str, severity: str = "warning"):
    db = get_db()
    alert = {
        "org_id": org_id, "title": title, "message": message,
        "severity": severity, "source": "manufacturing",
        "is_read": False, "created_at": datetime.utcnow(),
    }
    result = await db.alerts.insert_one(alert)
    return str(result.inserted_id)
