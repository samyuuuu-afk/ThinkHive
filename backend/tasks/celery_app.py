from celery import Celery
from celery.schedules import crontab
from config import REDIS_URL

celery_app = Celery("knowledgeai", broker=REDIS_URL, backend=REDIS_URL)

celery_app.conf.update(
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    timezone="UTC",
    beat_schedule={
        "refresh-tags-daily": {
            "task": "tasks.tag_update_task.refresh_all_tags",
            "schedule": crontab(hour=2, minute=0),
        },
    },
)
