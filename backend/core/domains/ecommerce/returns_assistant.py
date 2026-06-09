from core.rag.rag_pipeline import run_rag

async def query_returns_policy(question: str, org_id: str) -> dict:
    return await run_rag(f"returns and refund policy: {question}", org_id)
