import asyncio
from tasks.celery_app import celery_app
from db.mongodb_client import get_db
from datetime import datetime

def _extract_text(file_path: str, file_type: str) -> str:
    if file_type == "application/pdf":
        from core.extraction.pdf_extractor import extract_pdf
        return extract_pdf(file_path)
    elif "wordprocessingml" in file_type:
        from core.extraction.docx_extractor import extract_docx
        return extract_docx(file_path)
    else:
        from core.extraction.txt_extractor import extract_txt
        return extract_txt(file_path)

@celery_app.task(name="tasks.sanitisation_task.sanitise_document")
def sanitise_document(doc_id: str, file_path: str, file_type: str, org_id: str):
    async def _run():
        from core.sanitisation.sanitisation_pipeline import run_sanitisation
        from core.multilingual.detector import detect_language
        from organisations.domain_resolver import resolve_domain
        from tasks.embedding_task import embed_document

        db = get_db()
        raw_text = _extract_text(file_path, file_type)
        language = detect_language(raw_text)
        domain = await resolve_domain(org_id)
        clean_text = await run_sanitisation(doc_id, raw_text, domain, org_id, language)
        await db.documents.update_one(
            {"_id": doc_id},
            {"$set": {"extracted_text": clean_text, "language": language, "updated_at": datetime.utcnow()}},
        )
        return clean_text

    clean_text = asyncio.run(_run())
    from tasks.embedding_task import embed_document
    embed_document.delay(doc_id, clean_text, org_id)
