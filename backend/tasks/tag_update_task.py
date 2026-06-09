import asyncio
from tasks.celery_app import celery_app
from db.mongodb_client import get_db

@celery_app.task(name="tasks.tag_update_task.refresh_all_tags")
def refresh_all_tags():
    async def _run():
        from core.tagging.tag_engine import apply_tags
        db = get_db()
        async for doc in db.documents.find({}, {"_id": 1, "org_id": 1}):
            await apply_tags(doc["_id"], doc["org_id"])
    asyncio.run(_run())
