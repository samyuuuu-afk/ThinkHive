from core.rag.rag_pipeline import run_rag

async def query_runbook(question: str, org_id: str) -> dict:
    result = await run_rag(f"runbook procedure: {question}", org_id)
    return result
