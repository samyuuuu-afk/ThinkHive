import asyncio
from tasks.celery_app import celery_app
from db.mongodb_client import get_db
from datetime import datetime

@celery_app.task(name="tasks.alert_task.send_alert")
def send_alert(org_id: str, title: str, message: str, severity: str = "info"):
    async def _run():
        db = get_db()
        await db.alerts.insert_one({
            "org_id": org_id, "title": title, "message": message,
            "severity": severity, "source": "system",
            "is_read": False, "created_at": datetime.utcnow(),
        })
    asyncio.run(_run())
