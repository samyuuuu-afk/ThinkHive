"""Celery beat schedule is registered in tasks/celery_app.py."""
from tasks.tag_update_task import refresh_all_tags
