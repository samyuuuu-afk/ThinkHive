from tasks.celery_app import celery_app
from tasks.sanitisation_task import sanitise_document
from tasks.embedding_task import embed_document

@celery_app.task(name="tasks.ingestion_task.ingest_document")
def ingest_document(doc_id: str, file_path: str, file_type: str, org_id: str):
    sanitise_document.delay(doc_id, file_path, file_type, org_id)
