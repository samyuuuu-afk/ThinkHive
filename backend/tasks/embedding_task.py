import asyncio, uuid
from tasks.celery_app import celery_app
from core.processing.chunker import chunk_text
from core.processing.embedder import embed_texts
from db.mongodb_client import get_db
from db.qdrant_client import get_qdrant
from config import QDRANT_COLLECTION
from qdrant_client.models import PointStruct
from datetime import datetime

@celery_app.task(name="tasks.embedding_task.embed_document")
def embed_document(doc_id: str, text: str, org_id: str):
    async def _run():
        db = get_db()
        doc = await db.documents.find_one({"_id": doc_id})
        weight = doc.get("retrieval_weight", 1.0) if doc else 1.0

        chunks = chunk_text(text)
        if not chunks:
            return

        embeddings = embed_texts([f"passage: {c}" for c in chunks])
        qdrant = get_qdrant()
        points = []
        for i, (chunk, vector) in enumerate(zip(chunks, embeddings)):
            point_id = str(uuid.uuid4())
            points.append(PointStruct(
                id=point_id,
                vector=vector,
                payload={
                    "doc_id": doc_id, "org_id": org_id,
                    "chunk_index": i, "text": chunk,
                    "retrieval_weight": weight, "is_expired": False,
                },
            ))
            await db.chunks.insert_one({
                "_id": str(uuid.uuid4()), "doc_id": doc_id, "org_id": org_id,
                "chunk_index": i, "text": chunk, "qdrant_id": point_id,
                "created_at": datetime.utcnow(),
            })
        qdrant.upsert(collection_name=QDRANT_COLLECTION, points=points)

    asyncio.run(_run())

    # Apply initial tags
    async def _tag():
        from core.tagging.tag_engine import apply_tags
        await apply_tags(doc_id, org_id)
    asyncio.run(_tag())
