from core.rag.retriever import retrieve_chunks
from core.rag.generator import generate_answer
from core.rag.confidence import compute_confidence
from core.rag.contradiction import detect_contradiction

async def run_rag(question: str, org_id: str, top_k: int = 5) -> dict:
    chunks = await retrieve_chunks(question, org_id, top_k)
    if not chunks:
        return {
            "answer": "No relevant documents found.",
            "confidence": 0.0,
            "has_contradiction": False,
            "source_doc_ids": [],
        }

    texts = [c["text"] for c in chunks]
    answer = await generate_answer(question, texts)
    confidence = compute_confidence(chunks)
    has_contradiction = detect_contradiction(texts)

    return {
        "answer": answer,
        "confidence": confidence,
        "has_contradiction": has_contradiction,
        "source_doc_ids": list({c["doc_id"] for c in chunks}),
        "sources": [{"doc_id": c["doc_id"], "score": c["score"], "chunk_index": c["chunk_index"]} for c in chunks],
    }
