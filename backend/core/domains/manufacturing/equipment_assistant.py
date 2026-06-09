from core.rag.rag_pipeline import run_rag

async def query_equipment(question: str, org_id: str) -> dict:
    return await run_rag(f"equipment maintenance: {question}", org_id)
