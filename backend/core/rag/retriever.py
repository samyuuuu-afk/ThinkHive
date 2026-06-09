from qdrant_client.models import Filter, FieldCondition, MatchValue
from db.qdrant_client import get_qdrant
from db.mongodb_client import get_db
from core.processing.embedder import embed_query
from config import QDRANT_COLLECTION

async def retrieve_chunks(query: str, org_id: str, top_k: int = 5) -> list[dict]:
    vector = embed_query(query)
    qdrant = get_qdrant()
    hits = qdrant.search(
        collection_name=QDRANT_COLLECTION,
        query_vector=vector,
        limit=top_k * 3,
        query_filter=Filter(
            must=[FieldCondition(key="org_id", match=MatchValue(value=org_id))]
        ),
        with_payload=True,
    )
    # Re-rank by retrieval_weight stored in payload
    results = []
    for hit in hits:
        payload = hit.payload or {}
        weight = payload.get("retrieval_weight", 1.0)
        if payload.get("is_expired"):
            weight *= 0.1
        results.append({
            "score": hit.score * weight,
            "text": payload.get("text", ""),
            "doc_id": payload.get("doc_id", ""),
            "chunk_index": payload.get("chunk_index", 0),
            "retrieval_weight": weight,
        })
    results.sort(key=lambda x: x["score"], reverse=True)
    return results[:top_k]

async def semantic_search(query: str, org_id: str, top_k: int = 10) -> list[dict]:
    return await retrieve_chunks(query, org_id, top_k)
